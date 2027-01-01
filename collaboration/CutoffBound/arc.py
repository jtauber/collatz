"""Fixed bands in arc.md. Exact counts and rational bounds before the normal factor."""
from fractions import Fraction as F
from math import ceil, exp, fsum, lgamma, log, log2, pi, sqrt
from itertools import product

phi=1/sqrt(2*pi)
arcs=(F(1,3),F(2,3),F(4,5))
scale=10**24


def logs(r):
    # Lower and upper bounds for ln(r) by the atanh series.
    assert 1<=r<=3
    x=(r-1)/(r+1)
    z=scale*x.numerator//x.denominator
    a=z
    total=0
    for i in range(40):
        total+=a//(2*i+1)
        a=(a*z//scale)*z//scale
    # In scale units: power error <= 1+4*i, hence < 3 per term
    # after division and flooring. Twice omitted series <= 4*2^-81/81.
    lo=F(2*total,scale)
    return lo,lo+F(240,scale)+F(4,81*2**81)


def cuts(q,v,n):
    # r=2^z. Earlier arc membership and the earlier ceiling index
    # change only at 3^k/2^j times q, 1 or v.
    points={q,F(1)}
    x=F(1)
    threshold=[]
    for j in range(n+1):
        while x<1:
            x*=3
        assert 1<=x<3
        for a in (q,v,F(1)):
            for y in (x*a,x*a/3):
                if q<y<1:
                    points.add(y)
        threshold.append(x)
        x/=2
    pts=sorted(points)
    for left,right in zip(pts,pts[1:]):
        r=(left+right)/2
        # x=3^k/2^j, 1<=x<3. At r the copy index is k or k-1.
        levels=[]
        k=0
        for j,x in enumerate(threshold):
            if j and x>threshold[j-1]:
                k+=1
            base=k
            if 3*r<x:
                x/=3
                base-=1
            # r/x is in (1/3,1]. floor(log_3(v/(2^j*r))).
            levels.append(-base-int(r>v*x) if r>q*x else None)
        assert levels[0] is not None
        yield left,right,levels


def paths(levels):
    # Count (starting deficit, binary string) by remaining deficit
    # plus previous ones, packed as coefficients in a power-of-two base.
    n=len(levels)-1
    bits=n+7
    mask=(1<<bits)-1
    counts=sum(1<<(bits*d) for d in range(16))
    for j,a in enumerate(levels[1:],1):
        counts+=(counts<<bits)
        if a is not None:
            top=levels[0]-a
            assert top>=0
            counts&=(1<<(bits*top))-1
    return counts%mask


def check_small():
    for q in arcs:
        for v in (F(1),F(9,10)):
            for left,right,levels in cuts(q,v,8):
                r=(left+right)/2
                y=r
                for j,a in enumerate(levels):
                    power=F(1)
                    while y>power:
                        power*=3
                    assert (a is None)==(y<=q*power)
                    if a is not None:
                        assert y*F(3)**a<=v<y*F(3)**(a+1)
                    y*=2
                literal=0
                for word in product((0,1),repeat=8):
                    best=max(a+sum(word[:j]) for j,a in enumerate(levels) if j and a is not None) if any(a is not None for a in levels[1:]) else -20
                    literal+=max(0,min(16,levels[0]-best))
                assert paths(levels)==literal
    # Sixteen consecutive rotations cover the circle for all three arcs.
    r=F(1)
    points=[]
    for j in range(16):
        points.append(r)
        r*=2
        if r>1:
            r/=3
    pts=sorted(points)
    ratio=max(y/x for x,y in zip(pts,pts[1:]+[3*pts[0]]))
    assert ratio<F(5,4)
    print('16 rotations, max multiplicative gap',ratio)


def bounds(q,v,n):
    assert n>=16
    mass=upper=F()
    pieces=0
    for left,right,levels in cuts(q,v,n):
        j=next(j for j in range(1,17) if levels[j] is not None)
        assert levels[0]-levels[j]<=16
        weight=F(paths(levels),1<<n)
        mass+=weight*logs(right/left)[1]
        upper+=weight*(right-left)
        pieces+=1
    # Divide out 3/2 from both integrals and 2 phi(0) from the limit.
    error=mass-logs(F(4,3))[0]/2
    assert error>=0
    return upper-error,upper,pieces


def profiles(n):
    print('q 2^theta pieces lower upper (decimal approximations)')
    table={arcs[0]:((13022,13026),(11720,11723)),
           arcs[1]:((14615,14619),(13619,13623)),
           arcs[2]:((15293,15296),(14816,14820))}
    for q in arcs:
        lo,hi=logs(1/q)
        proposal_low=(1-q)*logs(F(4,3))[0]/(2*hi)
        proposal_high=(1-q)*logs(F(4,3))[1]/(2*lo)
        spans=[]
        for v in (F(1),F(9,10)):
            a,b,count=bounds(q,v,n)
            print(q,v,count,*('%.9f'%(3*phi*t) for t in (a,b)))
            spans.append((a,b))
        print('arc mean prediction %.9f'%(3*phi*proposal_low))
        assert spans[0][0]>spans[1][1]
        for (a,b),(m,M) in zip(spans,table[q]):
            # 3.1415926 < pi < 3.1415927, compare after squaring.
            assert a>0 and F(m,100000)**2*2*F('3.1415927')<9*a*a
            assert 9*b*b<F(M,100000)**2*2*F('3.1415926')
        print('separated' ,spans[0][0]>spans[1][1],spans[0][0]>proposal_high,spans[1][1]<proposal_low)


def clock():
    def lnb(n,u):
        return lgamma(u)-lgamma(n)-lgamma(u-n+1)-u*log(2)
    alpha=log2(3)
    gamma=2/alpha-1
    print('L max_absolute_deviation max_after_variance_correction')
    for b in (12,16,20):
        L=2**b
        gap=next(x for x in range(int(L**(2/3))-2,int(L**(2/3))+4) if x**3>=L*L)
        n=(L-gap)//2
        S=ceil(sqrt(L)*log(L)**2)
        v=2*n/L
        worst=[0.,0.]
        for x in (-1.5,0,1.5):
            u=2*n+int(x*sqrt(L))
            base=lnb(n,u)
            for z in (-1.5,-.8,-.1):
                mass=fsum(exp(lnb(n+ceil((s+z)/alpha),u+s)-base) for s in range(-S,S+1)
                          if 1<=n+ceil((s+z)/alpha)<=u+s)
                for j,a in enumerate((1,v)):
                    R=gamma*phi*exp(-x*x/(2*a))*mass/sqrt(L*a)
                    worst[j]=max(worst[j],abs(R-1))
        assert worst[1]<worst[0]
        print(L,*(f'{x:.7f}' for x in worst))


if __name__=='__main__':
    check_small()
    profiles(128)
    clock()
