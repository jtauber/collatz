"""Exact finite pushforward check. Run with python3 -B couple.py."""
from collections import Counter
from fractions import Fraction

from bounds import simple_path
from check import survives


def tv(p, q):
    a, b = sum(p.values()), sum(q.values())
    return Fraction(sum(abs(p[x]*b-q[x]*a) for x in p.keys() | q.keys()), 2*a*b)


def compare(k, m, r):
    # Rows are absent when no prospective hit occurs; site 0 means cemetery.
    R = 1 << r
    ns = range(k, m+4)
    sites = {n: {u for u in range(1, (1 << n)+1)
                 if survives(u, 1 << n, n)} for n in ns}
    marks, rows, images = [[Counter(), Counter()] for _ in range(3)]
    dropped = [0, 0]
    nested = 0
    for x in range(1, (1 << m)+1):
        a, loop = simple_path(x)
        assert set(a[loop:]) == {1, 2}
        i = next(i for i, z in enumerate(a) if z % 2 and z <= R)
        hit, from_mark = [], []
        bad = False
        for n in ns:
            t = next((t for t, z in enumerate(a) if z in sites[n]), None)
            hit.append(0 if t is None else a[t])
            from_mark.append(next((z for z in a[i:] if z in sites[n]), 0))
            if t is not None and t < i:
                bad = True
                h = min(a[:t+1]).bit_length()-1
                assert h <= n and min(a[:t+1]) > R
                e = next(e for e, v in enumerate(a) if v < (2 << h))
                assert e <= t and len(a) > e+h
                assert min(a[e:e+h+1]) >= (1 << h)
        if not bad:
            assert hit == from_mark
        if sum(bool(u) for u in hit) > 1:
            nested += 1
        for j, width in enumerate([k, m]):
            if x <= (1 << width):
                marks[j][a[i]] += 1
                rows[j][tuple(hit)] += 1
                images[j][tuple(from_mark)] += 1
                dropped[j] += int(bad)
    error = sum(Fraction(c, 1 << w) for c, w in zip(dropped, (k, m)))
    assert tv(*images) <= tv(*marks)
    for j, w in enumerate((k, m)):
        assert tv(rows[j], images[j]) <= Fraction(dropped[j], 1 << w)
    assert tv(*rows) <= tv(*marks) + error
    return (len(rows[1]), nested, tv(*rows), tv(*marks), error)


if __name__ == "__main__":
    print("k m r tuples paths_with_multiple_hits tv_tuples tv_marks discard_sum")
    for m in range(7, 14):
        k = m-2
        for r in sorted({max(1, k//6), k//2, k-2}):
            print(k, m, r, *compare(k, m, r))
