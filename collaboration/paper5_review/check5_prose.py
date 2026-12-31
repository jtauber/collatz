"""Claude's checks of universal.md's prose (31 Dec 2026), beyond check5_universal and check5_section7.

  S3  §3's contradiction table: with the stated z, my propagation (check_pair_signs.certificate, written for the
      pair review) reaches exactly the listed (class, sum) in both branches, for every q mod 3 and sigma;
  S5  §5's onset inequalities as the prose states them, in exact rationals, with the direction of every gamma bound
      checked: 9p > (73/1539)n - 2673 > 9*282 and 9q > (2046/126797)n - 187(3 - 126797/80000) - 1447 > 63
      at n = 110000 (both bounds increase with n); also 2^1137 = 32 * 16^283;
  S2  §2's barrier claims at a tie, for all theta in (1, 3 - gamma), by exact endpoint comparison: the slope test
      theta + gamma*a > j passes exactly when a >= (0, 1, 2, 2)[j-1], j = 1..4, a <= j.
"""
from fractions import Fraction as Fr
import math

import check5_universal as cu
from check5_universal import R, STAGES, c8, certificate

G_LO, G_HI = Fr(126797, 80000), Fr(1539, 971)
assert 3 ** 80000 > 2 ** 126797 and 3 ** 971 < 2 ** 1539 and G_LO < math.log2(3) < G_HI

TABLE = {3: ((1, 4), (1, 4)), 5: ((1, 4), (1, 4))}
TABLE0 = {1: ((0, 7), (0, 7)), 7: ((1, 5), (0, 8))}
TABLE12 = {1: ((0, 8), (0, 6)), 7: ((1, 5), (0, 9))}


def s3():
    res = tuple((y - 21) % 32 for y in cu.Y8)
    for q in range(3):
        marks = tuple(res[c8.pi_pow(a, q)] for a in R)
        for s in (1, 3, 5, 7):
            z = -1 if s in (3, 5) else (-3 if q == 0 else -2)
            want = TABLE.get(s) or (TABLE0 if q == 0 else TABLE12)[s]
            c = certificate(marks, s, stages=STAGES, pivots=[0], zs=[z])
            assert c is not None and (tuple(c[2]), tuple(c[3])) == want, (q, s, c)
    print("S3 ok: all 12 (q mod 3, sigma) rows of §3's table reproduced: same z, same (class, sum) in both branches")


def s5(n=110000):
    # 8k - 5n = n(8/gamma - 5) + 8 theta/gamma; 8/gamma - 5 > 8/G_HI - 5 = 73/1539 (needs an UPPER bound of gamma)
    assert 8 / G_HI - 5 == Fr(73, 1539)
    # 8 theta/gamma > 5 since theta > 1 and gamma < G_HI
    assert 8 / G_HI > 5
    p9 = Fr(73, 1539) * n - 2673            # -2628 + 5 - 50
    assert p9 > 9 * 282
    # 118n - 187k = n(118 - 187/gamma) - 187 theta/gamma; 118 - 187/gamma > 118 - 187/G_LO = 2046/126797 (LOWER bound)
    assert 118 - 187 / G_LO == Fr(2046, 126797)
    # 187 theta/gamma < 187 theta < 187(3 - gamma) < 187(3 - G_LO)   (theta > 0, gamma > 1, gamma > G_LO)
    q9 = Fr(2046, 126797) * n - 187 * (3 - G_LO) - 1368 - 79
    assert q9 > 63
    assert 32 * 16 ** 283 == 2 ** 1137
    print(f"S5 ok: at n = {n}, 9p > {float(p9):.2f} > {9 * 282} and 9q > {float(q9):.3f} > 63, every gamma bound in"
          " the right direction; the code's q test (universal.py line 162) is this inequality with denominators cleared")


def s2():
    # theta ranges over the open interval (1, 3 - gamma). theta + gamma a > j for ALL such theta iff 1 + gamma a >= j;
    # for NO such theta iff 3 - gamma + gamma a <= j.
    for j, need in enumerate((0, 1, 2, 2), 1):
        for a in range(j + 1):
            if a >= need:   # must pass for every theta: 1 + gamma a >= j, using a lower bound of gamma
                assert 1 + G_LO * a >= j, (j, a)
            else:           # must fail for every theta: 3 + gamma (a - 1) <= j, using an upper bound of gamma
                assert a == 0 and 3 - G_LO <= j or 3 + G_HI * (a - 1) <= j, (j, a)
    print("S2 ok: at every tie the step-j barriers need (0, 1, 2, 2) further ones, for every theta in the open interval")


if __name__ == "__main__":
    s2()
    s3()
    s5()
    print("ALL PROSE CHECKS PASSED")
