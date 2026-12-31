"""Compare the author's integer bounds B_{a,h} with scan.c at sample frequencies.

Imports the author's column() (collaboration/suffix_certificate.py). For each
sample h and active a, reports (B_{a,h} - 1 - ERR P_a)/S - |Y_a(h)|_mine,
in units of P_a. Run from collaboration/:
  python3 -B reviews/claude/suffix-certificate/compare_samples.py
"""
import os
import sys
from fractions import Fraction as F

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(here, "..", "..", "..")))
from finite_window import S, ERR, data  # noqa: E402
from suffix_certificate import column  # noqa: E402

mine = {}
for line in open(os.path.join(here, "scan_out.txt")):
    t = line.split()
    if t[0] == "Y":
        mine[int(t[1]), int(t[2])] = F(t[3])
units, lower, P, D, N, kmin = data(512, 5)
worst = 0
rows = 0
for h in sorted({h for h, _ in mine}):
    col = column(h, units, lower, P)
    for a in range(39, 87):
        theirs = F(col[a]-1-ERR*P[a], S)
        diff = (theirs-mine[h, a])/P[a]
        worst = max(worst, abs(diff))
        rows += 1
    print("h", h, "a=60:", float(F(col[60]-1-ERR*P[60], S)/P[60]),
          float(mine[h, 60]/P[60]))
print(rows, "pairs; max |difference| per prefix", float(worst),
      "(author allowance per prefix 2^-34 =", 2**-34, ")")
