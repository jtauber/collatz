"""Finite controls for mesh.md. Python 3, with assertions enabled."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

here = Path(__file__).parent
tables = run_path(str(here / "occupation.py"))
transfer = run_path(str(here.parent / "split-paper/supplement/split_recovery.py"))["transfer"]


def path_check(costs, n):
    # Under the uniform final unit, each path prefix is a cylinder.
    # Work in sixteenths of a cost unit, with the centering enclosed.
    centers = [0]
    for j in range(1, n+1):
        lo, hi = tables["barrier"](j)
        assert int(16*lo) < 16*lo and int(16*lo) == int(16*hi)
        centers.append(1+int(16*lo))
    paths = [[16*costs[j][x % 3**j]-centers[j] for j in range(n+1)]
             for x in range(3**n) if x % 3]
    size = len(paths)
    max_step = max(max(b-a for a, b in zip(path, path[1:])) for path in paths)
    assert 0 < max_step <= 64
    checks = Counter()
    peaks = Counter(map(max, paths))
    ends = Counter(p[-1] for p in paths)
    tails = {v: [F(sum(p[i] > v for p in paths), size) for i in range(n+1)]
             for v in (0, 8, 24, 40)}
    for m in (1, 2, 3, 4, 5, 6, 8, 9):
        h = 2*m
        for jump in (0, 7, 14, 16, 20):
            # Measured worst conditional probability for a single rise.
            prob = F()
            twice = []
            for i in range(n):
                stride = 2*3**(i-1) if i else 1
                first = [next((j for j in range(i+1, min(i+h, n)+1)
                               if p[j] > p[i]+jump), 0) for p in paths]
                counts = Counter(j % stride for j, t in enumerate(first) if t)
                prob = max(prob, F(max(counts.values(), default=0)*stride, size))
                twice.append([bool(t and any(z > p[t]+jump for z in p[t+1:i+h+1]))
                              for t, p in zip(first, paths)])
            for i, events in enumerate(twice):
                stride = 2*3**(i-1) if i else 1
                counts = Counter(j % stride for j, ok in enumerate(events) if ok)
                assert max(counts.values(), default=0)*stride <= size*prob**2
                checks["prefixes"] += stride
                checks["double_rises"] += sum(events)
            assert prob < 1
            for v, bad in tails.items():
                threshold = v + 2*jump + max_step
                count = sum(y for x, y in peaks.items() if x > threshold)
                terminal = sum(y for x, y in ends.items() if x > threshold)
                # All placements of a monitor, including adverse placements
                # at opposite ends of two successive complete blocks.
                blocks = [range(i, i+m) for i in range(1, n-m+2, m)]
                for dates in product(*blocks):
                    grid = (0,) + dates
                    assert max(b-a for a, b in zip(grid, grid[1:]+(n,))) <= h
                    bound = sum(bad[i]+prob**2 for i in grid)
                    assert count <= size*bound
                    checks["grids"] += 1
                    checks["nonvacuous_grids"] += int(0 < count and bound < 1)
                for i in range(max(1, n-m+1), n+1):
                    bound = bad[i]+prob**2
                    assert terminal <= size*bound
                    checks["terminal"] += 1
                    checks["nonvacuous_terminal"] += int(0 < terminal and bound < 1)
    assert checks["double_rises"] and checks["nonvacuous_grids"]
    print("depth, units, scaled maximum increment:", n, size, max_step)
    print("rise and monitor checks:", sorted(checks.items()))


def residual_check(costs, depth):
    # Compare normalized residuals with their short-prefix replacements
    # using the exact total variation distance, before any asymptotic bound.
    f = [F(1)]
    laws = {}
    checks = Counter()
    for n in range(1, depth+1):
        diag = transfer([x*x for x in f], 2)
        f = transfer(f, 1)
        raw = [x*x-y for x, y in zip(f, diag)]
        total = sum(raw)
        assert all((x > 0) == bool(i % 3) for i, x in enumerate(raw))
        laws[n] = [x/total for x in raw]
        for l in range(2, n+1):
            point = [sum(laws[n][i::3**l]) for i in range(3**l)]
            for h in range(1, l):
                old = [laws[h][i % 3**h]/3**(l-h) for i in range(3**l)]
                assert sum(old) == sum(point) == 1
                tv = sum(abs(a-b) for a, b in zip(point, old))/2
                full = sum(abs(a-laws[h][i % 3**h]/3**(n-h))
                           for i, a in enumerate(laws[n]))/2
                assert tv <= full
                checks["projections"] += 1
                # Keep the actual prefix cost, so the restart test is stronger.
                inc = [a-costs[h][i % 3**h] for i, a in enumerate(costs[l])]
                for s in range(-1, max(inc)+2):
                    event = [i for i, x in enumerate(inc) if x > s and i % 3]
                    target = sum(point[i] for i in event)
                    repl = sum(old[i] for i in event)
                    unit = [x for x in costs[l-h] if x != 999]
                    rhs = F(sum(x+4 > s for x in unit), len(unit))
                    assert target <= repl+tv and repl <= rhs
                    checks["tail_tests"] += 1
                    checks["positive_tails_reduced"] += int(0 < target and rhs < 1)
                    checks["strict_tv_charge"] += int(target > repl)
                    # Only the positive part of the density excess on this
                    # event needs to be charged. Its sum is bounded by TV.
                    local = sum(max(point[i]-old[i], 0) for i in event)
                    assert target <= repl+local and local <= tv
                    checks["below_one_local"] += int(0 < target and rhs+local < 1)
                    checks["below_one_after_tv"] += int(0 < target and rhs+tv < 1)
    assert checks["strict_tv_charge"] and checks["below_one_local"]
    print("residual checks through depth", depth, sorted(checks.items()))


def finite_blocks():
    # Check the two allowances against the complete minimum histograms.
    from math import isqrt
    data = run_path(str(here / "halves.py"))
    rows = data["rows"]
    assert sorted(rows) == list(range(1, 17))
    print("k, length, allowance, target, windows, min and mean failures, worst min, worst mean:")
    for k in range(1, 5):
        m = 1+isqrt(isqrt((1 << (k*k))-1))
        target = F(1, 2**k*k*k)
        for allowance in (F(2**k, k*k), k):
            tails = []
            for n in range(1, 17):
                lo, hi = data["barrier"](n)
                assert int(lo+allowance) == int(hi+allowance)
                row = rows[n]
                assert sum(row.values()) == 2*3**(n-1)
                tails.append(F(sum(b for a, b in row.items()
                                   if a > int(hi+allowance)), sum(row.values())))
            blocks = [tails[i:i+m] for i in range(len(tails)-m+1)]
            minima = list(map(min, blocks))
            means = [sum(block)/m for block in blocks]
            print(k, m, allowance, target, len(blocks), sum(x > target for x in minima),
                  sum(x > target for x in means), max(minima), max(means))


def powers():
    # m_k = ceil(2^(p k^2 / 4)) equals the least m with m^4 >= 2^(p k^2).
    from math import isqrt
    tests = 0
    for p in range(1, 9):
        def m(k):
            a = 1 << (p*k*k)
            return 1+isqrt(isqrt(a-1))
        for k in range(1, 37):
            r = 1 + F(2*m(k+1), m(k))
            # The coefficient of both b_k and a_k^2 in (7).
            assert r*r <= (1 << (p*(k-1))) * (5*2**p)**2
            tests += 1
    print("rescaled coefficient tests:", tests)


if __name__ == "__main__":
    costs = tables["histograms"](10)
    path_check(costs, 10)
    residual_check(costs, 7)
    powers()
    finite_blocks()
