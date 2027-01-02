"""Reconstruct every last progression leaf, and finish every wide branch in integers.

Read concatenated output of eight.cpp -DWITNESSES, one header per job or one
for the whole run. Recompute the exact rational condition (also with the debit).
"""
from collections import Counter
from fractions import Fraction as F
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

N, G = 28*10**18, 2**80-1


def peak(x):
    a=0
    while x%2:
        x=(3*x+1)//2
        a+=1
    assert a
    return x,a


def targets(x,off):
    z,_=peak(x)
    while z%2==0:
        z//=2
        if z-off>N and (z-off)%2:
            yield z-off


def complete(w,delta,h):
    if len(w)==8:
        if w[-1]<G:
            yield w
        return
    for z in targets(w[-1], delta*(len(w)==h)):
        yield from complete(w+(z,),delta,h)


def test(w,delta,h):
    assert len(w)==8 and w[0]<G and w[-1]<G
    if w[h]!=min(w) or 3*w[h]>5*N:
        return 0,0,0,0
    cost=[1-F(2,3)**peak(x)[1] for x in w]
    S=sum(F(N,x)*cost[i] for i,x in enumerate(w) if i!=h)
    if S<=F(106,25):
        return 0,0,0,0
    debit=F(3,5)*(delta-cost[h])
    qualifies=S>F(106,25)+debit
    adjusted=S-F(N,w[h])*(delta-cost[h])
    pinned=F(42438,10000)<adjusted<F(424723,100000)
    assert not pinned or qualifies
    x=w[-1]
    for j in range(1,146):
        x,_=peak(x)
        while x%2==0:
            x//=2
        if x<G:
            return 1,int(qualifies),int(pinned),j
    raise AssertionError(('145 high successors',delta,h,w))


def verify(stream,expected):
    seen=set()
    rows={}
    counts=Counter()
    for line in stream:
        if line.startswith("delta h"):
            continue
        fields=line.split()
        if fields[0] not in ("case","wide"):
            d,h,*numbers=map(int,fields)
            assert len(numbers)==13 and (d,h) not in rows
            rows[d,h]=numbers
            continue
        tag,d,h,*data=fields
        key=int(d),int(h)
        d,h=key
        w=tuple(int(x,16) for x in data)
        assert w[0]<G and all(x>N and x%2 for x in w)
        assert (tag=="case" and len(w)==8) or (tag=="wide" and len(w)<8)
        assert (key,w) not in seen
        seen.add((key,w))
        for i,x in enumerate(w[:-1]):
            assert w[i+1] in targets(x,d*(i+1==h))
        counts[key,tag]+=1
        for path in complete(w,d,h):
            counts[key,'completed']+=1
            keep,strong,pinned,j=test(path,d,h)
            counts[key,'keep']+=keep
            counts[key,'strong']+=strong
            counts[key,'pinned']+=pinned
            counts[key,'max']=max(counts[key,'max'],j)
            if tag=='wide':
                counts[key,'extra']+=keep
    assert set(rows)==expected
    print('delta h wide leaves completed exact_score exact_debit pinned latest_return wide_score')
    for key in sorted(rows):
        wide,leaves,kept,longest,full=rows[key][-5:]
        assert (wide,leaves)==(counts[key,'wide'],counts[key,'case']) and full==0
        assert counts[key,'keep']-counts[key,'extra']<=kept
        if not counts[key,'extra']:
            assert counts[key,'max']<=longest
        print(*key,wide,leaves,*(counts[key,k] for k in ['completed','keep','strong','pinned','max','extra']))
    assert len(seen)==sum(v[-5]+v[-4] for v in rows.values())
    print('total',*(sum(counts[k,x] for k in rows) for x in ['wide','case','completed','keep','strong','pinned']),
          max(counts[k,'max'] for k in rows),sum(counts[k,'extra'] for k in rows))


if __name__=="__main__":
    verify(sys.stdin,{(d,h) for d in (1,2,3) for h in range(8)})
