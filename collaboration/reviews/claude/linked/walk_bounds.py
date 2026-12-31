"""Checks of the two walk facts linked.md uses (cited there from ternary.md §3
and pairs.md §4; the same statements are Paper 4, Appendix A.1 (A1) and A.2).

1. Marked cuts (pairs.md §4 / Paper 4 A.2): every binary word of length s and
   weight b with height h = gamma*b - s > 0 has at least h/beta cyclic cuts
   (with multiplicity) whose rotation has all partial heights > 0.
   Exhaustive for s <= 20, exact integer tests:
      height_j > 0  <=>  3^(A_j) > 2^j,
      cnt*beta >= h <=>  3^(cnt-b) >= 2^(cnt-s)   (as rationals).
2. Three-part bound with u = 0 (ternary §3 / Paper 4 (A1)):
      Q(s,b) = P_{s,b} p^b q^(s-b) <= C (1+x) (1+s)^(-3/2),  x = gamma b - s > 0.
   Exact P_{s,b} for all s <= SMAX, all b; reports max of the normalised
   ratio, and min of Q(s,b) s^(3/2) on bounded heights 0 < x <= 3 (s >= 100),
   which is the "order n^(-3/2)" lower bound for the denominators.
"""
import math, sys
from fractions import Fraction
from itertools import combinations

SMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 3000

def cfun(j):
    a = 0
    while 3 ** a < 2 ** j:
        a += 1
    return a

# ---- 1. marked cuts, exhaustive
tot = 0; worst = None; fails = 0
for s in range(1, 21):
    for b in range(0, s + 1):
        if 3 ** b <= 2 ** s:      # height <= 0
            continue
        for ones in combinations(range(s), b):
            w = [0] * s
            for i in ones:
                w[i] = 1
            cnt = 0
            for cut in range(s):
                A = 0; ok = True
                for j in range(1, s + 1):
                    A += w[(cut + j - 1) % s]
                    if 3 ** A <= 2 ** j:
                        ok = False; break
                if ok:
                    cnt += 1
            tot += 1
            if not (Fraction(3) ** (cnt - b) >= Fraction(2) ** (cnt - s)):
                fails += 1
            # slack cnt*beta/h
            beta = math.log2(3) - 1
            h = b * math.log2(3) - s
            sl = cnt * beta / h
            if worst is None or sl < worst[0]:
                worst = (sl, s, b, w)
print(f"marked cuts: {tot} words with positive height (s<=20), failures {fails}")
print(f"  smallest cnt*beta/h = {worst[0]:.6f} at s={worst[1]}, b={worst[2]}, word={''.join(map(str, worst[3]))}")

# ---- 2. three-part bound (u = 0), exact counts
g = math.log2(3); p = 1 / g; q = 1 - p
lp, lq = math.log(p), math.log(q)
C = [cfun(j) for j in range(SMAX + 1)]
row = {0: 1}
hi = (0, None); lo = (9e9, None)
for s in range(1, SMAX + 1):
    new = {}
    for u, v in row.items():
        if u >= C[s]:
            new[u] = new.get(u, 0) + v
        if u + 1 >= C[s]:
            new[u + 1] = new.get(u + 1, 0) + v
    row = new
    for b, v in row.items():
        x = g * b - s
        if x <= 0:
            continue
        lQ = math.log(v) + b * lp + (s - b) * lq
        val = math.exp(lQ + 1.5 * math.log(1 + s)) / (1 + x)
        if val > hi[0]:
            hi = (val, (s, b, round(x, 4)))
        if s >= 100 and x <= 3:
            v2 = math.exp(lQ + 1.5 * math.log(s))
            if v2 < lo[0]:
                lo = (v2, (s, b, round(x, 4)))
print(f"three-part bound, s<={SMAX}: max Q(s,b)(1+s)^1.5/(1+x) = {hi[0]:.6f} at (s,b,x)={hi[1]}")
print(f"  min Q(s,b) s^1.5 over 0<x<=3, 100<=s<={SMAX}: {lo[0]:.6f} at (s,b,x)={lo[1]}")
