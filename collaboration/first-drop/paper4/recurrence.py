"""Integer checks for the six-residue construction in recurrence.md."""

D = 7153
J = (38,70,86,94,106,134)
D1 = (1,1,1,1,1,0)
H = (112,208,257,280,316,134)
Z = (31,38,76,46,58,19)
E = (0,1,0,0,1,2)
OFF = (0,-11,9,3,-7,-52)
RES = (0,24,13,3,10,21)
TAILS = (
    (311, 196, 0x2ab3fc3072e58922eed7be712ab4f1009f6ff78441f73f627c8a516f0877a1fab94f040ed93f8de),
    (338, 213, 0x7b2a4f94063ab998a650bd36875bc616872d4f19f6ff78441f73f627c8a516f0877a1fab94f040ed93f8de),
    (517, 326, 0xd80e7e327231ee4bd63a9f9ad5f170c197a3eb6b9eb2d2455f8496a0a598a650bd36875bc616872d4f19f6ff78441f73f627c8a516f0877a1fab94f040ed93f8de),
)


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def walk(num, den, steps):
    """Use an odd denominator, so num mod 2 is the parity."""
    word = []
    for _ in range(steps):
        word.append(num % 2)
        num = (3*num+den)//2 if num % 2 else num//2
    return num,word


def positive(word):
    p = 1
    for s, bit in enumerate(word,1):
        p *= 3 if bit else 1
        if p < 1<<s:
            return False
    return True


def from_end(word):
    # For every suffix of length s with w ones, require 3^(w-1) <= 2^s.
    p = 1
    for s, bit in enumerate(reversed(word),1):
        p *= 3 if bit else 1
        if p > 3<<s:
            return s, sum(word[-s:])
    return None


def verify():
    keep = []
    # Also check a wider window to see how far away further marks must be.
    for j in range(-32768,32768):
        num = -6027-D*j
        p = 1
        for t in range(1,381):
            if num%2:
                p *= 3
                num = 3*num+D
            num //= 2
            if p < 1<<t:
                break
        else:
            keep.append(j)
    require(tuple(keep)==J,"surviving offsets")
    require(3**12 > 1<<19 and 3**3 < 1<<5,"drift")
    require(len({f%3 for _,f,_ in TAILS})==3,"congruences")
    for j,d,h,z,e,v,res in zip(J,D1,H,Z,E,OFF,RES,strict=True):
        u,head = walk(-6027-D*j,D,380)
        require(u == -6027*3**d-D*h and sum(head)==240+d,"head")
        a,up = walk(u,D,19)
        require(a==u and sum(up)==12 and positive(head+up),"up")
        a,join = walk(3737*3**d-5*h,5,150)
        require(a==z and d+sum(join)==87+e,"join")
        a,down = walk(z,5,5)
        require(a==z and sum(down)==3 and 5*v==z-31*3**e,"down")
        for r,f,V in TAILS:
            out,tail = walk(v+3**e*V,1,r)
            require(sum(tail)+e==f and out%32==res,"tail")
            bad=from_end(join+down+tail)
            require(bad is None, ("reverse barrier",j,r,bad))
    print("All 65,536 offsets, both loops, the bridge and three endings pass.")



