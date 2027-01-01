"""Independent depth-22 counterexample to the finite three-shift test at K=6."""
from pathlib import Path
import runpy

n = 11
M = 3**n
cap = 27
C = [[0]]
# Forward images. Propagating the minimum is sufficient since the map
# at depth j depends only on the suffix cell modulo 3**(j-1).
for j in range(1, n+1):
    m = 3**j
    tab = [cap+1]*m
    for e in range(1, cap-j+2):
        inv = pow(2, -e, m)
        for u, c in enumerate(C[-1]):
            if c+e <= cap:
                a = ((3*u+1)*inv) % m
                tab[a] = min(tab[a], c+e)
    C.append(tab)
high = [x for x in range(M) if x%3 and C[n][x] >= cap]
assert len(high) == 1
x, = high
assert C[n][x] == cap
print('n x threshold population', n, x, cap, len(high))


def words(j, v, remaining):
    if not j:
        yield ()
        return
    if not v % 3 or C[j][v % (3**j)] > remaining:
        return
    for e in range(1, remaining-j+2):
        u, r = divmod((v << e)-1, 3)
        if not r:
            for suffix in words(j-1, u, remaining-e):
                yield (e,)+suffix


def forward(w, y, modulus):
    for e in reversed(w):
        y = (3*y+1)*pow(2, -e, modulus) % modulus
    return y


def cheap(v, j, budget):
    if not v % 3:
        return None
    if j == n:
        return next(words(n, v, budget), None)
    if C[j-n][v % 3**(j-n)] + n > budget:
        return None
    for e in range(1, budget-j+2):
        u, r = divmod((v << e)-1, 3)
        if not r:
            w = cheap(u, j-1, budget-e)
            if w is not None:
                return (e,)+w
    return None


# Verify both strict comparisons with the original rational intervals.
bounds = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                           'SplitConverse/test.py'))['barrier']
a, b = bounds(n)
c, d = bounds(2*n)
assert 2 < 2*a-d <= 2*b-c < 3 and b < cap
limit = 2*cap-2-6
assert limit == 46
minima = list(words(n, x, cap))
assert len(minima) == 4
print('minimum_word shift lift cost cheaper_word')
for v in minima:
    assert sum(v) == cap and forward(v, 0, M) == x
    for i in range(3):
        prefix = v[:-1]+(v[-1]+2*i,)
        r = forward(prefix, x, M*M)
        w = cheap(r, 2*n, limit-1)
        assert r % M == x and len(w) == 2*n and sum(w) < limit
        assert forward(w, 0, M*M) == r
        print(','.join(map(str, v)), i, r, sum(w), ','.join(map(str, w)))

print('K first_shift lift exact_minimum')
for k, first in [(5, 49), (6, 13)]:
    v = minima[0]
    for i in range(first+1):
        a = forward(v[:-1]+(v[-1]+2*i,), x, M*M)
        if cheap(a, 2*n, 2*cap-2-k-1) is None:
            break
    assert i == first
    assert cheap(a, 2*n, 2*cap-2-k-1) is None
    optimum = next(c for c in range(2*cap-2-k, 2*cap+1)
                   if cheap(a, 2*n, c) is not None)
    print(k, first, a, optimum)
