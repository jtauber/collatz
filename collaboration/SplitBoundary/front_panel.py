"""Reconstruct the numerical tests following Paper 14 §40 from cost histograms."""
from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")


@lru_cache(None)
def log_bounds(x):
    # Positive arguments >=1, range reduction by powers of two.
    x=F(x)
    assert x>=1
    if x>2:
        a,b=log_bounds(x/2)
        c,d=log_bounds(2)
        return a+c,b+d
    u=(x-1)/(x+1)
    lo=sum(2*u**j/j for j in range(1,43,2))
    return lo,lo+2*u**43/(43*(1-u*u))


def front():
    # The entropy expression increases, theta decreases.
    lower,upper=F(16417940,10**7),F(16417943,10**7)
    def entropy(x,i):
        return x*log_bounds(x)[i]+(x-1)*log_bounds(1/(x-1))[i]
    assert entropy(lower,1)<log_bounds(3)[0]<log_bounds(3)[1]<entropy(upper,0)
    beta=F(3,2)/log_bounds(lower/(lower-1))[1]
    gamma=F(3,2)/log_bounds(upper/(upper-1))[0]
    for t in range(1,21):
        a,b=log_bounds(t+1)
        j=int(lower*t+beta*a)
        assert j<lower*t+beta*a<=upper*t+gamma*b<j+1
        yield j


here=Path(__file__).resolve().parent
caps=dict(enumerate(front(),1))
cells={}
options={}
for name in (here.parent/"SplitConverse/counts.txt",here/"counts_17_20.txt"):
    for line in name.read_text().splitlines()[1:]:
        t,u,v,*extra=map(int,line.split())
        assert (t,u) not in cells and t<=u<=4*t and v>=0
        cells[t,u]=v+(cells[t,u-1] if u>t else 0)
        if extra:
            options[t,u]=extra[0]


def R(u,t):
    if t<0 or t>u:
        return 0
    return cells[t,min(u,4*t)] if t else 1


def dual(u,t):
    return R(u-1,t)+R(u-1,t-1)-R(u,t)


loss={}
for t in range(1,21):
    assert R(4*t,t)==2*3**(t-1)
    total=0
    for u in range(t,4*t+1):
        assert dual(u,t)>=0
        total+=dual(u,t)
        projected=sum(R(j,t-1) for j in range(t-1,u))
        assert projected==total+R(u,t)==options.get((t,u),projected)
        loss[t,u]=F(total,projected)


def show(x):
    # Round nonnegative rationals to six places by integer division.
    h=int(10**6*x+F(1,2))
    return f"{h//10**6}.{h%10**6:06}"


print("floor(d_t)",*caps.values())
for r in (2,4,8,16):
    rows=[sum((loss.get((t,caps[t]-j),F(0)) for j in range(r,2*r)),F(0))
          for t in range(1,21)]
    val,start=max((sum(rows[j:j+r*r],F(0))/r,-(j+1)) for j in range(20))
    print("rectangle",r,-start,show(val))
ratios=[]
for deficit in range(6):
    vals=[]
    for t in range(10,21):
        u=caps[t]-deficit
        vals.append((loss[t,u]*3**t/R(u,t),t))
    ratios+=vals
    a,i=min(vals)
    b,j=max(vals)
    print("offset",deficit,show(a),i,show(b),j)
print("all ratios",show(min(ratios)[0]),show(max(ratios)[0]))
print("depth 20 ratios",*(show(loss[20,u]*3**20/R(u,20))
                           for u in range(caps[20],caps[20]-6,-1)))
for first in (2,16):
    ratios=[(F(dual(n,k)*2*3**(k-1),R(n-1,k)*R(n-1,k-1)),n,k)
            for n in range(first,31) for k in range(1,n)
            if 59*n<=100*k<=65*n]
    a,i,j=min(ratios)
    b,r,s=max(ratios)
    print("band",first,30,len(ratios),show(a),i,j,show(b),r,s)
for n,k in ((28,17),(29,18),(30,18)):
    # The free intersection of sets inside the units, conditional on their sizes.
    d=dual(n,k)
    a,b=R(n-1,k),R(n-1,k-1)
    estimate=F(a*b,2*3**(k-1))
    print("dual",n,k,a,b,d,show(estimate),show(d/estimate))
