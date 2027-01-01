"""Finite checks for posterior.md and the high-threshold example. Standard library."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil
from pathlib import Path
import runpy

here = Path(__file__).resolve().parent
levels = runpy.run_path(str(here / "lifts.py"))["levels"]
converse = here.parent / "SplitConverse"
barrier = runpy.run_path(str(converse / "test.py"))["barrier"]


def excess():
    rows = defaultdict(Counter)
    for line in (converse / "counts.txt").read_text().splitlines()[1:]:
        n, s, count, *_ = map(int, line.split())
        rows[n][s] = count
    results = []
    for n, hist in sorted(rows.items()):
        assert sum(hist.values()) == 2*3**(n-1)
        lo, hi = barrier(n)
        assert ceil(lo) == ceil(hi)
        for t in range(ceil(hi), max(hist)+1):
            total = sum(v for s, v in hist.items() if s >= t)
            if total:
                mean = F(sum((s-t)*v for s, v in hist.items() if s >= t), total)
                ratio = F(total-hist[t], total)
                results.append((mean, ratio, n, t))
    print("Nonempty integer thresholds >= ceil(d_n), n through", max(rows), "tests", len(results))
    for j in (0, 1):
        m, r, n, t = max(results, key=lambda a: a[j])
        print(("max mean excess", "max successive ratio")[j], "at", (n, t), (m, r)[j])
    print("n=16  (threshold, conditional mean excess, successive ratio)")
    for m, r, n, t in results:
        if n == 16:
            print(t, str(m), f"{float(m):.6f}", f"{float(r):.6f}")
    return rows


def affine(rows):
    bound = F(0)
    count = 0
    costs = {}
    for n, v, new in levels(9):
        costs[n] = v
        m = len(v)
        assert Counter(x for x in v if x != 999) == +rows[n]
        doubled = paired = 0
        for y in range(m):
            if y % 3:
                doubled += abs(v[y]-v[2*y % m])
                assert v[y] <= v[2*y % m]+1
                assert all(1 <= new[y+j*m]-v[y] <= 4 for j in range(3))
            a, b = [v[z] for z in (y, (4*y+1) % m, (16*y+5) % m) if z % 3]
            paired += abs(a-b)
        assert 3*doubled <= 4*m and paired <= 10*m
        for d, b in product(range(-4, 5), (0, 1, -1, 3, 5, -12, 31, -257)):
            a = pow(2, d, m)
            shift = pow(2, min(d, 0), m)*b
            tot = sum(abs(v[y]-v[z]) for y in range(m)
                      if y % 3 and (z := (a*y+shift) % m) % 3)
            bound = max(bound, F(tot, m*(1+abs(d)+abs(b).bit_length())))
            count += 1
    print("L1 checks, depths 1..8, affine cases", count, "max integral/(1+|d|+bits(b))", bound)
    return costs


def residue(a, m):
    return a.numerator*pow(a.denominator, -1, m) % m


def prefix(w):
    g, c = F(1), F(0)
    for e in w:
        g *= F(3, 2**e)
        c += g/3
    return g, c


def transfer(f, cap=None):
    """Late transfer, either exact infinite geometric series or first cap letters."""
    m = 3*len(f)
    period = 2*len(f)
    result = [F(0)]*m
    for e in range(1, (cap or period)+1):
        weight = F(9, 4**e)
        if cap is None:
            weight /= 1-F(1, 4**period)
        a = pow(2, -e, m)
        for y, t in enumerate(f):
            result[(1+3*y)*a % m] += weight*t
    return result


def compare(costs, cap=5):
    late = [[F(1)]]
    for _ in range(5):
        late.append(transfer(late[-1]))
        assert sum(late[-1]) == len(late[-1])
    pairs = off = cells = lifts = increases = full = 0
    for i in range(4):
        m = 3**i
        groups = defaultdict(list)
        for w in product(range(1, cap+1), repeat=i):
            g, c = prefix(w)
            groups[residue(c, m)].append((w, g, c))
        for group in groups.values():
            t = sum(g*g for w, g, c in group)
            wrong = interaction = F(0)
            for w, g, c in group:
                for v, a, b in group:
                    pairs += 1
                    if w[:1] != v[:1]:
                        off += 1
                        wrong += g*g*a*a/t
                        interaction += g*a
                    d = sum(v)-sum(w)
                    shift = (c-b)/a
                    assert g/a == F(2)**d and (shift*2**max(0, -d)).denominator == 1
                    assert g*g/(a*a) == F(4)**d
                    for y in range(9):
                        assert residue((c+g*y-b)/a, 9) == residue(F(2)**d*y+shift, 9)
            assert wrong <= min(t, interaction)
        for l in range(1, 4):
            q = 3**l
            h = m*q
            direct = late[l]
            previous = direct
            for _ in range(i):
                previous, direct = direct, transfer(direct, cap)
            for cell, group in groups.items():
                cells += 1
                total = F(0)
                den = sum(g*g for w, g, c in group)
                for x in range(cell, h, m):
                    mix = F(0)
                    by_first = Counter()
                    for w, g, c in group:
                        y = residue((x-c)/g, q)
                        part = g*g*late[l][y]
                        mix += part
                        by_first[w[:1]] += part
                        if i:
                            e = w[0]
                            r = ((x << e)-1)//3 % (h//3)
                            assert direct[x]/(g*g) >= previous[r]/((g*2**e/3)**2)
                            increases += 1
                            if i+l <= 5:
                                assert late[i+l][x] >= F(9, 4**e)*late[i+l-1][r]
                                full += 1
                        assert (late[l][y] >= F(9**l, 4**costs[l][y])
                                if y % 3 else not late[l][y])
                    for (e,), val in by_first.items() if i else ():
                        assert val == F(9, 4**e)*previous[((x << e)-1)//3 % (h//3)]
                    assert mix == direct[x]
                    total += mix/den
                    lifts += 1
                assert total == q
    print("Ordered same-cell pairs", pairs, "distinct first letters", off)
    print("Mixture checks, prefix lengths 0..3, letters 1..5, full suffix lengths 1..3")
    print("Cell/depth combinations", cells, "lifts", lifts)
    print("Monotonicity comparisons, capped prefix", increases, "full geometric", full)


if __name__ == "__main__":
    compare(affine(excess()))
