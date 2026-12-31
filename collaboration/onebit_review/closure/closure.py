"""Exact recovery from a sparse set of products at one placement. Python 3.10+."""
from collections import Counter
from pathlib import Path
from check import barrier, tied, label, need


def histogram(n):
    # Positive histories by longest suffix, first-block terminal residue mod 8,
    # and half block. Generate actual starts by lifting, without source inverses.
    k = barrier(n)
    c = [barrier(i) for i in range(n+1)]
    powers = [3**i for i in range(k+1)]
    L = n-k+1
    dist = Counter()
    reps = {}
    def visit(i, a, y, s, half):
        if i == n:
            key = (s % (1<<L), y%8, half)
            dist[key] += 1
            if key[0] in (1,6):
                reps[key[0]] = key
            return
        for bit in (0,1):
            t = y+bit*powers[a]
            e = t&1
            if c[i+1] <= a+e <= k <= a+e+n-i-1:
                visit(i+1, a+e, (3*t+1)//2 if e else t//2, 2*s+e, bit)
    visit(0,0,0,0,0)
    return dist, reps


def meets(s,t,L):
    # Last-bit cells are written in ordinary time order as binary numbers.
    return any((s % (1<<r)).bit_count()==(t % (1<<r)).bit_count()
               for r in range(1,L+1))


def infer(ht, rows, cols, t_magnitude, missing_magnitude):
    # Only signed edge products are available here. The missing column
    # can be changed in sign without changing any input.
    need(ht!=0,"nonzero anchor product")
    u = sum(rows)
    v = sum(cols)
    need(u*v % ht == 0,"exact quotient")
    need(t_magnitude>0 and abs(u)%t_magnitude==0,"left vote magnitude")
    main=u*v//ht
    return main,main+(abs(u)//t_magnitude)*missing_magnitude


def test(n, data, reps, w, twice_block):
    k,m = barrier(n),n-barrier(n)+1
    g=3**k % 8
    block,half = divmod(twice_block,2)
    def score(key):
        s,y,h=key
        return sum(label((y+g*(block+(h<half)+i))%8) for i in range(w))
    # A single word from each anchor is used only if the population is even.
    # It is chosen in advance, independently of width and endpoint.
    cells=Counter()
    size=Counter()
    for key,count in data.items():
        cells[key[0]]+=count*score(key)
        size[key[0]]+=count
    one=sum(z for s,z in cells.items() if s&1)
    zero=sum(z for s,z in cells.items() if not s&1)
    first,first_crude=None,None
    trials=lost=0
    for L in range(m,2,-1):
        need(1 in cells and 6 in cells,"anchors")
        odds=[s for s in cells if s&1]
        evens=[s for s in cells if not s&1 and s!=0]
        need(all(meets(s,6,L) for s in odds),"left coverage")
        need(all(meets(1,t,L) for t in evens),"right coverage")
        need(all(not meets(s,0,L) for s in odds),"missing column isolated")
        # Odd subgroups avoid any ambiguity in products involving a zero pivot.
        h,t=[cells[s] if size[s]%2 else score(reps[s]) for s in (1,6)]
        need(h%2==1 and t%2==1,"anchor parity")
        lost += int(cells[1]*cells[6]==0)
        trials += 1
        rows=[cells[s]*t for s in odds]
        cols=[h*cells[e] for e in evens]
        main,upper=infer(h*t,rows,cols,abs(t),abs(cells[0]))
        need(main==one*(zero-cells[0]),"pointwise recovery")
        need(upper==main+abs(one)*abs(cells[0]),"inferred error")
        crude=main+abs(one)*(1 if w==1 else 3)*size[0]
        need(upper==max(one*zero,one*(zero-2*cells[0]))<=crude,"sharp radius")
        if upper<0: first=L
        if crude<0: first_crude=L
        if L==m:
            need(0 not in size and main==one*zero,"exact depth")
        if L>3:
            nxt=Counter()
            pop=Counter()
            for s,z in cells.items():
                nxt[s%(1<<(L-1))]+=z
                pop[s%(1<<(L-1))]+=size[s]
            cells,size=nxt,pop
    return zero,one,first,first_crude,trials,lost


def run():
    reference={}
    for line in Path(__file__).with_name("split.txt").read_text().splitlines():
        if line.startswith("win "):
            n,w,x,a,b=map(int,line.split()[1:])
            reference[n,w]=((2*x)//(1<<n),a,b)
    tests=vanish=0
    print("n w 2x/B D0 D1 first_L_abs first_L_count max_L")
    for n in (10,13,18,21,24,29):
        need(tied(n),"tie")
        data,reps=histogram(n)
        for w in (1,3):
            site,a,b=reference[n,w]
            for z in range(16):
                zero,one,l,r,u,v=test(n,data,reps,w,z)
                tests+=u
                vanish+=v
                need((l is not None)==(zero*one<0),"all wins detected")
                if z==site:
                    need((zero,one)==(a,b),"stored votes")
                    print(n,w,z,zero,one,l,r,n-barrier(n)+1)
    print("cuts",tests,"with at least one vanishing unsplit anchor",vanish)
    print("PASS")


if __name__=="__main__":
    run()
