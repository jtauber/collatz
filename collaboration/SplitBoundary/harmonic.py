"""Exact brackets for dual propagation of record increments. See harmonic.md."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import accumulate
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run without -O")

here = Path(__file__).resolve().parent
src = run_path(str(here/"record_limit.py"))
lo,hi,t0,t1,K0,K1 = [src[k] for k in ("lo","hi","t0","t1","K0","K1")]
depth = 19
dates = [0,1,4,16,64,128]
R = max(dates)
D,DT,E = 10**15,10**14,10**23
al,ah,tl,th = map(int,(lo*D,hi*D,t0*DT,t1*DT))
assert (Q(al,D),Q(ah,D),Q(tl,DT),Q(th,DT))==(lo,hi,t0,t1)
S = D*DT*E

def height(k,j):
    return min(k*al,k*ah)-D*j,max(k*al,k*ah)-D*j

def power(x,y,i):
    return (x**i,y**i) if i>=0 else (y**i,x**i)

@lru_cache(None)
def endpoint(k,j):
    """Lower and upper z in units D and exp(theta*z) in units E."""
    z,w = height(k,j)
    l,r = power(lo-1,hi-1,j-k)
    u,v = power(lo,hi,-j)
    p = E*Q(3)**k
    return z,w,int(p*l*u),int(p*r*v)+1

def primitive(x,b,c):
    """Bounds on (theta*(z+shift)-1)*exp(theta*z), in units S."""
    z,w,l,r = x
    # In all uses z+shift is nonnegative, apart from interval rounding at zero.
    low = tl*max(0,z+b)-D*DT
    top = th*(w+c)-D*DT
    assert low<=top
    return low*(l if low>=0 else r),top*(r if top>=0 else l)

def increment(x,y,b,c):
    l,r = primitive(x,b,c)
    p,q = primitive(y,b,c)
    return p-r,q-l

@lru_cache(None)
def rate(i,b):
    # First-exit probability per surviving prefix.
    return ((lo-1)**(b-i+1)/hi**b,(hi-1)**(b-i+1)/lo**b)

# For each low exit phase i>=2, the next exit probability is at least 2/a times as large.
discount=352
assert Q(discount,1000)<min(2-hi,2*(lo-1)/(hi+2))

def losses(x,y,mid):
    low,top = increment(x,y,al,ah)
    row = [1]
    surv0=surv1=E
    result = [(low,top)]
    for i in range(1,R+1):
        # The endpoints do not cross a point of discontinuity in the interior.
        b = (mid+al*i)//D
        assert x[0]+al*i>=D*b or x[:2]==height(-i,-b)
        assert y[1]+ah*i<=D*(b+1) or y[:2]==height(-i,-b-1)
        l,r = increment(x,y,i*al-b*D,i*ah-b*D)
        assert 0<l<=r
        p,q = rate(i,b)
        count = sum(row)
        surv0 -= (E*count*q.numerator)//q.denominator+1
        surv1 -= (E*count*p.numerator)//p.denominator
        assert 0<surv0<=surv1<=E
        low -= (r*count*q.numerator)//q.denominator+1
        top -= (l*count*p.numerator)//p.denominator
        if i in dates:
            assert 0<low<=top
            result.append((low,top))
        row = list(accumulate(row))
        row.extend([count]*(b-i+1-len(row)))
        assert len(row)==b-i+1
    # Extra discount on exits strictly after R.
    den=1000*E
    low -= discount*surv1*th*D*(y[3]-x[2])//den+1
    top -= discount*surv0*tl*D*(y[2]-x[3])//den
    assert 0<low<=top
    result.append((low,top))
    return result

def main():
    for k in range(-R,depth+1):
        assert k*al//D==k*ah//D
    records = [(k,j) for k in range(depth+1) for j in range(k,k*al//D+1)]
    # Exactly the record grid and the points z+ia in Z, up to max z.
    end = depth*(al-D)
    grid = set(records)
    for i in range(1,R+1):
        for b in range(i*al//D+1,(i*al+end)//D+1):
            grid.add((-i,-b))
        assert (i*al+end)//D==(i*ah+depth*(ah-D))//D
    keys = sorted(grid,key=lambda x:height(*x)[0])
    assert keys[0]==(0,0) and keys[-1]==(depth,depth)
    assert all(height(*x)[1]<height(*y)[0] for x,y in zip(keys,keys[1:]))
    ranks = {k:i for i,k in enumerate(sorted(records,key=lambda x:height(*x)[0]))}
    rows = (here/"harmonic_hist.txt").read_text().splitlines()[1:]
    assert len(rows)==depth
    before = [1]+[0]*(len(ranks)-1)
    weights = []
    for n,line in enumerate(rows,1):
        label,*counts=map(int,line.split())
        assert label==n and len(counts)==len(before) and sum(counts)==3**n
        assert min(counts)>=0 and all(counts[v]==0 for (k,_),v in ranks.items() if k>n)
        diff = list(accumulate(3*b-c for b,c in zip(before,counts)))
        assert min(diff)>=0 and diff[-1]==0
        weights.append(diff)
        before=counts
    sums=[[[0,0] for i in range(len(dates)+1)] for _ in weights]
    for x,y in zip(keys,keys[1:]):
        if x in ranks:
            idx=ranks[x]
        p,q=endpoint(*x),endpoint(*y)
        vals=losses(p,q,(p[1]+q[0])//2)
        for out,wt in zip(sums,weights):
            for pair,(l,r) in zip(out,vals):
                pair[0]+=wt[idx]*l
                pair[1]+=wt[idx]*r
    print("depth, floor of 10^6 times bound, dual steps",*dates,"plus tail")
    for n,out in enumerate(sums,1):
        values=[]
        for l,r in out:
            lower=Q(l,3**n*S)/K1
            upper=Q(r,3**n*S)/K0
            assert 0<lower<=upper
            assert int(10**6*lower)==int(10**6*upper)
            values.append(int(10**6*upper))
        assert all(x>=y for x,y in zip(values,values[1:]))
        if n==12: assert values[0]==632851
        if n==19: assert values[0]==579048
        print(n,*values)
    print("grid",len(keys),"levels",len(records),"PASS")
    # Entropy via bridge (24). Machin with alternating arctangent series,
    # exponential Taylor sum with a geometric remainder.
    from math import factorial
    atan=lambda z,n:sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(n))
    pi=16*atan(Q(1,5),17)-4*atan(Q(1,239),6)
    assert pi<Q("3.1416")
    u=Q("1.127685")
    exp=sum(u**i/factorial(i) for i in range(25))+u**25/factorial(25)/(1-u/26)
    assert values[-1]==535883 and upper<Q("0.535884")
    assert pi*(exp*Q("0.535884"))**2*2*K1<8
    print("c_* < 0.535884, entropy correction > 1.127685 nats")

if __name__=="__main__":
    main()
