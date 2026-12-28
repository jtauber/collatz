"""Simons & de Weger, "Theoretical and computational bounds for m-cycles of the
3n+1 problem" (Acta Arith. 117 (2005); revised preprint v1.44, 2010).

Notation follows the paper: an m-cycle has K odd and L even members,
Lambda = (K+L) log 2 - K log 3 > 0, x_min > X0, delta = log 3 / log 2.

Implemented results
-------------------
* Corollary 5      0 < Lambda < m / X0
* Lemma 7          0 < Lambda < m c_m 2^{-(delta-1) K / (delta^m - 1)}
* Lemma 10         if q_n + q_{n+1} <= log(2) X0 / m then K > q_n      (generalised Crandall)
* Lemma 12         Lambda > exp(-13.3 (0.46057 + log K))   [Rhin 1987; transcendence input]
* Lemma 14         K < K1(m)
* Lemma 16         K < K2(m)   (continued-fraction reduction)

Lemma 12 is the one ingredient we do not prove: it is G. Rhin's effective
irrationality measure for linear forms in log 2, log 3 (Progress in Math. 71
(1987) 155-164), used exactly as Simons and de Weger use it.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
from functools import lru_cache

from .cf import convergents, delta_cf
from .numbers import LN2, I, delta, ln, pow2

RHIN_EXPONENT = Fraction(133, 10)  # 13.3
RHIN_SHIFT = Fraction(46057, 100000)  # 0.46057 >= log(1.000001 * delta)


def b_const(X0: int) -> I:
    """b = (1 + 1/X0) / 2^(1/delta)."""
    d = delta()
    return (I(1) + I(Fraction(1, X0))) / pow2(I(1) / d)


def c_m(m: int, X0: int) -> I:
    """c_m = 2^{(m/delta)(delta-1)/(delta^m-1)} * b^{delta/(delta-1) - m/(delta^m-1)}."""
    d = delta()
    dm1 = d**m - 1
    e2 = (I(m) / d) * (d - 1) / dm1
    eb = d / (d - 1) - I(m) / dm1
    return pow2(e2) * b_const(X0).powr(eb)


def lemma7_log_upper(m: int, K, X0: int) -> I:
    """log of the Lemma 7 upper bound  m c_m 2^{-(delta-1)K/(delta^m-1)}."""
    d = delta()
    return ln(I(m) * c_m(m, X0)) - (d - 1) / (d**m - 1) * I.of(K) * LN2()


def lemma7_upper(m: int, K, X0: int) -> I:
    return lemma7_log_upper(m, K, X0).exp()


def rhin_log_lower(K) -> I:
    """log of the Lemma 12 lower bound  exp(-13.3 (0.46057 + log K))."""
    return -I(RHIN_EXPONENT) * (I(RHIN_SHIFT) + I.of(K).ln())


# ---------------------------------------------------------------------------
# largest roots of  log(m c_m) - c x + alpha log x + beta = 0
# ---------------------------------------------------------------------------
def _largest_root_bound(m: int, X0: int, alpha: I, beta: I) -> int:
    """Smallest integer X (approximately) such that for all x >= X

        h(x) = log(m c_m) - c x + alpha log x + beta < 0,   c = (delta-1) log2/(delta^m-1),

    certified with interval arithmetic.  h is concave, so once h'(X) < 0 and
    h(X) < 0, h stays negative beyond X."""
    d = delta()
    c = (d - 1) * LN2() / (d**m - 1)
    base = ln(I(m) * c_m(m, X0)) + beta

    def h(x: Decimal) -> I:
        X = I(x)
        return base - c * X + alpha * X.ln()

    # h is increasing up to x* = alpha/c and decreasing after
    xstar = (alpha / c).mid()
    lo = xstar
    if h(lo).hi < 0:
        x = I(xstar).hi.to_integral_value(rounding="ROUND_CEILING")
        return max(1, int(x))
    hi = lo * 2
    while not h(hi).hi < 0:
        hi *= 2
    # bisection on [lo, hi]: h(lo) >= 0 (maybe), h(hi) < 0 certified
    for _ in range(400):
        mid = (lo + hi) / 2
        if h(mid).hi < 0:
            hi = mid
        else:
            lo = mid
        if hi - lo <= max(Decimal(1), hi * Decimal("1e-12")):
            break
    X = int(hi.to_integral_value(rounding="ROUND_CEILING"))
    assert h(Decimal(X)).hi < 0 and (alpha / c).certainly_lt(I(X))
    return X


@lru_cache(maxsize=None)
def K1(m: int, X0: int) -> int:
    """Lemma 14: every m-cycle has K < K1(m) (Lemma 7 vs Rhin's bound)."""
    # log U7(x) - log R(x) = log(m c_m) - c x + 13.3 (0.46057 + log x)
    alpha = I(RHIN_EXPONENT)
    beta = I(RHIN_EXPONENT) * I(RHIN_SHIFT)
    return _largest_root_bound(m, X0, alpha, beta)


@lru_cache(maxsize=None)
def J2(m: int, X0: int) -> int:
    """For K > J2(m), Lambda < log2/(2K), so (K+L)/K is a convergent of delta."""
    # m c_m 2^{-c'x} = log2/(2x)  <=>  log(m c_m) - c x + log x + log(2/log2) = 0
    return _largest_root_bound(m, X0, I(1), ln(I(2) / LN2()))


def champions() -> list[int]:
    """Indices n (even) with a_n > a_k for all even k < n."""
    cf = delta_cf()
    out, best = [], -1
    for n in range(0, len(cf), 2):
        if cf[n] > best:
            out.append(n)
            best = cf[n]
    return out


@lru_cache(maxsize=None)
def n_and_A(m: int, X0: int) -> tuple[int, int]:
    """(n(m), A(m)) of Section 6.2: n(m) is the smallest champion index n with
    K1(m) < q_{n-1}; A(m) = max(a_0, a_2, ..., a_{n(m)-2})."""
    conv = convergents()
    cf = delta_cf()
    k1 = K1(m, X0)
    for n in champions():
        if n >= 1 and n - 1 < len(conv) and conv[n - 1][1] > k1:
            A = max(cf[k] for k in range(0, n - 1, 2))
            return n, A
    raise RuntimeError("not enough partial quotients: raise precision")


@lru_cache(maxsize=None)
def K2(m: int, X0: int) -> int:
    """Lemma 16: every m-cycle has K < K2(m)."""
    _, A = n_and_A(m, X0)
    # m c_m 2^{-c'x} = log2 / ((A+2) x)
    return _largest_root_bound(m, X0, I(1), ln(I(A + 2) / LN2()))


def lemma10_lower(m: int, X0: int) -> int:
    """Lemma 10 (generalised Crandall): K > q_n for the largest n with
    q_n + q_{n+1} <= log(2) X0 / m.  Returns that q_n."""
    conv = convergents()
    bound = LN2() * I(X0) / I(m)
    best = 0
    for n in range(len(conv) - 1):
        if I(conv[n][1] + conv[n + 1][1]).certainly_le(bound):
            best = conv[n][1]
        else:
            break
    return best


@dataclass
class SdWUpper:
    m: int
    K1: int
    J2: int
    n: int
    A: int
    K2: int


def upper_bounds(m: int, X0: int) -> SdWUpper:
    n, A = n_and_A(m, X0)
    return SdWUpper(m, K1(m, X0), J2(m, X0), n, A, K2(m, X0))
