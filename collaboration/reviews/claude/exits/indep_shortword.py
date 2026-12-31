"""Integer side of the short-word limit in exits.md section 4.

For fixed depth m, sum over odd exits y in (Y, (3Y+1)/2] of
  (largest gain of a first-exit path of at most m odd steps ending at y) / y,
found by the integer inverse map from y with every ancestor <= Y.
Compare with the exact B_m of indep_haar.py. Writes nothing.
"""
import sys
import time
from fractions import Fraction as Fr

import indep_haar as ih


def short_sum(Y, m):
    total = 0.0
    for y in range(Y + 1 + (Y % 2), (3 * Y + 1) // 2 + 1, 2):
        best = 0
        stack = [(y, 0, 1, 1)]          # ancestor, depth, 3^k, 2^s
        while stack:
            z, k, p3, p2 = stack.pop()
            if k == m:
                continue
            l = 1
            while ((z << l) - 1) // 3 <= Y:
                t = (z << l) - 1
                if t % 3 == 0:
                    q3, q2 = 3 * p3, p2 << l
                    if best == 0 or q3 * best[1] > best[0] * q2:
                        best = (q3, q2)
                    stack.append((t // 3, k + 1, q3, q2))
                l += 1
        if best:
            total += best[0] / (best[1] * y)
    return total


def main():
    Y = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 6
    ws_all = ih.words_upto(6)
    t0 = time.time()
    for m in (1, 2, 4, 6):
        ws = [w for w in ws_all if len(w) <= m]
        a, b = ih.atoms_method(m, ws)
        lo, hi = ih.enclose(a, b)
        s = short_sum(Y, m)
        print(f"m={m} Y={Y}: integer sum {s:.8f}  B_m {float(lo):.8f}  "
              f"difference {s-float(lo):+.2e}  ({time.time()-t0:.1f} s)")


if __name__ == "__main__":
    main()
