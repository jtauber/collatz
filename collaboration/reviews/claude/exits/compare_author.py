"""Compare the exact B_m of indep_haar.py with the enclosures of exits.py.

Imports the reviewed copy of exits.py (exits_copy.py) in this folder (read-only use of its
baseline generator) and checks lo <= B_m <= hi at each depth, and the
author's upper bound against B_m + T_m. Writes nothing.
"""
from fractions import Fraction as Fr

import exits_copy as exits
import indep_haar as ih


def main():
    M = 12
    ws_all = ih.words_upto(M)
    for k, count, lo, hi, bound in exits.baseline(M):
        ws = [w for w in ws_all if len(w) <= k]
        a, b = ih.atoms_method(k, ws)
        mlo, mhi = ih.enclose(a, b)
        ta, tb = ih.tail(ws, k)
        tlo, thi = ih.enclose(ta, tb)
        ok = lo <= mlo and mhi <= hi
        ok2 = bound >= mhi + tlo
        print(k, count, ok, ok2,
              f"author width {float(hi-lo):.1e}",
              f"author tail - ours {float(bound - hi - (thi+tlo)/2):+.1e}")
        assert ok and ok2


if __name__ == "__main__":
    main()
