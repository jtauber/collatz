"""Continued fractions of delta = log2(3) and Diophantine search tools.

Everything here is exact integer / Fraction arithmetic on top of the rigorous
interval enclosure of delta from ``numbers.delta()``.

Main tools
----------
* ``delta_cf()`` - partial quotients of delta that are *certain* at the current
  precision (both endpoints of the enclosure agree on them).
* ``convergents()`` - the convergents p_n/q_n.
* ``simplest_between(lo, hi)`` - the fraction with the smallest denominator in
  an open interval (Hercher's Lemma 22 / Stern-Brocot).
* ``min_denominator_above_delta(eps)`` - smallest K such that some fraction
  (K+L)/K lies in (delta, delta + eps): Eliahou's method.
* ``strip_points(Q, eta)`` - every lattice point (q, p) with 1 <= q <= Q and
  0 < p - q*delta < eta: the Simons-de Weger "approximation lattice" search.
"""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from math import floor

from .numbers import I, delta, precision


# ---------------------------------------------------------------------------
# continued fractions
# ---------------------------------------------------------------------------
def cf_of_interval(lo: Fraction, hi: Fraction, max_terms: int | None = None) -> list[int]:
    """Partial quotients shared by every real number in [lo, hi].

    For an irrational x in [lo, hi] these are exactly the leading partial
    quotients of x (as long as both endpoints agree on them)."""
    terms: list[int] = []
    while max_terms is None or len(terms) < max_terms:
        a = floor(lo)
        if floor(hi) != a:
            break
        terms.append(a)
        lo, hi = lo - a, hi - a
        if lo <= 0:  # interval touches an integer: no further certain terms
            break
        lo, hi = 1 / hi, 1 / lo
    return terms


@lru_cache(maxsize=None)
def _delta_cf(prec: int) -> tuple[int, ...]:
    lo, hi = delta().fractions()
    terms = cf_of_interval(lo, hi)
    # drop the last term: it is certain, but keep a safety margin of one term
    return tuple(terms[:-1])


def delta_cf() -> list[int]:
    """Certain partial quotients [a0; a1, a2, ...] of delta at current precision."""
    return list(_delta_cf(precision()))


@lru_cache(maxsize=None)
def _convergents(prec: int) -> tuple[tuple[int, int], ...]:
    out = []
    p0, q0, p1, q1 = 0, 1, 1, 0  # p_{-2}, q_{-2}, p_{-1}, q_{-1}
    for a in _delta_cf(prec):
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        out.append((p1, q1))
    return tuple(out)


def convergents() -> list[tuple[int, int]]:
    """Convergents (p_n, q_n) of delta, n = 0, 1, 2, ...  (p_n/q_n -> delta)."""
    return list(_convergents(precision()))


def delta_fixed_point(bits: int) -> tuple[int, int, int]:
    """(S, Dlo, Dhi) with S = 2**bits and Dlo <= delta*S <= Dhi (integers)."""
    S = 1 << bits
    lo, hi = delta().fractions()
    Dlo = floor(lo * S)
    Dhi = -floor(-hi * S)
    return S, Dlo, Dhi


# ---------------------------------------------------------------------------
# smallest denominators (Eliahou / Hercher Lemma 22)
# ---------------------------------------------------------------------------
def simplest_between(lo: Fraction, hi: Fraction) -> Fraction:
    """The fraction with smallest denominator in the open interval (lo, hi).

    (It simultaneously has the smallest numerator, for 0 <= lo.)  This is the
    Stern-Brocot / continued-fraction algorithm of Hercher's Lemma 22."""
    if not lo < hi:
        raise ValueError("empty interval")
    # iterative version of: a = floor(lo); if a+1 < hi: return a+1
    #                       else return a + 1/simplest_between(1/(hi-a), 1/(lo-a))
    stack: list[int] = []
    while True:
        a = floor(lo)
        if a + 1 < hi:
            result = Fraction(a + 1)
            break
        stack.append(a)
        if lo == a:  # interval (a, hi) with hi <= a+1: reciprocal upper end = inf
            new_lo = 1 / (hi - a)
            result = Fraction(floor(new_lo) + 1)
            break
        lo, hi = 1 / (hi - a), 1 / (lo - a)
    for a in reversed(stack):
        result = a + 1 / result
    return result


def min_denominator_above_delta(eps: I) -> tuple[Fraction, bool]:
    """Smallest-denominator fraction p/q with delta < p/q < delta + eps.

    Returns (fraction, exact).  The fraction is computed for the *enlarged*
    interval (delta_lo, delta_hi + eps_hi), so its denominator is a rigorous
    lower bound for the true answer.  ``exact`` is True if the shrunken interval
    (delta_hi, delta_lo + eps_lo) gives the same fraction, i.e. the answer is
    exactly the smallest denominator for the true interval."""
    dlo, dhi = delta().fractions()
    elo, ehi = eps.fractions()
    outer = simplest_between(dlo, dhi + ehi)
    exact = False
    if dhi < dlo + elo:
        inner = simplest_between(dhi, dlo + elo)
        exact = inner == outer
    return outer, exact


