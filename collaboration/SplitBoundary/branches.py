"""Exact integer checks for the prefix count and first split in branches.md."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
from runpy import run_path


def words(n, budget):
    # Every composition up to budget via its strictly increasing partial sums.
    for sums in combinations(range(1, budget+1), n):
        w = tuple(s-t for s, t in zip(sums, (0,)+sums))
        x = 0
        for e in reversed(w):
            x = ((3*x+1)*pow(2, -e, 3**n)) % (3**n)
        yield w, sums, x


def splits(n, s, floor, output, freq):
    # Direct trie from the full words. Keep all children at each eligible parent.
    children = [defaultdict(set) for _ in range(n)]
    for w, sums, x in output:
        for i in range(n):
            children[i][x, w[:i]].add(w[i])
            if sums[i] < floor[i+1]:
                break

    @lru_cache(None)
    def success(t, u):
        return sum(f for v, f in freq[t].items() if v <= u)

    def loss(t, u):
        return sum(success(t-1, u-e) for e in range(1, u+1)) - success(t, u)

    # Independently build the restricted prefix cost histogram, one depth
    # at a time. Both tilted formulas simplify after multiplying by 3^n.
    hist = Counter({0: 1})
    excess_total = 0
    for i, level in enumerate(children):
        t = n-i
        t_count = sum(k*success(t, s-u) for u, k in hist.items())
        r_count = sum(k*loss(t, s-u) for u, k in hist.items())
        direct = sum(len(C)-1 for C in level.values())
        assert (len(level), direct) == (t_count, r_count)
        excess_total += direct
        after = Counter()
        for u, k in hist.items():
            for v in range(max(u+1, floor[i+1]), s-t+2):
                after[v] += k
        hist = after

    if not any(floor):
        assert excess_total == len(output)-success(n, s)
        assert len(children[0]) == success(n, s)
    j = n//2
    multiplicity = Counter(x for x, _ in children[j])
    marked = set()
    grouped = 0
    for h in range(1, j):
        groups = Counter((x, w[:h]) for x, w in children[j])
        large = sum(k for k in groups.values() if k >= 2)
        charged = sum(len(C)-1 for i in range(h, j) for C in children[i].values())
        assert large <= 2*charged
        grouped += 1
        if h == 1:
            marked = {x for (x, _), v in groups.items() if v >= 2}
    return excess_total, grouped, (len(multiplicity), len(children[j]), len(marked))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    source = run_path(str(Path(__file__).with_name("occupation.py")))
    nmax = 8
    costs = source["histograms"](nmax)
    freq = [Counter(arr) for arr in costs]
    d, a = zip(*([ (0, 0) ] + [source["thresholds"](i) for i in range(1, nmax+1)]))
    count = checked = grouped = 0
    print("depth, budget, words, cells, excess, floor-2 cells / prefixes / cells with repeated first letter at cut")
    for n in range(1, nmax+1):
        for s in range(max(n, d[n]-2), d[n]+2):
            data = list(words(n, s))
            assert len(data) == comb(s, n)
            assert {x for _, _, x in data} == {x for x, k in enumerate(costs[n]) if k <= s}
            count += len(data)
            floors = [[0]*(n+1), [0]+[a[j]+1 for j in range(1, n+1)],
                      [0]+[a[j]-1 for j in range(1, n+1)],
                      [d[n]-d[n-j]-2 for j in range(n+1)]]
            for k, floor in enumerate(floors):
                R, g, info = splits(n, s, floor, data, freq)
                checked += n
                grouped += g
                if k == 0:
                    excess = R
                if k == 2 and s == d[n]:
                    print(n, s, len(data), len(data)-excess, excess, *info)
    print("words across budgets:", count)
    print("checks of each of (4), (8):", checked)
    print("pruned group bounds:", grouped)


if __name__ == "__main__":
    main()
