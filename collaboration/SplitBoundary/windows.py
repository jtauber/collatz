"""Finite checks for windows.md from the complete cost histograms."""
from collections import defaultdict
from decimal import Decimal as D, getcontext
from math import comb
from pathlib import Path

getcontext().prec = 70
raw = defaultdict(list)
for row in (Path(__file__).parent.parent/'SplitConverse/counts.txt').read_text().splitlines()[1:]:
    n, u, count, opts, _ = map(int, row.split())
    raw[n].append((u, count, opts))
lo, hi = D('1.6'), D('1.7')
for _ in range(208):
    a = (lo+hi)/2
    if a*a.ln()-(a-1)*(a-1).ln() < D(3).ln():
        lo = a
    else:
        hi = a
a = (lo+hi)/2
r = (a-1)/a
theta = -r.ln()
B, G, M = {}, {}, {0: a}
d = {}
for n, rows in raw.items():
    d[n] = a*n+3*D(n+1).ln()/(2*theta)
    hits = 0
    G[n], B[n] = {}, {}
    for u, count, opts in rows:
        hits += count
        weight = r**u/(a-1)**n
        G[n][u], B[n][u] = hits*weight, (opts-hits)*weight
        assert B[n][u] >= 0
    assert u == 4*n and u > d[n] and hits == 2*3**(n-1)
    M[n] = sum(G[n].values())+G[n][u]*r/(1-r)


def propagated(n, masses, end, v):
    j = end-n
    if j == 0:
        return masses.get(v, D(0))
    return sum((mass*comb(v-u-1, j-1)*(1-r)**j*r**(v-u-j)
                for u, mass in masses.items() if v-u >= j), D(0))


print('depths   projected cells   removed fourth moment / free fourth moment')
for n in range(1, max(raw)//2+1):
    end = 2*n
    top = int(end*a)
    # No omitted tail can reach these cells, as 4t+(2n-t)>2an for t>=n.
    lhs = sum(max(D(0), a*t-u)**4*mass
              for t in range(n+1, end+1) for u, mass in B[t].items())
    rhs = D(0)
    for v in range(end, top+1):
        free = propagated(n, G[n], end, v)
        residual = G[end][v]+sum(propagated(t, B[t], end, v) for t in range(n+1, end+1))
        assert abs(free-residual) < D('1e-54')
        rhs += (a*end-v)**4*free
    assert 0 <= lhs <= rhs
    print(f'{n:2d}..{end:2d}        {top-end+1:2d}                       {lhs/rhs:.10f}')
print('maximum M_floor(n/2)/M_n for 2<=n<=16',
      f'{max(M[n//2]/M[n] for n in raw if n >= 2):.10f}')
print('k    k^0.5 epsilon   max scaled loss (p=3/2)   endpoint')
k = 1
while 2*k <= max(raw):
    x = 1+D(k).ln()
    eps = 1/(x*x.sqrt())
    h = D(k).sqrt()*eps
    vals = []
    for n in range(2*k, max(raw)+1):
        b = D(0)
        for t in range(n-k+1, n+1):
            assert d[t]-h < 4*t
            for u, mass in B[t].items():
                assert abs(d[t]-u-h) > D('1e-20')
                if d[t]-u >= h:
                    b += mass
        vals.append((n*b/(k*M[n-k]*eps), n))
    val, n = max(vals)
    print(f'{k:2d}     {h:.8f}          {val:.10f}           {n:2d}')
    k *= 2

print('n    positive moment   scaled decrease')
last = None
for n in raw:
    assert d[n]+1 < 4*n
    pos = sum(max(D(0), 1+d[n]-u)*v for u, v in G[n].items())
    assert pos > 0
    if last is None:
        print(f'{n:2d}      {pos:.8f}        -')
    else:
        step = D(n)*D(n).sqrt()*(1-pos/last)
        print(f'{n:2d}      {pos:.8f}       {step:.8f}')
    last = pos