def fractions_between(lo: Fraction, hi: Fraction, qmax: int):
    """All reduced fractions p/q in the open interval (lo, hi) with q <= qmax,
    in increasing order (Stern-Brocot tree walk, iterative)."""
    ln_, ld = lo.numerator, lo.denominator
    hn, hd = hi.numerator, hi.denominator
    # stack of (left, right) Stern-Brocot bounds; in-order traversal
    out_stack = [((0, 1), (1, 0), False)]
    while out_stack:
        left, right, emitted = out_stack.pop()
        p, q = left[0] + right[0], left[1] + right[1]
        if q > qmax:
            continue
        above_lo = p * ld > ln_ * q  # p/q > lo
        below_hi = p * hd < hn * q  # p/q < hi
        if not emitted:
            # push right subtree, then this node (marked), then left subtree
            if below_hi:
                out_stack.append(((p, q), right, False))
            out_stack.append((left, right, True))
            if above_lo:
                out_stack.append((left, (p, q), False))
        else:
            if above_lo and below_hi:
                yield p, q


# ---------------------------------------------------------------------------
# lattice points in a strip (Simons-de Weger Section 7)
# ---------------------------------------------------------------------------
def strip_points(Q: int, eta: I, bits: int | None = None):
    """Yield every (q, p) with 1 <= q <= Q and 0 < p - q*delta < eta.

    The set returned is a *superset* of the true solution set (points whose
    membership cannot be decided at the working precision are included), so it
    is safe to use for exclusion proofs; callers re-test each point with
    interval arithmetic.

    Method: write (q, p) = a*(q_n, p_n) + b*(q_{n+1}, p_{n+1}) in the basis of
    two consecutive convergents (a unimodular basis).  Then
        a = +-(q*theta_{n+1} - f*q_{n+1}),  f = p - q*delta,
    so |a| <= Q*|theta_{n+1}| + eta*q_{n+1}; for each a the constraints on b are
    two intervals.  n is chosen to minimise the range of a."""
    if Q < 1:
        return
    conv = convergents()
    eta_hi = Fraction(eta.hi)
    if bits is None:
        bits = 4 * Q.bit_length() + 4 * max(1, (1 / eta_hi).__ceil__().bit_length()) + 128
    S, Dlo, Dhi = delta_fixed_point(bits)
    dD = Dhi - Dlo
    # need convergent precision far beyond Q
    best = None
    for n in range(len(conv) - 2):
        qn1 = conv[n + 1][1]
        qn2 = conv[n + 2][1]
        cost = Fraction(Q, qn2) + eta_hi * qn1
        if best is None or cost < best[0]:
            best = (cost, n)
        if qn1 > 10 * Q and Fraction(1, 1) * eta_hi * qn1 > 10:
            break
    if best is None or conv[-1][1] < Q * 4:
        raise RuntimeError("not enough convergents: raise the precision")
    _, n = best
    pn, qn = conv[n]
    pn1, qn1 = conv[n + 1]
    Tn = pn * S - qn * Dlo  # ~ theta_n * S
    Tn1 = pn1 * S - qn1 * Dlo  # ~ theta_{n+1} * S
    E = -((-eta_hi * S).__floor__())  # ceil(eta*S)
    A = (Q * abs(Tn1) + E * qn1) // S + 3
    err = (2 * A * qn + Q) * (dD + 1) + 2 * (A * qn + Q) * 1  # generous error bound
    for a in range(-A, A + 1):
        # q constraint: 1 <= a*qn + b*qn1 <= Q
        b_lo = -((a * qn - 1) // qn1)  # ceil((1 - a qn)/qn1)
        b_hi = (Q - a * qn) // qn1
        # f constraint (superset): -err < a*Tn + b*Tn1 < E + err
        lo_v = -err - a * Tn
        hi_v = E + err - a * Tn
        if Tn1 > 0:
            fb_lo = -((-lo_v) // Tn1)  # ceil(lo_v / Tn1)
            fb_hi = hi_v // Tn1
        else:
            fb_lo = -((-hi_v) // Tn1)  # ceil(hi_v / Tn1) (Tn1 < 0 flips)
            fb_hi = lo_v // Tn1
        lo_b = max(b_lo, fb_lo - 1)
        hi_b = min(b_hi, fb_hi + 1)
        for b in range(lo_b, hi_b + 1):
            q = a * qn + b * qn1
            if q < 1 or q > Q:
                continue
            p = a * pn + b * pn1
            # rigorous superset test with Dlo <= delta*S <= Dhi
            if p * S - q * Dlo > 0 and p * S - q * Dhi < E:
                yield q, p
