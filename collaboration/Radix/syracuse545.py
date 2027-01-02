"""Independent short-octave controls and rational bounds for the 545 reply."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb

if not __debug__:
    raise RuntimeError("Enable assertions")


def logb(x):
    x=F(x)
    assert x>0
    if x<1:
        lo,hi=logb(1/x)
        return -hi,-lo
    if x>2:
        a,b=logb(x/2)
        c,d=logb(2)
        return a+c,b+d
    u=(x-1)/(x+1)
    lo=sum(2*u**j/j for j in range(1,51,2))
    return lo,lo+2*u**51/(51*(1-u*u))


def lg(x):
    assert x>=1
    a,b=logb(x)
    c,d=logb(2)
    return a/d,b/c


def rate(x):
    assert F(1,2)<x<1
    a,b=lg(1/x)
    c,d=lg(1/(1-x))
    return 1-x*b-(1-x)*d,1-x*a-(1-x)*c


def constants():
    u,v=lg(F(3,2))
    def gates(t):
        # s I((1-t)/s) decreases in s in the upper-tail range.
        return rate(t),(v*rate((1-t)/v)[0]/2,u*rate((1-t)/u)[1]/2)
    for t in (F(3,5),F(600124,10**6)):
        a,b=gates(t)
        print("split",t,"floor(10^8 prefix), floor(10^8 suffix)",int(10**8*a[0]),int(10**8*b[0]))
        assert int(10**8*a[0])==int(10**8*a[1]) and int(10**8*b[0])==int(10**8*b[1])
    assert min(a[0],b[0])>F(291218,10**7)
    l,h=F(6001238543,10**10),F(6001238544,10**10)
    a,b=gates(l)
    c,d=gates(h)
    assert a[1]<b[0] and c[0]>d[1]
    assert F(29121901,10**9)<a[0]<c[1]<F(29121902,10**9)
    X,Y=(1-h)/v,(1-l)/u
    xlo,xhi=lg(l/(1-l))[0],lg(h/(1-h))[1]
    ylo,yhi=lg(X/(1-X))[0]/2,lg(Y/(1-Y))[1]/2
    # gamma = 1/2 - x/(4(x+y)).
    assert F(37171,100000)<F(1,2)-xhi/(4*(xhi+ylo))
    assert F(1,2)-xlo/(4*(xlo+yhi))<F(37172,100000)
    assert u>F(1,2) and v<F(3,5) and 1-(1+v)*v>0
    print("0.6001238543 < crossing < 0.6001238544")
    print("0.029121901 < saving < 0.029121902")
    print("0.37171 < gamma < 0.37172")


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def check(L):
    # Enumerate independently by compositions and by forward shortcut steps.
    seen=Counter()
    for j in range(1,L+1):
        m=3**j
        for cuts in combinations(range(1,L),j-1):
            values=cuts+(L,)
            y=sum(3**i*pow(2,-s,m) for i,s in enumerate(values))%m
            seen[j,y]+=1
    assert sum(seen.values())==2**(L-1)
    truth=Counter()
    s=(3**L).bit_length()-1-L
    survivors=detected=0
    for n in range(1,2**L,2):
        x=n
        j=0
        for _ in range(L):
            j+=x%2
            x=step(x)
        assert 0<=x<3**j
        truth[j,x]+=1
        h=0
        for _ in range(s):
            h+=x%2
            x=step(x)
        if n>=2**(L-1):
            # Directly sample after L actual Syracuse steps.
            z=n
            for _ in range(L):
                z=3*z+1
                while z%2==0:
                    z//=2
            survivors+=z>=n
            detected+=j+h>=L
            assert z<n or j+h>=L
    assert seen==truth
    # Test the finite-block suffix estimate, including the last partial block.
    for j in range(1,L+1):
        if L-j>s:
            continue
        m=3**j
        assert m>=2**s
        good=[]
        for x in range(2**s):
            y=x
            h=0
            for _ in range(s):
                h+=y%2
                y=step(y)
            if h>=L-j:
                good.append(x)
        assert len(good)==sum(comb(s,k) for k in range(L-j,s+1))
        count=sum(1+(m-1-x)//2**s for x in good)
        assert count*2**s<=2*m*len(good)
    print(L,sum(seen.values()),len(seen),max(seen.values()),survivors,detected)


if __name__=="__main__":
    constants()
    print("L inputs occupied_pairs max_multiplicity octave_survivors octave_tail")
    for L in range(3,18):
        check(L)
