"""Sizes of a Lean certificate for 'no m-cycles with m <= 91' (terras/HERCHER91_PLAN.md).

    python3 -m cycles.lean_hercher_sizes                    # n = 91: every point is killed
    python3 -m cycles.lean_hercher_sizes --n 92             # one survivor, K = q_43
    python3 -m cycles.lean_hercher_sizes --window whole     # without Hercher's window: fails

One strip covers every m <= n.  Its points are those of terras/Cycles/MStrip.lean
(strip_ineqs, log 2 and log 3 to 45 places, members >= 2^71) with K < K1'(n) from
KBound.lean's certificate (rho = 65/41).  Each point (K, p) is killed by an exact integer
form of Hercher's Theorem 21 with Simons-de Weger's Corollary 5 outside the window:

    Lambda <= (n - m2)/2^71 + 1/(Y1 - 1) + (m2 - 1)/(Y2 - 1)

for some window size 1 <= m2 <= n, where Y1 and Y2 are floors for the run starts in the
window: the smallest has start + 1 >= Y1, and the others start + 1 >= Y2 (the two-floor
lemma).  With v = (m2/n) K / (1 + rho + ... + rho^(m2-1)) and c = (1 + rho)/2:

    B m2 K Q^(m2-1) >= a1 n E(m2),            Y1^B <= 2^a1    (so Y1 <= 2^v)
    B m2 K Q^(m2-1) (P+Q) >= 2 Q a2 n E(m2),  Y2^B <= 2^a2    (so Y2 <= 2^(c v))

where rho = P/Q > log2 3 and E(m) = sum_{j<m} P^j Q^(m-1-j).  Lambda is bounded below by
(p L2LO - K L3HI)/10^45.  Everything here is exact integer arithmetic.
"""

from __future__ import annotations

import argparse
import math
from collections import Counter
from fractions import Fraction

from . import lean_mcert as M
from .lean_mcycle_sizes import k1_cert
from .numbers import set_precision

S71 = 2**71


def iroot_floor(x: int, k: int) -> int:
    """The largest y with y^k <= x."""
    lo, hi = 0, 1 << (x.bit_length() // k + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**k <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


_FLOOR: dict[tuple[int, int], int] = {}


def floor_pow2(a: int, B: int) -> int:
    """A Y close below 2^(a/B), with Y^B <= 2^a: with a = qB + r,
    Y = floor(2^q t / 2^20) where t = floor(2^(r/B + 20))."""
    key = (a, B)
    if key not in _FLOOR:
        q, r = divmod(a, B)
        t = iroot_floor(1 << (r + 20 * B), B)
        _FLOOR[key] = (t << q) >> 20
    return _FLOOR[key]


def strip(n: int, K1: int):
    k, basis = M.choose_basis(n, K1)
    (qk, pk), (qk1, pk1), _ = basis
    alo, ahi = M.a_range(basis, n, K1)
    rows, pts = [], []
    for a in range(alo, ahi + 1):
        blo, bhi = M.b_range(basis, a, n, K1)
        rows.append((a, blo, bhi))
        for b in range(blo, bhi + 1):
            K, p = a * qk + b * qk1, a * pk + b * pk1
            assert M.in_region(K, p, n, K1), (a, b)
            pts.append((K, p))
    return k, basis, (alo, ahi), rows, pts


def kill(K: int, p: int, n: int, P: int, Q: int, B: int, E: dict, window: str):
    """The best (margin, m2, Y1, Y2) for this point, or None."""
    lam = p * M.L2LO - K * M.L3HI
    best = None
    m2s = range(1, n + 1) if window != "whole" else [n]
    for m2 in m2s:
        num, den = B * m2 * K * Q ** (m2 - 1), n * E[m2]
        a1 = min(num // den, 1024 * B)
        if window == "crude":
            a2 = a1
        else:
            a2 = min(num * (P + Q) // (2 * Q * den), 1024 * B)
        Y1, Y2 = floor_pow2(a1, B), floor_pow2(a2, B)
        assert Y1**B <= 1 << a1 and Y2**B <= 1 << a2
        if Y1 < 2 or Y2 < 2:
            continue
        lhs = lam * S71 * (Y1 - 1) * (Y2 - 1)
        rhs = M.D45 * ((n - m2) * (Y1 - 1) * (Y2 - 1) + S71 * (Y2 - 1) + S71 * (m2 - 1) * (Y1 - 1))
        if lhs > rhs:
            r = Fraction(lhs, rhs)
            if best is None or r > best[0]:
                best = (r, m2, Y1, Y2)
    return best


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=91)
    ap.add_argument("--rho", default="485/306", help="P/Q > log2 3 for Lemma 20 in the window")
    ap.add_argument("--bits", type=int, default=1, help="floors to 1/BITS of a bit (1: Y = 2^a)")
    ap.add_argument("--window", choices=("two", "whole", "crude"), default="two",
                    help="two: window of any size, two floors; whole: the whole cycle only; "
                         "crude: one floor (v) for every run start in the window")
    args = ap.parse_args(argv)
    set_precision(400)
    M.check_logs()
    rho = Fraction(args.rho)
    P, Q, n, B = rho.numerator, rho.denominator, args.n, args.bits
    assert 3**Q < 2**P, "rho must exceed log2 3"
    E = {m: sum(P**j * Q ** (m - 1 - j) for j in range(m)) for m in range(1, n + 1)}
    K1, ka, kb = k1_cert(n, Fraction(65, 41))
    k, basis, (alo, ahi), rows, pts = strip(n, K1)
    (qk, _), (qk1, _), _ = basis
    print(f"n = {n}, rho = {rho}, floors to 1/{B} bit, window = {args.window}")
    print(f"K1'({n}) = {K1}  (KBound certificate: a = {ka}, b = {kb})")
    print(f"strip basis: convergents {k} and {k + 1} (q = {qk}, {qk1}); a in [{alo}, {ahi}] "
          f"({ahi - alo + 1} values), at most {max(h - l + 1 for _, l, h in rows)} b per a; "
          f"{len(pts)} points")
    worst, used, surv = None, Counter(), []
    for K, p in pts:
        r = kill(K, p, n, P, Q, B, E, args.window)
        if r is None:
            surv.append((K, p))
            continue
        used[r[1]] += 1
        if worst is None or r[0] < worst[0]:
            worst = (r[0], r[1], K)
    print(f"killed {len(pts) - len(surv)}, survivors {len(surv)}")
    if worst:
        print(f"smallest margin {math.log2(worst[0]):.2f} bits at K = {worst[2]} (m2 = {worst[1]})")
        print("window sizes m2 used:", ", ".join(f"{m2}: {c}" for m2, c in sorted(used.items())))
    for K, p in surv[:10]:
        print(f"  survivor K = {K}, p = {p}")


if __name__ == "__main__":
    main()
