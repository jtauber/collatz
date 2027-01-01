"""Arithmetic checks for the parity bound in boundary.md."""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F

data = defaultdict(list)
for row in (Path(__file__).parent.parent/'SplitConverse/counts.txt').read_text().splitlines()[1:]:
    n,u,h,_,t = map(int,row.split())
    data[n].append((u,h,t))

bad = []
checks = 0
for n,rows in data.items():
    a = 0
    hits = cover = 0
    tail = [2*3**(n-1)]
    for u,h,t in rows:
        a = h-a
        assert a>=0
        hits += h
        cover += t
        tail.append(tail[-1]-h)
        assert F(cover,3**n)-F(hits,2*3**(n-1)) >= F(a,2*3**(n-1))
        checks += 1
    assert a==tail[-1]==0
    for i in range(1,len(tail)-1):
        if tail[i]**2 < tail[i-1]*tail[i+1]:
            bad.append((n,n-1+i,tail[i-1:i+2]))
print('parity inequalities',checks)
print('unit upper tail log concavity failures (n,u,counts)',bad)
