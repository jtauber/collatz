"""Cross-check of Claude's two independent methods, and of the author's
enclosures, at exact or high precision (Claude, review).

1. Full joint law P(K=j, x mod 3^n): brute force over class-word pairs
   (pairs_bruteforce.py) against the x -> 4x orbit transfer
   (orbit_transfer.py), exact rationals, n = 1..5. Every entry is compared.
2. The author's outward-rounded enclosures at depth 10 (imported read-only
   from ../../../split_recovery.py) must contain Claude's 40-digit values.
Run: uv run --offline --with mpmath python -B crosscheck.py
"""
import os
import sys
from fractions import Fraction as Fr

here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import pairs_bruteforce as pb
import orbit_transfer as ot


def orbit_joint(n):
    one = Fr(1)
    mus, tails_prev = [[one]], [[one]]
    for d in range(1, n + 1):
        mus.append(ot.transfer(mus[-1], 1, one))
        tails = [[v * v for v in mus[-1]]] + [ot.transfer(t, 2, one) for t in tails_prev]
        tails_prev = tails
    coll = sum(tails[0])
    rows = [[a - b for a, b in zip(tails[k], tails[k + 1])] for k in range(n)] + [tails[n]]
    return {x: [rows[j][x] / coll for j in range(n + 1)]
            for x in range(3 ** n) if tails[0][x] != 0}


for n in range(1, 6):
    J1, _ = pb.joint_law(n, pb.B_dfs(n))
    J2 = orbit_joint(n)
    assert set(J1) == set(J2), n
    assert all(J1[x] == J2[x] for x in J1), n
    print(f"n={n}: joint laws identical over {len(J1)} residues x {n+1} split values")

# 2. author's enclosures
sys.path.insert(0, os.path.normpath(os.path.join(here, "..", "..", "..")))
import split_recovery as sr
import mpmath
res = ot.run(10, "mp")
mine = (res[-1]["S"][10], res[-1]["S"][5])
cert = list(sr.enclose(10))[-1]          # [(lo,hi) at h=10, (lo,hi) at h=5]
mpmath.mp.dps = 40
for label, val, (lo, hi) in zip(("S(10,10)", "S(10,5)"), mine, cert):
    lo_m = mpmath.mpf(lo.numerator) / lo.denominator
    hi_m = mpmath.mpf(hi.numerator) / hi.denominator
    inside = lo_m <= val <= hi_m
    print(f"{label}: Claude {mpmath.nstr(val, 20)}; author's enclosure "
          f"[{mpmath.nstr(lo_m, 20)}, {mpmath.nstr(hi_m, 20)}], width "
          f"{mpmath.nstr(hi_m - lo_m, 3)}; inside: {inside}")
    assert inside
