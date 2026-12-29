"""Exclusion of m-cycles: Simons-de Weger lattice search + Hercher's bounds.

For a fixed m and verification bound X0 (every cycle member > X0):

1. Upper bound.  K < K2(m)                               (Simons-de Weger Lemma 16)
2. Candidates.   Every m-cycle gives a lattice point (K, K+L) with
                 0 < (K+L) - K delta < eta, K < K2(m)      (eta from Corollary 5 / 17)
   and all such points are enumerated exactly (cf.strip_points).
3. Tests.        Each candidate is checked against the upper bounds on
                 Lambda = (K+L) log 2 - K log 3:
     sdw5     Lambda < m / X0                                   SdW Corollary 5
     sdw7     Lambda < m c_m 2^{-(delta-1)K/(delta^m-1)}         SdW Lemma 7
     h17      3 Lambda < (97/54) m / X0                          Hercher Corollary 17
     h21      3 Lambda < B21(m, m2, K, X0) for a valid m2        Hercher Theorem 21 (+ corrigendum)
     h27      3 Lambda < (3/4) K / X0                            Hercher Theorem 27
   (Hercher's results are stated as  (K+L)/K < delta + S/(3 K log 2)  with S
   an upper bound for sum_i T(n_i); multiplying by K log 2 gives 3 Lambda < S.)
4. A candidate that *certainly* violates any selected test cannot be a cycle.
   If no candidate survives, there is no m-cycle.

All comparisons are certified with interval arithmetic.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from fractions import Fraction

from .cf import strip_points
from .numbers import LN2, LN3, I, delta, log2, pow2
from . import sdw


# ---------------------------------------------------------------------------
# Hercher's Theorem 21
# ---------------------------------------------------------------------------
def _thm21_float(m: int, m2: int, K: int, X0: int) -> float | None:
    """Float estimate of B21 (for choosing m2); None if m2 is not admissible."""
    d = math.log2(3)
    lhs = (d**m2 - 1) / (d - 1) * math.log2(162 / 97 * X0)
    if lhs > m2 / m * K:
        return None
    v = m2 / m * K * (d - 1) / (d**m2 - 1)
    if m2 == m:
        first = 0.0
    elif m2 == m - 1:
        first = 3 / X0
    else:
        first = (97 * (m - m2) + 73) / (54 * X0)
    if v > 600:  # remaining terms < 2^-600: negligible for choosing m2
        return first
    t = 2.0**v - 1
    return first + 3 / t + 3 * (m2 - 1) / t**d


def thm21_bound(m: int, m2: int, K: int, X0: int) -> I | None:
    """Certified upper bound for sum_i T(n_i) from Hercher's Theorem 21 with the
    given m2, or None if m2 is not (certifiably) admissible:

        m2 <= m  and  (delta^m2 - 1)/(delta - 1) * log2(162 X0 / 97) <= (m2/m) K

    v = (m2/m) K (delta-1)/(delta^m2 - 1),
    B21 = (97(m-m2)+73)/(54 X0) + 3/(2^v-1) + 3(m2-1)/(2^v-1)^delta     (m2 <= m-2)
          3/X0                  + 3/(2^v-1) + 3(m-2)/(2^v-1)^delta      (m2 = m-1)
                                  3/(2^v-1) + 3(m-1)/(2^v-1)^delta      (m2 = m)
    The bound decreases as v grows, so v may be capped (to avoid overflow)."""
    if not 1 <= m2 <= m:
        return None
    d = delta()
    geo = (d**m2 - 1) / (d - 1)
    lhs = geo * log2(I(Fraction(162 * X0, 97)))
    rhs = I(Fraction(m2 * K, m))
    if not lhs.certainly_le(rhs):
        return None
    v = rhs / geo
    cap = I(100000)
    if v.certainly_gt(cap):
        v = cap
    t = pow2(v) - 1
    if m2 == m:
        first = I(0)
    elif m2 == m - 1:
        first = I(Fraction(3, X0))
    else:
        first = I(Fraction(97 * (m - m2) + 73, 54 * X0))
    return first + I(3) / t + I(3 * (m2 - 1)) / t.powr(d)


def best_thm21(m: int, K: int, X0: int) -> tuple[I | None, int | None]:
    """The smallest certified Theorem 21 bound over admissible m2."""
    scores = []
    for m2 in range(1, m + 1):
        f = _thm21_float(m, m2, K, X0)
        if f is not None:
            scores.append((f, m2))
    scores.sort()
    for _, m2 in scores[:3]:
        b = thm21_bound(m, m2, K, X0)
        if b is not None:
            return b, m2
    return None, None


# ---------------------------------------------------------------------------
# candidate search
# ---------------------------------------------------------------------------
TESTS_SDW = ("sdw5", "sdw7")
TESTS_ALL = ("sdw5", "sdw7", "h17", "h21", "h27")


@dataclass
class Candidate:
    K: int
    L: int
    Lam: I
    killed_by: list[str] = field(default_factory=list)
    m2: int | None = None

    @property
    def alive(self) -> bool:
        return not self.killed_by

    def X0_to_kill_sdw5(self, m: int) -> I:
        """Corollary 5 kills this candidate once X0 >= m / Lambda."""
        return I(m) / self.Lam


def lambda_of(K: int, KL: int) -> I:
    return I(KL) * LN2() - I(K) * LN3()


def test_candidate(m: int, K: int, KL: int, X0: int, tests=TESTS_ALL) -> Candidate:
    Lam = lambda_of(K, KL)
    c = Candidate(K, KL - K, Lam)
    if "sdw5" in tests and Lam.certainly_ge(I(Fraction(m, X0))):
        c.killed_by.append("sdw5")
    if "sdw7" in tests and Lam.ln().certainly_ge(sdw.lemma7_log_upper(m, K, X0)):
        c.killed_by.append("sdw7")
    three = 3 * Lam
    if "h17" in tests and three.certainly_ge(I(Fraction(97 * m, 54 * X0))):
        c.killed_by.append("h17")
    if "h27" in tests and three.certainly_ge(I(Fraction(3 * K, 4 * X0))):
        c.killed_by.append("h27")
    if "h21" in tests:
        b, m2 = best_thm21(m, K, X0)
        c.m2 = m2
        if b is not None and three.certainly_ge(b):
            c.killed_by.append("h21")
    return c


@dataclass
class MResult:
    m: int
    X0: int
    Kmax: int
    eta: I
    candidates: list[Candidate]

    @property
    def survivors(self) -> list[Candidate]:
        return [c for c in self.candidates if c.alive]

    @property
    def excluded(self) -> bool:
        return not self.survivors


def search(m: int, X0: int, tests=TESTS_ALL, Kmax: int | None = None, measure: str = "rhin") -> MResult:
    """Enumerate and test every lattice candidate for an m-cycle.  ``measure``
    is the lower bound for Lambda behind K2 (see sdw.MEASURES)."""
    if Kmax is None:
        Kmax = sdw.K2(m, X0, measure)
    # strip width: the weakest X0-only bound among the selected tests, in units
    # of (K+L) - K delta = Lambda / log 2.
    if "h17" in tests:
        eta = I(Fraction(97 * m, 54 * 3 * X0)) / LN2()
    else:
        eta = I(Fraction(m, X0)) / LN2()
    cands = []
    for K, KL in strip_points(Kmax - 1, eta):
        cands.append(test_candidate(m, K, KL, X0, tests))
    cands.sort(key=lambda c: c.K)
    return MResult(m, X0, Kmax, eta, cands)


# ---------------------------------------------------------------------------
# how much verification would be needed?
# ---------------------------------------------------------------------------
def kill_threshold_log2(m: int, K: int, three_lam: float) -> float:
    """log2 of the smallest X0 at which one of the X0-dependent tests
    (sdw5, h17, h27, h21 with some admissible m2) kills the candidate.

    A verification bound X0 can always be used as any smaller X0' <= X0, so a
    candidate is dead for every X0 >= this threshold.  Floats (estimation only;
    the result is re-checked rigorously by ``search``)."""
    d = math.log2(3)
    lam = three_lam / 3
    best = min(
        math.log2(m / lam),  # sdw5
        math.log2(97 * m / (54 * three_lam)),  # h17
        math.log2(K / (4 * lam)),  # h27  (3 Lam < (3/4) K / X0)
    )
    for m2 in range(1, m + 1):
        v = m2 / m * K * (d - 1) / (d**m2 - 1)
        log2_hi = v + math.log2(97 / 162)  # admissible iff log2(162 X0/97) <= v
        if v > 600:
            rest = 0.0
        else:
            t = 2.0**v - 1
            rest = 3 / t + 3 * (m2 - 1) / t**d
        if three_lam <= rest:
            continue
        c1 = 0.0 if m2 == m else 3.0 if m2 == m - 1 else (97 * (m - m2) + 73) / 54
        log2_lo = math.log2(max(c1 / (three_lam - rest), 766.0))
        if log2_lo <= log2_hi:
            best = min(best, log2_lo)
    return best


def threshold_for_m(m: int, X0_base: int, measure: str = "rhin") -> tuple[float, Candidate | None]:
    """log2 of the smallest X0 (>= X0_base) for which our tests exclude all
    m-cycles, and the hardest candidate.  Candidates are enumerated at X0_base
    (a superset of those at any larger X0)."""
    from .cf import delta_fixed_point

    Kmax = sdw.K2(m, X0_base, measure)
    eta = I(Fraction(97 * m, 54 * 3 * X0_base)) / LN2()
    ln2 = math.log(2)
    worst, worst_c = math.log2(X0_base), None
    for K, KL in strip_points(Kmax - 1, eta):
        Lam = lambda_of(K, KL)
        if Lam.ln().certainly_ge(sdw.lemma7_log_upper(m, K, X0_base)):
            continue  # killed by Lemma 7 independently of X0
        t = kill_threshold_log2(m, K, 3 * float(Lam))
        if t > worst:
            worst, worst_c = t, Candidate(K, KL - K, Lam)
    return worst, worst_c


# ---------------------------------------------------------------------------
# Hercher's bootstrap (proof of Theorem 23), reproduced step by step
# ---------------------------------------------------------------------------
@dataclass
class BootStep:
    K_in: int
    m2: int
    eps: I
    K_out: int


def hercher_bootstrap(m: int, X0: int, K0: int, max_steps: int = 30) -> list[BootStep]:
    """Iterate:  m2 = largest admissible value for the current lower bound K,
    eps = B21 / (3 K log 2),  K <- smallest denominator in (delta, delta+eps).

    (Hercher takes the *largest* admissible m2 at each step.)"""
    from .cf import min_denominator_above_delta

    steps = []
    K = K0
    for _ in range(max_steps):
        m2 = max((j for j in range(1, m + 1) if thm21_bound(m, j, K, X0) is not None), default=None)
        if m2 is None:
            break
        B = thm21_bound(m, m2, K, X0)
        eps = B / (3 * LN2() * I(K))
        frac, _ = min_denominator_above_delta(eps)
        steps.append(BootStep(K, m2, eps, frac.denominator))
        if frac.denominator <= K:
            break
        K = frac.denominator
    return steps
