"""Compare Claude's restriction table (p9_suffix_cover.py) with both suffix
calculations in the supplement's records.py.  Comparison only: the supplement is
loaded read-only from its extracted directory and none of its code is reused in
the independent scripts.

usage: python3 -I -B p9_compare_restrictions.py <restrictions.txt> <path/to/records.py>
"""
import sys
from fractions import Fraction as F
from runpy import run_path

table, recpath = sys.argv[1], sys.argv[2]
rec = run_path(recpath)              # does not run main(): __name__ != "__main__"
lower, alt = rec["lower"], rec["alternate_lower"]
R0 = {2: F(1), 10: F(36, 25)}
n = same = 0
impossible = 0
for line in open(table):
    b, rho, j, i, th = line.split()
    b, rho, j, i = int(b), int(rho), int(j), int(i)
    mine = None if th == "None" else F(th)
    a1 = lower(j, i, rho, b, R0[b])
    a2 = alt(j, i, rho, b, R0[b])
    n += 1
    impossible += mine is None
    if mine == a1 == a2:
        same += 1
    else:
        print("DIFF", b, rho, j, i, mine, a1, a2)
print(f"restrictions compared: {n}; identical in all three: {same}; impossible: {impossible}")
print("PASS" if n == same == 329026 else "FAIL")
