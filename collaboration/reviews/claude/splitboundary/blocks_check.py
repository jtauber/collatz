"""Independent check of SplitBoundary/blocks.md (body bf3fe0323620), sections 3-5.

F_e(x) = (3x+1)/2^e; C_n(y) is the least total exponent of a word of n letters reaching y mod 3^n, first letter
outermost, so C_{n+1}(x) = min over e >= 1 with (2^e x - 1)/3 a unit mod 3^n of e + C_n((2^e x - 1)/3).

Part 1 (my own costs, depths 1..DMAX+1): the facts the note uses about the recursion.
Part 2: the histogram bound (11) against the true tail scores, and identity (10).
Part 3: the table of section 5 recomputed from the archived histograms (SplitConverse/counts.txt), which are first
        compared with my own counts at every depth I computed.
Run: python3 -I -B blocks_check.py [DMAX]   (default 12; depth 13 children are then computed)
"""
import math, sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from pathlib import Path

DMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12

def next_costs(prev, n):
    """prev: costs mod 3^n (dict on units; n = 0: {0: 0}). Returns costs mod 3^(n+1)."""
    m, M = 3 ** n, 3 ** (n + 1)
    cur = {}
    for x in range(M):
        if x % 3 == 0: continue
        e = 1 if x % 3 == 2 else 2
        best = None
        v = (pow(2, e, 3 * M) * x - 1) // 3
        while best is None or e + n < best:          # every remaining word costs at least n
            y = v % m
            if n == 0 or y % 3:
                c = e + prev[y]
                if best is None or c < best: best = c
            e += 2; v = 4 * v + 1
        cur[x] = best
    return cur

costs = {0: {0: 0}}
for n in range(DMAX + 1):
    costs[n + 1] = next_costs(costs[n], n)

types = Counter(); pairs = 0; worst4 = 0
score = {}      # score[n][c] = sum of J over all unit cells of cost c at depth n
AB = {}         # AB[n][c] = (A_c, B_c) over first members (y = 2 mod 3)
hfirst = {}
for n in range(1, DMAX + 1):
    m = 3 ** n; C, D = costs[n], costs[n + 1]
    sc = Counter(); A = Counter(); B = Counter(); hf = Counter()
    half = pow(2, -1, m); half2 = pow(2, -1, 3 * m)
    for y, c in C.items():
        inc = tuple(sorted(D[y + j * m] - c for j in range(3)))
        types[inc] += 1
        if inc == (1, 2, 4):
            assert y in ((-1) % m, (-half) % m), (n, y)
        J = 6 - sum(inc); sc[c] += J
        assert J == inc.count(1) - inc.count(3) or inc == (1, 2, 4)
        assert C[2 * y % m] + 1 >= c                       # C_n(x) <= 1 + C_n(2x)
        if y % 3 == 2:
            v = y * half % m
            assert C[v] == c + 1
            assert tuple(sorted(D[(y + j * m) * half2 % (3 * m)] - c - 1 for j in range(3))) == inc
            pairs += 1; hf[c] += 1; A[c] += inc.count(1); B[c] += inc.count(3)
    score[n], AB[n], hfirst[n] = sc, (A, B), hf
assert set(types) <= {(1, 2, 4), (1, 2, 3), (1, 2, 2), (1, 1, 2), (1, 1, 1)}
assert types[(1, 2, 4)] == 2 * DMAX, types                 # exactly -1 and -1/2 at each depth
print(f"depths 1..{DMAX}: lift types", {"".join(map(str, k)): v for k, v in sorted(types.items())})
print(f"  124 only at -1 and -1/2; {pairs} pairs y, y/2 with cost +1 and equal increments; C_n(x) <= 1 + C_n(2x) everywhere")

tail = lambda row, s: sum(v for c, v in row.items() if c >= s)
def make(h):
    gap = lambda n, s: 3 * tail(h[n], s) - tail(h[n + 1], s + 2)
    bmin = lambda n, s: max(0, h[n][s + 1] - gap(n, s + 1))             # b_s
    L = lambda n, s: sum(gap(n, c) for c in range(s, 4 * n + 6)) + bmin(n, s - 1)
    return gap, bmin, L

