"""Integer checks for the log-density window bound at v=2."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F

checks=Counter()


def masses(old,den):
    # Numerators for sums over all words, with common denominator.
    # A(y) = sum 16^(m-1-j) old(T^j y) for j=0,...,m-1.
    m=len(old)
    a,y=0,0
    order=[]
    for j in range(m):
        order.append(y)
        a=16*a+old[y]
        y=(4*y+1)%m
    assert y==0 and set(order)==set(range(m))
    start=a
    z=[0]*(3*m)
    r=16**m-1
    half=pow(2,-1,3*m)
    for y in order:
        x=(3*y+1)*half%(3*m)
        assert x%3==2 and a>0
        z[x]=4*a
        z[x*half%(3*m)]=a
        a=16*a-r*old[y]
    assert a==start
    if m<=81:
        # Alternative sum over all exponents in one period at each x.
        for x,mass in enumerate(z):
            v=0
            for j in range(2*m):
                v*=4
                w=pow(2,j+1,3*m)*x-1
                if w%3==0:
                    v+=old[(w//3)%m]
            assert v==mass
            checks['direct_periods']+=1
    return z,den*r


def oscillations(b):
    # Sweep every distinct indicator of the weighted cost.
    # Larger numerator means lower cost.
    n=len(b)
    seq=sorted(b)
    for slope,offsets,c in [(2,[0],8),(1,[1],18),(2,[0,1],17)]:
        change=Counter()
        for u,x in enumerate(b):
            for j in offsets:
                y=b[(slope*u+j)%n]
                change[min(x,y)]+=1
                change[max(x,y)]-=1
        val=0
        for z in sorted(set(b)):
            val+=change[z]
            band=bisect_right(seq,256*z)-bisect_right(seq,z)
            assert 0<=val<=len(offsets)*c*band
            checks['oscillations']+=1
        assert val==0


def score(a,b):
    # floor(log2(a/b)) for positive integers, including negative scores.
    d=a.bit_length()-b.bit_length()
    if (b<<max(d,0))>(a<<max(-d,0)):
        d-=1
    assert (b<<max(d,0))<= (a<<max(-d,0)) < (2*b<<max(d,0))
    return d


def transport(i,weights,den):
    n=len(weights)//3
    assert sum(weights)*3**i==den
    b=[weights[(3*u-1)%(3*n)] for u in range(n)]
    oscillations(b)
    ref=[score(den,a*9**i) for a in b]
    cross=F(0)
    for trit in (1,2):
        inc=2*(trit==1)
        z=[score(den,weights[3*u+trit]*9**i) for u in range(n)]
        assert all(v==ref[((3-trit)*u+1)%n]+inc for u,v in enumerate(z))
        hist=Counter(z)
        assert hist==Counter(v+inc for v in ref)
        for width in range(1,min(4,i-1)+1):
            m=3**width
            L=m.bit_length()+2
            for a in range(i-width):
                laws=[Counter() for _ in range(m)]
                for u,v in enumerate(z):
                    laws[(u//3**a)%m][v]+=1
                mass=0
                tail=[0]*m
                total=0
                for s in range(max(z),min(z)-1,-1):
                    tail=[v+h[s] for v,h in zip(tail,laws)]
                    mass+=hist[s]
                    band=sum(hist[j] for j in range(s-8,s))
                    err=sum(abs(v*m-mass) for v in tail)
                    assert err<=2*m*(26+17*L)*band
                    total+=err
                    checks['thresholds']+=1
                distance=F(total,m*n)
                assert distance<=16*(26+17*L)
                cross=max(cross,distance)
                checks['window_laws']+=1
    print(i,n,len(set(b)),min(ref),max(ref),cross)


if __name__=='__main__':
    print("depth cells_trit2 distinct_masses min_score2 max_score2 max_mean_W1")
    a,b=[1],1
    for i in range(1,9):
        a,b=masses(a,b)
        transport(i,a,b)
    print(sorted(checks.items()))
