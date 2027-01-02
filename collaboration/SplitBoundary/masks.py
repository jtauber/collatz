"""Exact controls for disjoint mask costs and the reverse grouping estimates."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import prod

if not __debug__:
    raise RuntimeError("Enable assertions")


def cost(mask):
    sizes=[]
    run=0
    for bit in mask:
        if bit:
            sizes.append(run)
            run=0
        else:
            run+=1
    assert tuple(y for z in sizes for y in [0]*z+[1])+(0,)*run==mask
    return 2*prod(4*(1+z)**2 for z in sizes)


def forward(n):
    total=F()
    checks=0
    for mask in product((0,1),repeat=n):
        total+=F(1,cost(mask))
        whole=cost(mask)//2
        # Maximize product exp(B)/2 over arbitrary disjoint subintervals.
        best=[1]
        for j in range(1,n+1):
            best.append(max([best[-1]]+[best[i]*(cost(mask[i:j])//2) for i in range(j)]))
        assert best[n]==whole
        checks+=1
    assert total<1
    return checks,total


def grouping(lengths,pieces,r,h,ct):
    # Ordered left to right, piece i ends immediately before interval i.
    count=len(lengths)
    s=sum(pieces)
    i=count-1
    absorbed=free=weight=0
    mult=1
    while i>=0:
        ct["groups"]+=1
        b=sa=pieces[i]
        heads=i
        i-=1
        used=0
        while i>=0 and used<r and lengths[i]<2*(b+h):
            mult*=1+lengths[i]
            b+=lengths[i]+pieces[i]
            sa+=pieces[i]
            used+=1
            i-=1
        if used==r or i<0:
            free+=1
            ct["cap" if used==r else "left"]+=1
        else:
            assert lengths[i]>=2*(b+h)
            ct["forced"]+=1
        assert heads-i-1==used
        for k in range(i+1,heads):
            assert lengths[k]<4*3**r*(h+sa)
        absorbed+=used
        weight+=sa*used
    assert weight<=r*s and (free-1)*r<=absorbed
    if absorbed:
        assert mult*absorbed**absorbed<=(5*3**r*(absorbed*h+r*s))**absorbed


if __name__=="__main__":
    for n in (1,5,10,14):
        checks,x=forward(n)
        print(n,"bits",checks,"masks, mass",round(float(x),9))
    ct=Counter()
    for r in (1,2,4,8):
        for lengths in product((1,5,25,125,625),repeat=5):
            for pieces in ([3]*5,[0,45,2,2,15],[0,2,12,30,3]):
                grouping(lengths,pieces,r,2,ct)
    print("grouping",sorted(ct.items()))
    assert min(ct[k] for k in ("forced","left","cap"))>0