# Part 2
mine = {n: Counter(costs[n].values()) for n in range(1, DMAX + 2)}
h = defaultdict(Counter)
for n in mine:
    for c in range(n, 4 * n + 2):
        h[n][c] = mine[n][c] - h[n][c - 1]
    assert +h[n] == +hfirst[n] if n <= DMAX else True
gap, bmin, L = make(h)
tests = slack = 0; ex = None
for n in range(1, DMAX + 1):
    A, B = AB[n]
    for s in range(n + 3, max(mine[n]) + 2):
        assert gap(n, s) == A[s] - B[s - 1]                                  # (10), identity
        assert h[n][s] <= A[s] <= 3 * h[n][s] - 2 * B[s]                     # (10), bounds
        assert B[s - 1] >= bmin(n, s - 1)
    for s in range(n + 4, max(mine[n]) + 1):
        true, low = tail(score[n], s), L(n, s) + L(n, s - 1)
        assert low <= true; tests += 1; slack += true > low
        if (n, s) == (11, 27): ex = (true, low)
print(f"(10) holds at every cost; (11): {tests} tails s >= n+4, bound <= true score in all, strict in {slack}")
if ex: print(f"  depth 11, tail from cost 27: true score {ex[0]}, bound {ex[1]}")

# Part 3
root = Path(__file__).resolve().parents[3]
full = defaultdict(Counter)
for row in (root / "SplitConverse/counts.txt").read_text().splitlines()[1:]:
    n, s, count = map(int, row.split()[:3]); full[n][s] = count
same = [n for n in mine if +full[n] == +mine[n]]
assert same == sorted(mine), "archived histograms differ from mine"
print(f"archived histograms equal mine at depths 1..{max(same)}; deeper ones (to {max(full)}) taken from the archive")
hh = defaultdict(Counter)
for n in full:
    for c in range(n, 4 * n + 2):
        hh[n][c] = full[n][c] - hh[n][c - 1]
        assert hh[n][c] >= 0
    assert sum(hh[n].values()) == 3 ** (n - 1)
gap, bmin, L = make(hh)
lo, hi = 1.5, 1.7
for _ in range(200):
    a = (lo + hi) / 2
    if a * math.log(a) - (a - 1) * math.log(a - 1) < math.log(3): lo = a
    else: hi = a
beta = 3 / (2 * math.log(a / (a - 1))); jstar = 6 - 3 * a
data = {}; zmax = 0
for n in range(5, 16):
    d = a * n + beta * math.log(n + 1)
    assert abs(d - round(d)) > 1e-6
    for s in range(math.ceil(d) + 1, max(full[n]) + 1):
        z = s - math.ceil(d); U = 2 * 3 ** (n - 1)
        data[n, z] = (Fr(L(n, s) + L(n, s - 1), U), Fr(tail(full[n], s), U)); zmax = max(zmax, z)
print(f"a = {a:.11f}, beta = {beta:.6f}, j* = {jstar:.8f}")
print("excess>=  block  nonempty  least bound  at depth  excess  at or below j*")
for b, k in ((2, 2), (3, 2), (4, 1), (4, 2)):
    out = []
    for n in range(5, 17 - k):
        for z in range(b, zmax + 1):
            sc = sum(data.get((i, z), (0, 0))[0] for i in range(n, n + k))
            ms = sum(data.get((i, z), (0, 0))[1] for i in range(n, n + k))
            if ms: out.append((sc / ms, n, z))
    weak = [(n, z) for v, n, z in out if v <= jstar]
    v, n, z = min(out)
    print(f"   {b}        {k}      {len(out):3d}      {str(v):>8}     {n:3d}     {z:3d}     {len(weak)}" + (f"  {weak}" if len(weak) <= 2 else ""))
