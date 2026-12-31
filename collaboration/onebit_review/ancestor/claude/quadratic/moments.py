"""Exact E_n from the histograms printed by moments.c, and the upper bounds
C <= (E_{n+1} - E_n) / (v log 4),  v log 4 = (1/3) log(729/256),
from AncestorGain.md (7a): the increments decrease to v (log 4) C.

usage: python3 moments.py HISTOGRAM_FILE"""
import sys
from fractions import Fraction as Fr
import math

hist, depth = {}, None
for line in open(sys.argv[1]):
    if line.startswith("depth"):
        depth = int(line.split()[1]); hist[depth] = []
    else:
        k, s, c = map(int, line.split()); hist[depth].append((k, s, c))

E = {0: Fr(1)}
for n in sorted(hist):
    assert sum(c for _, _, c in hist[n]) == 3**n
    E[n] = sum(Fr(c * 9**k, 4**s) for k, s, c in hist[n]) / 3**n

# rigorous enclosure of log(729/256) by the series log((1+x)/(1-x)) = 2 sum x^(2i+1)/(2i+1), x = 473/985
x = Fr(729 - 256, 729 + 256)
lo = 2 * sum(x**(2*i + 1) / (2*i + 1) for i in range(60))
hi = lo + 2 * x**121 / (121 * (1 - x*x))
vlog4_lo, vlog4_hi = lo / 3, hi / 3
assert abs(float(lo) - math.log(729/256)) < 1e-15

print(f"E_1 = {E[1]} (paper: 17/12)")
inc = {n: E[n + 1] - E[n] for n in range(max(E)) }
print(f"E_1 - E_0 = {inc[0]} (5/12), E_2 - E_1 = {inc[1]} (197/576)")
prev = None
for n in sorted(inc):
    ub = inc[n] / vlog4_lo          # rigorous: dividing by a lower bound of v log 4
    dec = "" if prev is None else ("  decreasing" if inc[n] < prev else "  NOT DECREASING")
    print(f"n={n:2d}  E_(n+1)-E_n = {float(inc[n]):.12f}   C <= {float(ub):.6f}{dec}")
    prev = inc[n]
n = max(inc)
print(f"exact last increment E_{n+1} - E_{n} = {inc[n]}")
