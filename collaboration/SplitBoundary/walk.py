"""Exact controls for the affine walk. Run with -IB and assertions enabled."""
from collections import Counter
from itertools import product, combinations
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")


def walk(h, ks):
    m = -3*h
    ones = 0
    code = 0
    for b,k in enumerate(ks,1):
        m = 3*m+(3*k-1)*4**(b-1)
        # Reconstruct the binary word one bit at a time by subtracting
        # its already known low-bit contribution from m/3^b.
        z = (m*pow(3**b,-1,4**b)) % (4**b)
        a = (z*3**ones) % (4**b)
        for t in range(2*b-2):
            if (code>>t)&1:
                a -= 3**((code>>(t+1)).bit_count())<<t
        assert not a % 4**(b-1)
        for t in (2*b-2,2*b-1):
            if (a>>t)&1:
                a = 3*a-(1<<t)
                code += 1<<t
                ones += 1
        assert not a % 4**b
        yield b,m,code


def prefix(b,code):
    # Compose the maps one after the other, from innermost to outermost.
    p = [i for i in range(2*b) if (code>>i)&1]
    assert p[0]==0 and p[-1]==2*b-1 and len(p)==b
    den = 1
    num = 0
    for i,j in zip(p,p[1:]+[2*b]):
        num = 3*num+den
        den <<= j-i
    assert den==4**b
    return num


def check():
    costs = run_path(str(Path(__file__).with_name("occupation.py")))["histograms"](9)
    stats = Counter()
    for n in range(1,10):
        g = 3**(n-1)
        B = [costs[n][3*u-1] for u in range(g)]
        fourth = pow(4,-1,g)
        def H(i,u):
            return ((3*u,3*u+1,3*u+5)[i]*pow((2,4,16)[i],-1,g))%g
        sizes = Counter()
        for u,k in product(range(g),range(12)):
            y = (3*u+k)*fourth%g
            i = k%3
            a = ((u+k//3)*pow(2,-1,g) if i==0 else
                 u+(k-1)//3 if i==1 else 4*u+(4*k-5)//3)
            assert H(i,a)==y and B[y]<=B[a%g]+3
            sizes[y]+=1
            stats["moves"]+=1
        assert len(sizes)==g and set(sizes.values())=={12}

    for h in (-170,-2,0,1,7,43):
        freq = Counter()
        for ks in product(range(12), repeat=4):
            for b,m,code in walk(h,ks):
                stats["digits"]+=2
                if b==4:
                    freq[code]+=1
                if code&1 and code>>(2*b-1) and code.bit_count()==b:
                    num = prefix(b,code)
                    d,rem = divmod(m-num,3*4**b)
                    assert rem==0
                    stats["identities"]+=1
                    if 3**b*abs(h)<=4**b:
                        assert abs(d)<=14
                        stats["small corrections"]+=1
                    n=9
                    g=3**(n-1)
                    u=(h*13+code)%g
                    v=u
                    for k in ks[:b]:
                        v=(3*v+k)*pow(4,-1,g)%g
                    assert costs[n][3*((v-d)%g)-1]<=costs[n][3*((u+h)%g)-1]+b
            assert len(ks)==4
        assert len(freq)==4**4 and set(freq.values())=={3**4}
    for key in sorted(stats):
        print(key,stats[key])


def returns():
    # Count the union over dates directly, using paths of iid bits.
    # A hit at length i has a 1 at each end and i ones in all.
    for n in (2,4,8,16,32,64,128):
        p = {(1,False):1}
        for t in range(1,4*n):
            z = Counter()
            for (j,hit),a in p.items():
                z[j,hit]+=a
                z[j+1,hit or (n<=j+1<=2*n and t+1==2*(j+1))]+=a
            p=z
        count=sum(v for (j,hit),v in p.items() if hit)
        assert count*32>=2**(4*n)
        print("union",n,"per million",10**6*count//2**(4*n))
    for b in range(2,12):
        count=small=0
        for inside in combinations(range(1,2*b-1),b-2):
            code=1+(1<<(2*b-1))+sum(1<<j for j in inside)
            num=prefix(b,code)
            count+=1
            small+=num<=8*4**b
        assert count==comb(2*b-2,b-2) and 2*small>=count
        print("bounded offsets at 8",b,small,count)


if __name__=="__main__":
    check()
    returns()
