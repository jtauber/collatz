"""Exact controls for discount.md. Run from any directory with Python 3."""
from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from itertools import product
from pathlib import Path
from runpy import run_path

halves = run_path(str(Path(__file__).with_name('halves.py')))
rows = halves['rows']
checks = Counter()


def floor(n):
    low, high = halves['barrier'](n)
    assert int(low) == int(high)
    return int(low)


def mean_cap(dist, t):
    return Q(sum(min(x, t)*a for x, a in dist.items()), sum(dist.values()))


def gap(left, right):
    """Both signs retained. Compare all corners with the integrated tails."""
    points = sorted({0, *left, *right})
    vals = [mean_cap(left, t)-mean_cap(right, t) for t in points]
    acc = pos = Q(0)
    for i, t in enumerate(points[:-1]):
        def tail(h):
            return Q(sum(v for k, v in h.items() if k > t), sum(h.values()))
        step = (points[i+1]-t)*(tail(left)-tail(right))
        acc += step
        pos += max(0, step)
        assert acc == vals[i+1]
        checks['intervals'] += 1
    assert max(vals) <= pos
    checks['strict cancellations'] += max(vals) < pos
    return max(vals), points[vals.index(max(vals))], pos


def trim():
    # Finite laws on 0,1,2,3 with five equally likely draws and all ties.
    laws = [dict(enumerate(h)) for h in product(range(6), repeat=4) if sum(h) == 5]
    for v, w in product(laws, repeat=2):
        k, _, _ = gap(v, w)
        left = k * 5
        a = v.copy()
        for h in range(1, 4):
            cut = min(a[h], left/h)
            checks['split atoms'] += 0 < cut < a[h]
            a[0] += cut
            a[h] -= cut
            left -= h*cut
        assert left == 0 and mean_cap(v, 3)-mean_cap(a, 3) == k
        assert all(mean_cap(a, t) <= mean_cap(w, t) for t in range(4))
        checks['trim pairs'] += 1
    print("trimming", sorted(checks.items()))
    checks.clear()


def trees():
    # Compare recursive variance, increment and initial-growth bounds exactly.
    for w in (Q(1, 2), Q(7, 10), Q(19, 20)):
        for u in (Q(1, 1000), Q(1, 10), Q(1, 2)):
            d = {0: 1-u, 1: u}
            last = u
            for j in range(5):
                m = sum(x*p for x, p in d.items())
                var = sum((x-m)**2*p for x, p in d.items())
                rho2 = w*w+(1-w)**2
                assert var <= rho2**j and last <= m <= (2*w)**j*u
                if j:
                    assert (m-last)**2 <= 2*(w-Q(1, 2))**2*rho2**(j-1)
                checks['tree laws'] += 1
                if j < 4:
                    new = Counter()
                    for (x, p), (y, q) in product(d.items(), repeat=2):
                        new[w*max(x, y)+(1-w)*min(x, y)] += p*q
                    assert sum(new.values()) == 1
                    d, last = new, m


def joined():
    cost = [[0]]
    for n, old, new in halves['levels'](10):
        if n == 1:
            cost.append(old)
        cost.append(new)
    for n, h in enumerate(cost[1:], 1):
        assert Counter(x for x in h if x != 999) == rows[n]
    with redirect_stdout(StringIO()):
        pairs = {n: halves['sample'](n, cost) for n in range(1, 6)}
    checks['direct triples'] = sum(sum(h.values()) for h in pairs.values())
    return pairs


def histograms():
    pairs = joined()
    print("p lambda n first_cap max_gap integrated_positive actual_positive")
    for p, lam in [(1, Q(3, 5)), (1, Q(1, 2)), (1, Q(1)), (2, Q(3, 4))]:
        for n in range(1, 9):
            c, cc = floor(n), floor(2*n)
            m, s = lam.numerator, lam.denominator
            def g(i, j):
                x, y = max(0, i-c), max(0, j-c)
                return (m*max(x, y)+(2*s-m)*min(x, y))**p
            def z(i):
                return (s*max(0, i-cc))**p
            left, right = Counter(), Counter()
            for (i, a), (j, b) in product(rows[n].items(), repeat=2):
                left[g(i, j)] += a*b
            for k, a in rows[2*n].items():
                right[z(k)] += a
            assert sum(left.values()) == (2*3**(n-1))**2
            assert sum(right.values()) == 2*3**(2*n-1)
            best, t, pos = gap(left, right)
            direct = '-'
            if n in pairs:
                total = sum(pairs[n].values())
                loss = 0
                a, b = Counter(), Counter()
                for (i, j, k, correction), h in pairs[n].items():
                    x, y = g(i, j), z(k)
                    a[x] += h
                    b[y] += h
                    loss += h*max(x-y, 0)
                assert a == Counter({x: 3*v for x, v in left.items()})
                assert b == Counter({y: 2*v for y, v in right.items()})
                direct = Q(loss, total*s**p)
                assert pos <= direct*s**p
                checks['joint comparisons'] += 1
            print(p, lam, n, Q(t, s**p), best/s**p, pos/s**p, direct)


if __name__ == '__main__':
    trim()
    trees()
    histograms()
    print(sorted(checks.items()))
