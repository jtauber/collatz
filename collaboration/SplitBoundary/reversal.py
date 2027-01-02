"""Whole-table tests for reversal.md and the common-prefix test in Q5.

python3 -IB collaboration/SplitBoundary/reversal.py
"""
from bisect import bisect_right
from collections import Counter
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

lib = run_path(str(Path(__file__).with_name("occupation.py")))
N = 12
tables = lib["histograms"](N)
B = [[0]] + [t[2::3] for t in tables[1:]]
# B[j] uses 3u-1, including u=0, not 3u+2.
for row in B[1:]:
    row.insert(0, row.pop())
s = [0] + [lib["thresholds"](j)[0] for j in range(1, N+1)]
worst = [max(x for x in t if x < 999) for t in tables]
powers = [3**b for b in range(N+1)]
checks = Counter()


def order(k, scramble):
    # Visit siblings cyclically, choosing the first according to the low digits.
    items = [0]
    for i in range(k):
        items = [x + powers[i]*((h + (x+i+1 if scramble else 0)) % 3)
                 for x in items for h in range(3)]
    return items


def gaps(row, L):
    pos = [i for i, x in enumerate(row) if x <= L]
    assert pos and sum(row[i] <= L for i in range(len(row))) == len(pos)
    return list(zip(pos, [j-i for i, j in zip(pos, pos[1:] + [pos[0]+len(row)])]))


def lift_test(m):
    # Every common prefix, including the empty one, at every split.
    for b in range(1, m):
        j = m-b
        step = len(B[j])
        for u, cost in enumerate(B[j]):
            row = B[m][u::step]
            assert min(row) == cost+b
            assert max(row) <= cost+2+worst[b]
            checks["prefixes"] += 1
            if min(row) > s[m]:
                checks["empty at predicted budget"] += 1
            # Reserve r final trits. Every class of the first b-r new trits
            # has a lift satisfying the bound. Check the exact cutoff also.
            for r in range(1, b):
                width = powers[b-r]
                low = [min(row[i::width]) for i in range(width)]
                assert low == [x+r for x in B[m-r][u::step]]
                assert max(low) <= cost+2+worst[b-r]+r
                checks["classes"] += width
            # One cheapest word maps all affordable suffix cells injectively
            # into the lifts, without using a nonunit residual.
            suffix_cost = sorted_units[b]
            for L in {s[m], s[m]-2}:
                successes = sum(x <= L for x in row)
                assert successes >= bisect_right(suffix_cost, L-cost)
                checks["suffix counts"] += 1
                checks["strict suffix counts"] += successes > bisect_right(suffix_cost, L-cost)


def level(m, L):
    size = len(B[m])
    ordinary = gaps(B[m], L)
    # First loss of all marked completions. An empty cylinder has no marked child.
    R = [0]*size
    for i in range(size):
        for j in range(1, m+1):
            if B[j][i % len(B[j])] + m-j > L:
                R[i] = m-j+1
                break
        r = R[i]
        if r:
            assert 0 < r < m
            assert B[m][i] <= L-r+2+worst[r]
        else:
            assert B[m][i] <= L
    hist = Counter(R)
    for scrambled in (False, True):
        idx = order(m-1, scrambled)
        row = [B[m][i] for i in idx]
        rg = gaps(row, L)
        if not scrambled:
            answer = (len(rg), max(d for _, d in ordinary), max(d for _, d in rg),
                      sum(R), max(R))
        for b in range(m):
            h = powers[b]
            count = h*sum(x+b > L for x in B[m-b])
            assert count == sum(k for r, k in hist.items() if r > b)
            assert count == h*sum(min(row[i:i+h]) > L for i in range(0, size, h))
            assert sum(max(d-h, 0) for _, d in ordinary) <= count
            assert count <= sum(d for _, d in rg if d >= h)
            assert sum(d for _, d in rg if d >= 3*h) <= 3*count
            checks["block and gap identities"] += 1
        for start, d in rg:
            local = Counter(R[idx[(start+i) % size]] for i in range(1, d+1))
            checks["gap cells"] += d
            assert max(local) <= bisect_right(powers, d)
            for r in local:
                assert sum(v for j, v in local.items() if j <= r) <= 2*powers[r]
    return answer


sorted_units = [sorted(x for x in row if x < 999) for row in tables]
# H(1+1/6)<ln(13/8)<ln(a) and H(1+1/5)>ln(5/3)>ln(a).
assert 7**7 * 8**6 < 6**6 * 13**6
assert 13**13 < 5**5 * 8**8 * 3**8
assert 6**6 * 3**5 > 5**10
# Bound the sum of continuation counts by the entropy estimate: the
# integer checks use t=1/6 and 1/5, and include the short lengths.
for b in range(1, 257):
    for k in (5, 6):
        assert comb(b+b//k, b)**k * k**(k*b) <= (k+1)**((k+1)*b)

print("depth budget marks ordinary_max reverse_max sum_R max_R")
for m in range(1, N+1):
    lift_test(m)
    print(m, s[m], *level(m, s[m]))
    level(m, max(m, s[m]-2))
for k, v in sorted(checks.items()):
    print(k, v)
