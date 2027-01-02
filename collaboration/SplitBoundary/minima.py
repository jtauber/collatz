"""Integer checks for the interval estimate. Run with assertions enabled."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path
from fractions import Fraction


if not __debug__:
    raise RuntimeError("Enable assertions")
tables = run_path(str(Path(__file__).with_name("occupation.py")))
costs = tables["histograms"](11)
counts = Counter()


def offset(w):
    d = 0
    for i, e in enumerate(w):
        d = (d << e) + 3**i
    return d


def moves():
    assert [offset(w) for w in [(5, 2, 1), (1, 3, 4)]] == [23, 185]
    for n in range(1, 9):
        for u in range(3**(n-1)):
            y = 3*u-1
            r = (3*y+2)*pow(4, -1, 3**(n+1)) % 3**(n+1)
            assert (8*r-3*(2*y+1)-1) % 3**(n+1) == 0
            assert costs[n+1][r] <= min(2+costs[n][y], 3+costs[n][(2*y+1) % 3**n])
            r = (27*y+23)*pow(256, -1, 3**(n+3)) % 3**(n+3)
            assert (256*r-27*(y-6)-185) % 3**(n+3) == 0
            assert costs[n+3][r] <= 8+min(costs[n][y], costs[n][(y-6) % 3**n])
            counts["affine pairs"] += 2


def offsets(b):
    groups = defaultdict(list)
    for cuts in combinations(range(1, 2*b), b-1):
        a = (0,)+cuts+(2*b,)
        w = tuple(j-i for i, j in zip(a, a[1:]))
        p = offset(w)
        if w[0] % 2:
            groups[p*pow(4**b, -1, 3**b) % 3**b].append(p)
    # No real cutoff in these small examples. Retain the actual diameter.
    for x in range(2, 3**(b+1), 3):
        data = defaultdict(list)
        for p in groups[x % 3**b]:
            y, r = divmod(4**b*x-p, 3**b)
            assert not r
            j = 0
            while y % 3 != 2:
                y = 4*y+1
                j += 1
            assert j <= 2
            data[j].append((y+1)//3)
        if not data:
            # Empty exact-total sets are possible before the asymptotic range.
            continue
        j = max(data, key=lambda a: len(data[a]))
        v = data[j]
        assert len(set(v)) == len(v)
        yield x, j, v


def dense():
    for b in range(1, 11):
        n = 11-b
        N = 3**(n-1)
        B = [costs[n][3*u-1] for u in range(N)]
        A = []
        for x, j, v in offsets(b):
            if len(v) > len(A):
                A = [a-min(v) for a in v]
            counts["cylinders"] += 1
            for z in range(N):
                r = min(B[(a+4**(b+j)*z) % N] for a in v)
                assert costs[n+b][x+3**(b+1)*z] <= 2*b+2*j+r
                counts["lifts"] += 1
        if not A:
            continue
        H = (4**b+3**b-1)//3**b
        for u in range(N):
            d = B[u]-min(B[(u+h) % N] for h in range(H))
            if d:
                gain = sum(max(0, B[u]-min(B[(u+c+v) % N] for v in A))
                           for c in range(-max(A), H+1))
                assert gain >= d*len(A)
                counts["strict comparisons"] += 1
        print("length", b, "largest group", len(A), "diameter", max(A))


def gaps():
    for n in range(1, 12):
        N = 3**(n-1)
        s, _ = tables["thresholds"](n)
        B = [costs[n][3*u-1] for u in range(N)]
        for H in (1, 2, 7, 37, 127):
            Y = [min(B[(u+h) % N] for h in range(H)) for u in range(N)]
            for q in range(min(B)-1, max(B)+1):
                good = [i for i, x in enumerate(B) if x <= q]
                bad = N if not good else sum(max(0, j-i-H) for i, j in zip(
                    good, good[1:]+[good[0]+N]))
                assert bad == sum(y > q for y in Y)
                counts["gap identities"] += 1
            if n == 11:
                print("H", H, "mean drop", Fraction(sum(B)-sum(Y), N),
                      "remaining excess", Fraction(sum(max(0, y-s) for y in Y), N))


if __name__ == "__main__":
    moves()
    dense()
    gaps()
    print(dict(sorted(counts.items())))
