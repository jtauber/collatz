"""Exact terminal histograms, integer witnesses and a sweep over all cuts."""
from collections import Counter
from pathlib import Path
from check import walk, label, safe, need, barrier


def hist(n):
    k, B = barrier(n), 1<<n
    table = {0:Counter({0:1})}
    result = [Counter(),Counter()]
    for t in range(1,n+1):
        next_table = {}
        for a,prev in table.items():
            for b in [0,1]:
                if not max(barrier(t),k+t-n)<=a+b<=k:
                    continue
                new = result[b] if t==n else next_table.setdefault(a+b,Counter())
                for y,c in prev.items():
                    parent = y+3**a*((y-b)%2)
                    z = ((3**b)*parent+b)//2
                    need(0<=z<3**(a+b),"positive representative")
                    new[z]+=c
        table = next_table
    return result


def events(n):
    B,k = 1<<n,barrier(n)
    P = 3**k
    cells = hist(n)
    tags = max(1, (k//3).bit_length())
    step = 1<<tags
    real = [Counter(),Counter()]
    positions = {}
    for z in range(3,B,4):
        y,bits = walk(z,n)
        if sum(bits)!=k or not safe(bits):
            continue
        b=bits[-1]
        real[b][y]+=1
        proxy = B*y//P
        need(proxy-(proxy-z)%step == z,"prefix tag")
        need(z<=proxy<=z+k//3,"displacement")
        need(all(z//(B//d)==(d*y)//P for d in [1,2,4]),"quarters")
        positions[z]=(b,y,proxy)
    need(cells==real,"terminal histograms")
    need(sum(z==v[2] for z,v in positions.items())==2,"two small corrections")
    return cells,positions


def sweep(n):
    B,k = 1<<n,barrier(n)
    P = 3**k
    cells,pos = events(n)
    for w in [1,3]:
        actual = [sum(c*sum(label((y+j*P)%8) for j in range(w))
                      for y,c in f.items()) for f in cells]
        approx = actual[:]
        mismatch, win, strict, err = 0,0,0,0
        for t in range(8):
            changes = {}
            for z,(b,y,s) in pos.items():
                dy=label((y+(t+w)*P)%8)-label((y+t*P)%8)
                for j,u in enumerate([z,s]):
                    changes.setdefault(u+1,[0]*4)[2*j+b]+=dy
            last=0
            for cut in sorted(set(changes)|{B}):
                length=cut-last
                mismatch+=length*(actual!=approx)
                win+=length*(actual[0]*actual[1]<0)
                strict+=length*(approx[0]*approx[1]<0)
                err=max(err,*(abs(x-y) for x,y in zip(actual,approx)))
                if cut in changes:
                    d=changes[cut]
                    for i in [0,1]:
                        actual[i]+=d[i]
                        approx[i]+=d[i+2]
                last=cut
            need(approx==actual,"block edge")
        need(mismatch<=8*sum(s-z for z,(_,_,s) in pos.items()),"exception count")
        need(err<=2*((k//3+3)//4),"pointwise error")
        print(n,w,len(pos),win,strict,mismatch,err)


def transcript():
    rows = (Path(__file__).with_name("split.txt")).read_text().splitlines()
    tests=0
    for row in rows:
        kind,*fields=row.split()
        n=int(fields[0])
        if kind=="bins":
            _,k,_,d,q,*v=map(int,fields)
            need(d<=1, "all stored offsets on half-block grid")
            if n<=21:
                B,P=1<<n,3**k
                bins=[]
                for cell in hist(n):
                    h=[0]*8
                    for y,c in cell.items():
                        new = y + P*int((y<<d)<q*P)
                        h[(-new*pow(P,-1,8))%8]+=c
                    bins+=h
                need(bins==v,"transcript")
                tests+=1
        elif kind=="win":
            need(2*int(fields[2])%(1<<n)==0,"witness on half-block grid")
    print("terminal histograms vs bins through 21:",tests)


if __name__=="__main__":
    transcript()
    print("n w paths true_wins proxy_wins mismatched_vectors max_cell_error")
    for n in (5,10,13,18,21):
        sweep(n)
    print("PASS")
