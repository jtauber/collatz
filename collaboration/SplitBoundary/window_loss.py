"""Finite data for the sublinear coverage test, including all below-line budgets."""
from fractions import Fraction
from functools import lru_cache
from math import floor, log, ceil
from pathlib import Path


here = Path(__file__).parent
hits, first = {}, {}
for path in (here.parent / 'SplitConverse/counts.txt', here / 'counts_17_20.txt'):
    for row in path.read_text().splitlines()[1:]:
        t, u, new, *other = map(int, row.split())
        hits[t, u] = new + hits.get((t, u-1), 0)
        if other:
            first[t, u] = other[0]
for t in range(1, 21):
    assert hits[t, 4*t] == 2*3**(t-1)


def count(t, u):
    if u < t:
        return 0
    return hits[t, min(4*t, u)] if t else 1


@lru_cache(None)
def ratio(t, u):
    if u < t:
        return Fraction(1)
    top = sum(count(t-1, i) for i in range(t-1, u))
    if (t, u) in first:
        assert top == first[t, u]
    assert top >= count(t, u)
    return Fraction(top, count(t, u))


lo, hi = 1.6, 1.7
for _ in range(55):
    a = (lo+hi)/2
    if a*log(a)-(a-1)*log(a-1) < log(3):
        lo = a
    else:
        hi = a
p, r = 1/a, 1-1/a
beta = -1.5/log(r)
print("t   floor(at)  argmax    rho_max - 1   cumulative log   dips   deepest dip")
total = 0.
for t in range(1, 21):
    stop = floor(a*t)
    ratios = [ratio(t, u) for u in range(t, stop+1)]
    maximum = max(ratios)
    total += log(float(maximum))
    drops = [float(x-y) for x, y in zip(ratios, ratios[1:]) if x > y]
    print(f"{t:2} {stop:9} {t+ratios.index(maximum):7} {float(maximum-1):15.9f}"
          f" {total:16.9f} {len(drops):6d} {max(drops, default=0.):13.9f}")


# Compute H(W_j) simultaneously on all live grids by backwards recursion.
# Terminal lower/upper values are W and W+(a-1). Truncate the sum at
# S <= 1400. The omitted tail for j<=512 has exponentially small mass
# from the origin. All displayed enclosures are numerical, not intervals.
end, cap = 512, 1400
h = {}
for plus in (False, True):
    row = [max(0., u-a*end+(a-1)*plus) if u >= a*end else 0.
           for u in range(cap+1)]
    for j in reversed(range(end)):
        new = [0.]*(cap+1)
        for u in range(cap-1, ceil(a*j)-1, -1):
            new[u] = p*row[u+1]+r*new[u+1]
        row = new
        if j <= 10:
            h[j, plus] = row
print("H(0) lower/upper approximations", *(f"{h[0,b][0]:.9f}" for b in (False, True)))


def weight(n, above, plus, mode):
    # Rows are free geometric probabilities with a scalar factor kept
    # at each parent. Include impossible budgets with divisor one.
    jmax, s = n//2, floor(a*n+beta*log(n+1))
    row = [1.] + [0.]*cap
    for j in range(jmax):
        new = [0.]*(cap+1)
        for u in range(cap):
            t, v = n-j, s-u
            factor = 1.
            if t <= v and (not above or v > a*t):
                factor = float(ratio(t, v))
            new[u+1] = r*new[u]+p*row[u]/factor
        for u in range(ceil(a*(j+1))):
            new[u] = 0.
        row = new
    return sum(x*y for x, y in zip(row, h[jmax, plus]))/h[0, mode][0]


print("n   J   above-low   above-high    full-low    full-high")
for n in range(4, 21):
    data = [weight(n, above, plus, not plus)
            for above in (True, False) for plus in (False, True)]
    assert data[2] <= data[0] <= data[1] and data[2] <= data[3] <= data[1]
    print(f"{n:2d} {n//2:3d}", *(f"{x:12.8f}" for x in data))
