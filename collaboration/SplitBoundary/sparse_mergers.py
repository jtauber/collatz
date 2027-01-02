"""Exhaust short mergers and check the reverse reconstruction on real and artificial gaps."""
from collections import defaultdict, Counter
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def Q(w):
    x=0
    for i,bit in enumerate(w):
        if bit:
            x=x*3+2**i
    return x


def v3(x):
    assert x
    v=0
    while x%3==0:
        v+=1
        x//=3
    return v


def quiet(a,b):
    # Half-open intervals of matching bits with equal pre-step counts.
    diff=0
    begin=None
    for j,(x,y) in enumerate(zip(a,b)):
        if x==y and diff==0:
            if begin is None:
                begin=j
        elif begin is not None:
            yield begin,j
            begin=None
        diff+=x-y
    assert begin is None and not diff


def recover(n,left,a,b,right,size,ones,counter):
    # left is the gap just before the mixed block, right just after the quiet one.
    d=Q(b)-Q(a)
    k=sum(a)
    assert a!=b and k==sum(b) and d and abs(d)<3**len(a)
    assert 2**(len(a)+size)*right==3**ones*(3**k*left+d)
    cut=k+v3(left)
    v=v3(d)
    if cut<=v:
        counter["insufficient"]+=1
        return
    h=v3(right)-v
    assert h==ones
    mod=3**(cut-v)
    period=2*(mod//3)
    assert pow(2,period,mod)==1 and pow(2,period//2,mod)!=1
    assert period==2 or pow(2,period//3,mod)!=1
    solutions=[j for j in range(1,n+1)
               if (2**(len(a)+j)*(right//3**(h+v))-d//3**v)%mod==0]
    assert size in solutions and all((j-size)%period==0 for j in solutions)
    if period>n:
        assert solutions==[size]
        counter["unique"]+=1
        if h:
            counter["unique positive count"]+=1
    else:
        counter["period small"]+=1


def actual(limit):
    ct=Counter()
    for n in range(1,limit+1):
        cells=defaultdict(list)
        for word in product((0,1),repeat=n):
            cells[sum(word),Q(word)%3**sum(word)].append(word)
        for words in cells.values():
            for a,b in product([w for w in words if w[-1]==0],
                               [w for w in words if w[-1]==1]):
                ct["pairs"]+=1
                runs=list(quiet(a,b))
                for i,(l,r) in enumerate(runs):
                    z=(Q(a[r:])-Q(b[r:]))//3**sum(a[r:])
                    assert z and v3(z)>=sum(a[l:r])
                    for p,q in runs[:i]:
                        x=(Q(a[q:])-Q(b[q:]))//3**sum(a[q:])
                        assert x and v3(x)>=sum(a[p:q])
                        recover(n,x,a[q:l],b[q:l],z,r-l,sum(a[l:r]),ct)
    print("actual through",limit,sorted(ct.items()))
    assert ct["unique positive count"] and ct["insufficient"]


def local():
    # Build many initial gaps after a quiet run of 100 ones.
    ct=Counter()
    for length in (30,50,80):
        a,b=(0,1),(1,0)
        for h in range(1,length):
            mod=2**(length+2)
            x=3**100*((pow(3,-101,mod)+mod)%mod)
            z,r=divmod(3**h*(3*x-1),mod)
            assert not r and z
            recover(1000,x,a,b,z,length,h,ct)
    assert ct["unique positive count"]==157
    print("local",sorted(ct.items()))


if __name__=="__main__":
    actual(16)
    local()
