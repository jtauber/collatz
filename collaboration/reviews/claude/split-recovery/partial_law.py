"""Finite-depth look at the partial-observation law of section 6 and the
TV calculation of section 7 (Claude, review). Uses orbit_transfer.py only.

Section 6 asserts M_2(n) S(n,h) = M_2(h) S(h,h) + O(1). This prints, for each
depth n <= 10, the extreme values over 0 <= h <= n of the difference.
These are finite data only; they cannot test an O(1) claim.
Run: python3 -B partial_law.py
"""
import os
import sys
from math import fsum

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import orbit_transfer as ot

res = ot.run(10, "float")
E = {0: 1.0}
Shh = {0: 1.0}
for r in res:
    E[r["n"]] = r["E"]
    Shh[r["n"]] = r["S"][r["n"]]
print(" n  min_h diff   max_h diff   S(n,n)*E_n   S(n,0)*E_n   n*TV(K,Unif)")
for r in res:
    n = r["n"]
    diffs = [r["E"] * r["S"][h] - E[h] * Shh[h] for h in range(n + 1)]
    tv = 0.5 * fsum(abs(m - 1 / (n + 1)) for m in r["marg"])
    print(f"{n:2d}  {min(diffs):+.6f}    {max(diffs):+.6f}    {r['E']*r['S'][n]:.6f}     "
          f"{r['E']*r['S'][0]:.6f}     {n*tv:.6f}")

# Related calculation in section 7: predicted limit of n*TV(L(K), Unif) is
# (sum_j |d_j| + |B|)/(2D), d_j = b_j - D. Proxy D by b_10 (finite data only).
b = [1.0] + [E[j] - E[j - 1] for j in range(1, 11)]
D = b[10]
d = [x - D for x in b]
print(f"proxy D = b_10 = {D:.9f}; b_j = {[round(x, 6) for x in b]}")
print(f"proxy limit (sum|d_j| + |B|)/(2D) with j <= 10: {(fsum(map(abs, d)) + abs(fsum(d))) / (2 * D):.4f}")