def ceiling():
    # Bound for the restricted 19-step construction. Lift one bit of
    # the numerator at a time, retaining just the positive prefixes.
    from collections import Counter
    require(899**12>300**12 * 2**19, "minimum of negative cycle")
    stop = D*(300+(10000+19)//3+1)
    bits = stop.bit_length()
    live = [(0,1,0)]
    for t in range(1,bits+1):
        next_live = []
        for n,p,y in live:
            for index,z in ((n,y),(n+(1<<(t-1)),y-p)):
                if index>=stop:
                    continue
                q = 3*p if z%2 else p
                if q>=1<<t:
                    next_live.append((index,q,(3*z+D)//2 if z%2 else z//2))
        live = next_live
    counts = Counter()
    for n,p,y in live:
        for t in range(bits+1,381):
            if y%2:
                p *= 3
                y = 3*y+D
            y //= 2
            if p<1<<t:
                break
        else:
            counts[n%D]+=1
    top = sorted(r for r,k in counts.items() if k==6)
    require(max(counts.values())==6 and top==[712,3000,3949,6027,6477],"ceiling")
    print("Numerators below",stop,"positive through",bits,len(live),
          "max per class",max(counts.values()),"at",top)


def build(i):
    require(i>=10000,"range")
    m = (3**i).bit_length()-1
    r,f,V = next(t for t in TAILS if (i-236-t[1])%3==0)
    A,B = m-380-r, i-236-f
    p,q = (5*B-3*A)//3, (12*A-19*B)//3
    require(p>=0 and q>=31 and 19*p+5*q==A and 12*p+3*q==B,"padding")
    # Solve the two joins backwards. All denominators below are odd.
    mod = 1 << (m+5)
    L = 380+19*p
    W = (3737*pow(5,-1,mod) + (1<<(5*q))*pow(3,-(3*q-3),mod)
         *(V-31*pow(5,-1,mod))) % mod
    u = -6027*pow(D,-1,mod)
    x = (u + (1<<L)*pow(3,-(240+12*p),mod)*(W-u)) % mod
    return x,m,p,q,r


def literal(i):
    x,m,p,q,r = build(i)
    live = []
    # The first 380 steps eliminate 91 inputs. Recheck all six survivors
    # directly, using the full positive integers from the construction.
    for j in range(38,135):
        y = (x-j) % (1 << (m+5)) + (1 << (m+5))
        _,word = walk(y,1,380)
        if positive(word):
            z,word = walk(y,1,m)
            require(positive(word) and sum(word)==i+1,"full path")
            live.append((j,z%32))
    require(live==list(zip(J,RES)),"literal states")
    print("i m p q r",i,m,p,q,r,"marks",[z for _,z in live])


def finite():
    from pathlib import Path
    cases = []
    for line in Path(__file__).with_name("patterns.tsv").read_text().splitlines():
        if line.startswith("#"):
            continue
        i,base,first,last,s,shift=map(lambda a:int(a,0),line.split())
        m=(3**i).bit_length()-1
        require((3**(i+5)).bit_length()-1==m+7,"low phase")
        row,p,a=1,1,0
        c=[0]
        for t in range(1,m+1):
            if p<1<<t:
                a+=1
                p*=3
            c.append(a)
            row=(row^(row<<1)) & (-1<<a)
        require((row>>i)&1,"odd row")
        marks=[]
        for j in range(first,last+1):
            if (base+j)%4!=3:
                continue  # the first two bits have to be 11
            y=base+j
            a=0
            for t in range(1,m+1):
                a+=y&1
                y=(3*y+1)//2 if y&1 else y//2
                if a<c[t]:
                    break
            else:
                require(a!=i,"separator")
                if a==i+1:
                    marks.append(y%32)
        require(0<first<=last<1<<m and 1<=s<=2,"window")
        target={(z+shift)%32 for z in SETS[s-1]}
        require(target<=set(marks),"target")
        cases.append((i,s,len(marks)))
        print("finite i n type shift",i,m+2,s,shift,"marks",marks)
    require(cases==[(848,1,9),(1060,2,9),(1113,1,8)],"finite examples")


SETS = ({1,12,23,2,9,20,31,10},{2,3,5,6,13,16,24,27})


if __name__=="__main__":
    require(3**20000 > 1<<31699 and 3**5 < 1<<8,"slope bounds")
    verify()
    ceiling()
    for x in (10000,10001,10002):
        literal(x)
    gaps=[]
    for s,pattern in enumerate(SETS,1):
        for shift in range(32):
            gap={(z+shift)%32 for z in pattern}-set(RES)
            if len(gap)==2:
                gaps.append((s,shift,sorted(gap)))
                print("type shift",s,shift,"missing pair",sorted(gap))
    require(gaps==[(1,1,[2,11]),(2,8,[11,14]),(2,29,[2,31])],"completion pairs")
    finite()
    print("PASS")
