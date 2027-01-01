"""Cross-check Part I section 1.1 from the other cut and cost per distance."""
from pathlib import Path
lines=[l for l in Path(__file__).with_name('alternate.txt').read_text().splitlines() if l.startswith('bins 70 ')]
assert len(lines)==1
counts=list(map(int,lines[0].split()[6:]))
assert len(counts)==16 and sum(counts)==315356241137505268
n=70;k=45
row={0:1};U=[1]
for j in range(1,n+1):
    row={a:row.get(a-1,0)+row.get(a,0) for a in range(j+1) if 3**a>1<<j and a<=k and a+n-j>=k}
    U.append(sum(row.values()))
from functools import lru_cache
# Alternative level count by the minimal cost to cover a requested distance.
# Cost of the full 2^r range is U[r]. A partial range may also be covered
# by the whole piece. Integrate max(v-2*minimum_cost, 0) over the distances.
@lru_cache(None)
def inner(r,v):
    # distances 0 through 2^r-1; no larger piece, and cap outside this function
    if v<=0: return 0
    if r==0:return v
    return capped(r-1,v)+capped(r-1,v-2*U[r-1])
@lru_cache(None)
def capped(r,v):
    if v<=0:return 0
    cap=max(0,v-2*U[r])
    return (cap<<r)+inner(r,v-cap)
def radius(v):
    start=0
    for j in range(n-1,-1,-1):
        if 2*U[j]<v:
            start+=2**j;v-=2*U[j]
    return start
out={}
for w in range(1,8,2):
    votes=[[0]*2 for _ in range(8)]
    for bit in (0,1):
        for j,q in enumerate(counts[bit*8:bit*8+8]):
            for h in range(8):
                # active in all windows covering block j+h
                score=q if (3*h)%8 in (0,2,4,5) else -q
                for d in range(w):
                    votes[(j+h-d)%8][bit]+=score
    volumes=[]
    for a,b in votes:
        v=(abs(a)+abs(b)-abs(a+b))//2
        if v:
            # r=69 spans half the spacing B between adjacent centres.
            assert radius(v)<2**69-2
            volumes.append((2*radius(v)+4, 2*v+2*capped(69,v)))
    out[w]=list(map(sum,zip(*volumes)))
seen=set()
for line in Path(__file__).with_name('margins.txt').read_text().splitlines()[1:]:
    n,w,N,e,V,_=map(int,line.split());assert [e,V]==out[w];seen.add(w)
assert seen==set(out)
print(out)
