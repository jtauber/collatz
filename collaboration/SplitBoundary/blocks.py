"""Tail scores from consecutive cost histograms. Exact rational checks."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
import runpy

root = Path(__file__).resolve().parents[1]
test = runpy.run_path(str(root/'SplitConverse/test.py'))
barrier, a = test['barrier'], test['a']
h = defaultdict(Counter)
full = defaultdict(Counter)
for row in (root/'SplitConverse/counts.txt').read_text().splitlines()[1:]:
    n, s, count, *_ = map(int, row.split())
    full[n][s] = count
    h[n][s] = count - h[n][s-1]
    assert h[n][s] >= 0
for n in range(1, 17):
    assert sum(h[n].values()) == 3**(n-1)
    assert h[n][4*n] == 0


def tail(row, s):
    return sum(v for j, v in row.items() if j >= s)


def gap(n, s):
    return 3*tail(h[n], s) - tail(h[n+1], s+2)


def B(n, s):
    assert s >= n+2
    return max(0, h[n][s+1]-gap(n, s+1))


def lower(n, s):
    assert s >= n+3
    return sum(gap(n, c) for c in range(s, 4*n+3)) + B(n, s-1)


def total(n, s):
    return lower(n, s)+lower(n, s-1)


def check_direct():
    # Separate first-letter expansion on the small levels.
    previous = {0: 0}
    checks = pairchecks = 0
    for i in range(1, 10):
        M = 3**i
        cur = test['independent'](M, previous)[0]
        assert Counter(cur.values()) == +full[i]
        if i >= 2:
            n, m = i-1, M//3
            groups = Counter()
            values = Counter()
            for y, cost in previous.items():
                inc = sorted(cur[y+j*m]-cost for j in range(3))
                values[cost] += 6-sum(inc)
                if y % 3 == 2:
                    v = y*pow(2, -1, m) % m
                    assert previous[v] == cost+1
                    assert sorted(cur[v+j*m]-cost-1 for j in range(3)) == inc
                    groups[cost] += 1
                    pairchecks += 1
            assert groups == +h[n]
            for s in range(n+4, max(values)+1):
                assert total(n, s) <= tail(values, s)
                checks += 1
        previous = cur
    print('Direct pair checks:', pairchecks, 'tail lower bounds:', checks)


def rows():
    data = defaultdict(lambda: (0, 0))
    for n in range(5, 16):
        lo, hi = barrier(n)
        assert int(lo) == int(hi) and int(lo) < lo
        top = max(+full[n])
        for c in range(n+3, top+2):
            A = gap(n, c)+B(n, c-1)
            assert h[n][c] <= A <= 3*h[n][c] - 2*B(n, c)
        for s in range(int(lo)+2, top+1):
            z = s-int(lo)-1
            U = 2*3**(n-1)
            data[n, z] = F(total(n, s), U), F(tail(full[n], s), U)
    print('b k blocks min_bound first_depth excess not_certified_at_jstar')
    for b in range(1, 5):
        for k in range(1, 5):
            out = []
            for n in range(5, 17-k):
                for z in range(b, max(j for _, j in data)+1):
                    scores, masses = zip(*(data[i, z] for i in range(n, n+k)))
                    if sum(masses):
                        out.append((sum(scores)/sum(masses), n, z))
            weak = [(v,n,z) for v,n,z in out if v <= 6-3*a]
            assert all(v < 6-3*test['b'] for v, _, _ in weak)
            print(b, k, len(out), *min(out), len(weak))
            if b == 4 and k == 1:
                assert weak == [(1, 11, 4), (1, 13, 5)]
            if b == 4 and k == 2:
                assert min(out) == (F(451, 338), 11, 4)
                assert not weak and len(out) == 10


if __name__ == '__main__':
    check_direct()
    rows()
