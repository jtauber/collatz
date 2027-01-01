"""Exact checks for geometric sampling in two_marks.md. Run from this directory."""
from fractions import Fraction as F
from itertools import product
from annulus import layers
from bridge import advance, budgets, mix
from pairs import viable

if not __debug__:
    raise RuntimeError("Run without -O")


def project(t,n,leaf):
    # Generate independent uniform extra letters, compute the forward maps.
    q=3**(t+n)
    ans=[F(0)]*q
    den=6**t*2*3**(n-1)
    for w in product(range(1,7),repeat=t):
        for i,v in enumerate(leaf):
            if v:
                x=i
                for e in w[::-1]:
                    x=(3*x+1)*pow(2,-e,q)%q
                ans[x]+=v/den
    assert sum(ans)==1
    return ans


def compare(t,n,tree):
    leaf=project(t,n,tree[-1])
    seen=equal=0
    results=[]
    for inv in (1,2,8,32):
        weighted=potential=F(0)
        for j in range(1,n):
            q=3**(t+j)
            d=2*q//3
            mean=inv*d
            for x in range(q):
                if x%3==0:
                    continue
                child=[sum(leaf[x+i*q::3*q]) for i in range(3)]
                p=sum(child)
                assert p*6<=1
                parent=p*d
                assert parent==sum(tree[j][y] for _,y in viable(t,x,j))/2**t
                assert parent==1 if j==1 else parent>0
                ratio=mean*p
                values=[3*mean*y for y in child]
                assert min(values)*256>=ratio and max(values)<=3*ratio
                # Extract the quadratic coefficient of the thinned pgf.
                p2=(mean*p)**2/(1+mean*p)**3
                gaps=[sum(child[i]*child[(i+h)%3] for i in range(3))/p**2
                      for h in range(3)]
                assert sum(gaps)==1 and gaps[1]==gaps[2]
                signal=p2*(3*gaps[0]-1)
                assert signal==2*p2*(gaps[0]-gaps[1])
                assert signal==sum((y-ratio)**2 for y in values)/3/(1+ratio)**3
                gain=sum(1/(1+y) for y in values)/3-1/(1+ratio)
                assert gain==sum((y-ratio)**2/(1+y) for y in values)/3/(1+ratio)**2
                assert signal>=0 and signal/3<=gain<=256*signal
                # Independent binomial recursion and rational exponential bounds.
                if n==2 and t==1 and inv<=2:
                    v0,v1,v2=F(1),F(0),F(0)
                    for _ in range(mean):
                        v0,v1,v2=v0*(1-p),v1*(1-p)+p*v0,v2*(1-p)+p*v1
                    raw=v2/ratio**2
                    assert raw==F(mean-1,2*mean)*(1-p)**(mean-2)
                    assert 0<ratio<256
                    assert (1+2*ratio/128)**(-128)/3<=raw<=(1-ratio/256)**128/2
                seen+=1
                equal+=int(not signal)
                weighted+=signal/d
                potential+=gain/d
        final=sum(1/(1+inv*2*3**(t+n-1)*y) for y in leaf if y)/(2*3**(t+n-1))
        assert final-F(1,1+inv)==potential
        assert weighted/3<=potential<=256*weighted
        results.append(int(10**6*weighted))
    print(n,t,seen,equal,*results)


s=budgets(4)
row,best=[[F(1)]],[0]
print("n t checks zero floor(million * discrepancy) at reciprocal levels 1 2 8 32")
for n in range(1,5):
    row,best=advance(row,best,s[n]-s[n-1],F(1))
    if n>1:
        tree=layers(n,mix(row,F(1)))
        for t in (1,2):
            compare(t,n,tree)
print("PASS")
