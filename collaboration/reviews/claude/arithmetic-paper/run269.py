"""Independent check of the arithmetic paper §B6 (Claude, 1 Jan 2027), written without reading depth_five.py.
K(r, Y) = least k such that two odd starts x, y in (Y/2, Y] with first valuations 4 and 6 reach r with clocks
(k, s) and (k+1, s+1), every odd vertex before arrival (starts included) in (r, Y].
An inverse path from r gives a start x with caps [max vertex, 2x - 1]. We enumerate all inverse paths from r = 269
with every vertex in (r, YMAX], keep the starts by (depth, total, first valuation), and intersect interval unions."""
import sys
from fractions import Fraction as F
from math import floor
r, YMAX = 269, 49519045
sys.setrecursionlimit(100)
iv = {}                                 # (k, s, v) -> list of (lo, hi) integer cap intervals
def dfs(z, k, s, m):
    # z is the current vertex (reached from r by k inverse steps with total s); m = max vertex so far (excluding r)
    e = 1
    while True:
        num = (1 << e) * z - 1
        x = num // 3
        if x > YMAX:
            break
        if num % 3 == 0 and x > r:
            mm = max(m, x)
            if e in (4, 6):
                lo, hi = mm, 2 * x - 1
                if lo <= hi:
                    iv.setdefault((k + 1, s + e, e), []).append((lo, hi))
            if k + 1 < 9 and x % 3:
                dfs(x, k + 1, s + e, mm)
            elif k + 1 == 8 and x % 3:   # depth-9 starts only matter with first valuation 6
                e9 = 1
                while True:
                    n9 = (1 << e9) * x - 1; x9 = n9 // 3
                    if x9 > YMAX: break
                    if e9 == 6 and n9 % 3 == 0 and x9 > r:
                        lo, hi = max(mm, x9), 2 * x9 - 1
                        if lo <= hi: iv.setdefault((9, s + e + 6, 6), []).append((lo, hi))
                    e9 += 1
        e += 1
dfs(r, 0, 0, 0)

def union(ints):
    ints = sorted(ints); out = []
    for lo, hi in ints:
        if out and lo <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], hi))
        else:
            out.append((lo, hi))
    return out
def inter(a, b):
    i = j = 0; out = []
    while i < len(a) and j < len(b):
        lo, hi = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if lo <= hi: out.append((lo, hi))
        if a[i][1] < b[j][1]: i += 1
        else: j += 1
    return out
feas = {}
for k in range(1, 9):
    acc = []
    for (kk, s, v), L in iv.items():
        if kk == k and v == 4 and (k + 1, s + 1, 6) in iv:
            acc += inter(union(L), union(iv[(k + 1, s + 1, 6)]))
    feas[k] = union(acc)
def K(Y):
    for k in range(1, 9):
        if any(lo <= Y <= hi for lo, hi in feas[k]): return k
    return None
a, b = 44021802, 49519044
print("K just before, at, and just after the run:", K(a - 1), K(a), K(b), K(b + 1))
# the whole run: no k <= 7 anywhere on [a, b], and k = 8 covers [a, b]
lower = union([iv_ for k in range(1, 8) for iv_ in feas[k]])
print("depths <= 7 meet the run:", inter(lower, [(a, b)]))
print("depth 8 covers the run:", inter(feas[8], [(a, b)]) == [(a, b)])
# the example pair and the (B.6) interval at r = 269
B6 = F(2 ** 27, 729)
lo6 = floor(B6 * (r - 9)); hi6 = B6 * (r - F(3 ** 7 - 2 ** 7, 2 ** 8))
print("(B.6) at r=269: %d <= Y < %s (= %.3f)" % (lo6, hi6, float(hi6)))
def fwd(x):
    z, k, s, m, v0 = x, 0, 0, x, None
    while z != r:
        w = 3 * z + 1; v = 0
        while w % 2 == 0: w //= 2; v += 1
        v0 = v if v0 is None else v0
        z = w; k += 1; s += v
        if z != r: m = max(m, z)
        if k > 20 or z <= r and z != r: return None
    return v0, (k, s), m
for x in (44023045, 29348629):
    print("start", x, "first valuation, clocks, max vertex:", fwd(x))
(v1, c1, m1), (v2, c2, m2) = fwd(44023045), fwd(29348629)
print("example caps:", max(m1, m2), "to", min(2 * 44023045, 2 * 29348629) - 1)
