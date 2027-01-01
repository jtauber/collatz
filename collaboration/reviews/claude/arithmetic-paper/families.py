"""Independent check of (B.6) and the three (B.1) families (Claude, 1 Jan 2027), by the inverse search of run269.py.
For each target r in a family, compute the exact K(r, Y) profile over the stated cap interval and a margin around it."""
from fractions import Fraction as F
from math import floor, ceil

def profile(r, YMAX, KMAX):
    iv = {}
    def dfs(z, k, s, m):
        e = 1
        while True:
            num = (1 << e) * z - 1; x = num // 3
            if x > YMAX: break
            if num % 3 == 0 and x > r:
                mm = max(m, x)
                if e in (4, 6) and mm <= 2 * x - 1:
                    iv.setdefault((k + 1, s + e, e), []).append((mm, 2 * x - 1))
                if k + 1 < KMAX + 1 and x % 3:
                    dfs(x, k + 1, s + e, mm)
            e += 1
    dfs(r, 0, 0, 0)
    def union(ints):
        out = []
        for lo, hi in sorted(ints):
            if out and lo <= out[-1][1] + 1: out[-1] = (out[-1][0], max(out[-1][1], hi))
            else: out.append((lo, hi))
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
    for k in range(1, KMAX + 1):
        acc = []
        for (kk, s, v), L in iv.items():
            if kk == k and v == 4 and (k + 1, s + 1, 6) in iv:
                acc += inter(union(L), union(iv[(k + 1, s + 1, 6)]))
        feas[k] = union(acc)
    return feas, inter, union

def check(r, lo, hi, want, KMAX):
    """K = want on all integer caps lo..hi, and K < want at lo-1 and hi+1."""
    feas, inter, union = profile(r, hi + 1, KMAX)
    lower = union([x for k in range(1, want) for x in feas[k]])
    none_lower = inter(lower, [(lo, hi)]) == []
    covered = inter(feas[want], [(lo, hi)]) == [(lo, hi)]
    def K(Y):
        for k in range(1, KMAX + 1):
            if any(a <= Y <= b for a, b in feas[k]): return k
    return none_lower and covered, K(lo - 1), K(hi + 1)

B6 = F(2 ** 27, 729)
print("(B.6): K = 8 on floor(B6 (r-9)) <= Y < B6 (r - 2059/256)")
for r in (269, 647, 269 + 1458, 647 + 1458, 269 + 729 * 42, 647 + 729 * 42, 269 + 1458 * 700, 647 + 1458 * 700):
    lo = floor(B6 * (r - 9)); hi = ceil(B6 * (r - F(3 ** 7 - 2 ** 7, 2 ** 8))) - 1
    ok, before, after = check(r, lo, hi, 8, 9)
    print(f"  r={r:8d} (mod 729 = {r % 729}) caps {lo}..{hi} ({hi - lo + 1}): K=8 throughout {ok}; outside the interval K = {before}, {after}")
print("(B.1): K = 6 on (2^(n+2) r - L)/81 <= Y < (2^(n+2) r - H)/81")
for n, res, L, H in ((24, 43, 1051318, 1049131), (24, 53, 2491574, 524651), (25, 143, 1051318, 1049131)):
    for r in (res, res + 162, res + 162 * 37):
        num = 2 ** (n + 2) * r
        assert (num - L) % 81 == 0 and (num - H) % 81 == 0
        lo, hi = (num - L) // 81, (num - H) // 81 - 1
        ok, before, after = check(r, lo, hi, 6, 7)
        print(f"  n={n} r={r:6d}: caps {lo}..{hi} ({hi - lo + 1}): K=6 throughout {ok}; just outside K = {before}, {after}")
