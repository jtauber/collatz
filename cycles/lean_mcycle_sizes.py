"""Sizes of a Lean certificate for 'no m-cycles with m <= MMAX' (terras/MCYCLES_PLAN.md).

    python3 -m cycles.lean_mcycle_sizes --mmax 82
    python3 -m cycles.lean_mcycle_sizes --mmax 84 --rho 485/306

Only Lean-friendly ingredients are used, with X0 = 2^71 - 1:
  Cor 5      x0^m 2^N <= (x0+1)^m 3^K  (x0 = least member), so 0 < Lambda < m/X0
  Lemma 7'   2^(K Q^(m-1)) <= (x0+1)^(E_m),  E_m = sum_{j<m} P^j Q^(m-1-j),  rho = P/Q > log2 3,
             i.e. x0 + 1 >= 2^(K/D'),  D' = 1 + rho + ... + rho^(m-1)
  measure    2^N <= 2^172 K^58 (2^N - 3^K)        (gap_all59, mmusson/collatz)
so K < K1'(m) (no continued-fraction reduction), and every lattice candidate (K, N) with K < K1'
and 0 < N - K log2 3 < m/(X0 ln 2) must fail Lemma 7'.  K1' is the least K1 that passes the
certificate of terras/Cycles/KBound.lean (oddCount_lt): K1 < 2^b and
E_m (231 + a + 58 b) <= K1 Q^(m-1), with m <= 2^a (exact integers).  For each m this prints K1',
the convergent basis (q_n, q_{n+1}) and coefficient range |a| <= A used to list the candidates
(as in cf.strip_points), the number of candidates and how many survive.  Floats are used for the
margins (estimates); the candidates themselves come from the certified strip_points.
"""

from __future__ import annotations

import argparse
import math
from fractions import Fraction

from .cf import convergents, delta_fixed_point, strip_points
from .mcycles import lambda_of
from .numbers import LN2, I, set_precision

X0 = 2**71 - 1


def d_prime(m: int, rho: Fraction) -> Fraction:
    return sum(rho**j for j in range(m))


def e_m(m: int, rho: Fraction) -> int:
    """E_m = sum_{j<m} P^j Q^(m-1-j), so that E_m / Q^(m-1) = D'."""
    P, Q = rho.numerator, rho.denominator
    return sum(P**j * Q ** (m - 1 - j) for j in range(m))


def k1_cert(m: int, rho: Fraction) -> tuple[int, int, int]:
    """The least K1, with a and b, that passes KBound.lean's certificate:
    m <= 2^a, K1 < 2^b, E_m (231 + a + 58 b) <= K1 Q^(m-1)."""
    a = (m - 1).bit_length()
    E, Qm = e_m(m, rho), rho.denominator ** (m - 1)
    b = 1
    while True:
        K1 = -(-E * (231 + a + 58 * b) // Qm)
        if K1 < 2**b:
            return max(K1, 1), a, b
        b += 1


def k1_prime(m: int, rho: Fraction) -> int:
    return k1_cert(m, rho)[0]


def basis_and_range(Q: int, eta_hi: Fraction) -> tuple[int, int]:
    """The convergent index n and coefficient bound A that cf.strip_points uses."""
    conv = convergents()
    best = None
    for n in range(len(conv) - 2):
        cost = Fraction(Q, conv[n + 2][1]) + eta_hi * conv[n + 1][1]
        if best is None or cost < best[0]:
            best = (cost, n)
    n = best[1]
    p1, q1 = conv[n + 1]
    S, Dlo, _ = delta_fixed_point(400)
    theta1 = abs(Fraction(p1 * S - q1 * Dlo, S))
    return n, int(Q * theta1 + eta_hi * q1) + 1


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--mmax", type=int, default=82)
    ap.add_argument("--rho", default="65/41", help="rational P/Q > log2 3 for Lemma 7'")
    args = ap.parse_args(argv)
    set_precision(300)
    rho = Fraction(args.rho)
    assert 3 ** rho.denominator < 2 ** rho.numerator, "rho must exceed log2 3"
    print(f"X0 = 2^71 - 1, rho = {rho}")
    print(f"{'m':>3} {'D_prime':>10} {'K1_prime':>10} {'n':>3} {'A':>3} {'cands':>5} {'surv':>4}  smallest slack (bits)")
    total_c = total_a = 0
    first_bad = None
    for m in range(1, args.mmax + 1):
        D = float(d_prime(m, rho))
        k1 = k1_prime(m, rho)
        eta = I(Fraction(m, X0)) / LN2()
        n, A = basis_and_range(k1, Fraction(eta.hi))
        cands = list(strip_points(k1 - 1, eta))
        surv, slack = 0, None
        for K, N in cands:
            lam = float(lambda_of(K, N).lo)
            s = math.ceil(math.log2(m / lam + 1))  # x0 + 1 <= 2^s
            bits = K / D - s  # Lemma 7' needs K <= s D'
            if bits <= 0:
                surv += 1
            slack = bits if slack is None else min(slack, bits)
        total_c += len(cands)
        total_a += 2 * A + 1
        if surv and first_bad is None:
            first_bad = m
        sl = "" if slack is None else f"{slack:.1f}"
        print(f"{m:>3} {D:>10.3e} {k1:>10.3e} {n:>3} {A:>3} {len(cands):>5} {surv:>4}  {sl}", flush=True)
    print(f"total candidates: {total_c}; coefficient values a to check: {total_a}")
    print(f"first m with survivors: {first_bad}")


if __name__ == "__main__":
    main()
