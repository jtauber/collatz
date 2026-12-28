"""Lower bounds on the length of ANY nontrivial cycle (Eliahou's method).

Setup (shortcut map T(n) = n/2 or (3n+1)/2).  A cycle with K odd and L even
members satisfies (Eliahou 1993; Hercher 2023, Theorem 16)

    2^(K+L) = prod_{n odd in cycle} (3 + 1/n),

hence, if every member exceeds X0,

    delta < (K+L)/K <= log2(3 + mu) < delta + mu/(3 log 2),
    mu = (1/K) * sum_{n odd} 1/n  < 1/X0.

So (K+L)/K is a rational number in a tiny interval just above delta = log2 3,
and K is at least the smallest denominator of a fraction in that interval.
Better bounds on mu shrink the interval (Hercher, Theorem 27: mu <= (3/4)/X0).

The cycle length K+L is the numerator, and the smallest-denominator fraction in
an interval also has the smallest numerator, so we get both at once.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from .cf import fractions_between, min_denominator_above_delta
from .numbers import LN2, I, delta, log2


@dataclass
class CycleBound:
    X0: int
    method: str
    eps: I  # width of the interval (delta, delta + eps) containing (K+L)/K
    K: int  # every nontrivial cycle has at least K odd members
    length: int  # ... and at least K+L = length members in total (T-map)
    exact: bool  # True if K is exactly the smallest denominator (not just a bound)

    @property
    def L(self) -> int:
        return self.length - self.K


def eps_eliahou(X0: int) -> I:
    """log2(3 + 1/X0) - delta  (Eliahou's exact form, members > X0)."""
    return log2(I(3) + I(Fraction(1, X0))) - delta()


def eps_linear(X0: int, c: Fraction = Fraction(1)) -> I:
    """c / (3 log 2 X0): the linearised form, with mu <= c/X0.

    c = 1   : trivial bound (every odd member > X0)       [Eliahou, Hercher Cor. 17-type]
    c = 3/4 : Hercher 2023, Theorem 27 (needs only X0 > 765)
    """
    return I(c) / (3 * LN2() * I(X0))


def cycle_bound(X0: int, method: str = "eliahou") -> CycleBound:
    """Lower bound on K and K+L for every nontrivial cycle with all members > X0."""
    if method == "eliahou":
        eps = eps_eliahou(X0)
    elif method == "linear":
        eps = eps_linear(X0)
    elif method == "hercher27":
        eps = eps_linear(X0, Fraction(3, 4))
    else:
        raise ValueError(method)
    frac, exact = min_denominator_above_delta(eps)
    return CycleBound(X0, method, eps, frac.denominator, frac.numerator, exact)


def eliahou_lengths(X0: int, max_length: int):
    """All possible cycle lengths K+L <= max_length permitted by Eliahou's
    inequality (members > X0), as (length, K) pairs sorted by length.

    Non-reduced fractions count: a cycle with (K+L)/K = p/q can have
    K = d*q, K+L = d*p for any d >= 1."""
    eps = eps_eliahou(X0)
    dlo, dhi = delta().fractions()
    lo = dlo
    hi = dhi + Fraction(eps.hi)
    out = set()
    # p/q in (lo, hi) with p <= max_length  =>  q < max_length / delta
    qmax = int(max_length / dlo) + 1
    for p, q in fractions_between(lo, hi, qmax):
        d = 1
        while d * p <= max_length:
            out.add((d * p, d * q))
            d += 1
    return sorted(out)


def threshold_eps(K_target: int) -> I:
    """The largest eps such that every fraction in (delta, delta+eps) has
    denominator >= K_target, i.e. (nearest fraction above delta with
    denominator < K_target) - delta.

    If the interval for (K+L)/K is narrower than this, then K >= K_target."""
    # the best approximation from above with q < K_target is a convergent or a
    # semiconvergent with odd index; scan them.
    from .cf import convergents

    conv = convergents()
    d = delta()
    best = None
    for n in range(1, len(conv) - 1, 2):  # odd n: p_n/q_n > delta
        p_prev, q_prev = conv[n - 1] if n >= 1 else (1, 0)
        p_n, q_n = conv[n]
        if q_n >= K_target:
            # semiconvergents (p_{n-2} + j p_{n-1}) / (q_{n-2} + j q_{n-1}) lie
            # above delta between p_{n-2}/q_{n-2} and p_n/q_n
            p2, q2 = conv[n - 2] if n >= 2 else (1, 0)
            j_max = (K_target - 1 - q2) // q_prev if q_prev else 0
            if j_max >= 1:
                cand = (p2 + j_max * p_prev, q2 + j_max * q_prev)
                if best is None or Fraction(*cand) < Fraction(*best):
                    best = cand
            break
        best = (p_n, q_n)
    p, q = best
    return I(Fraction(p, q)) - d


def X0_needed(K_target: int, c: Fraction = Fraction(1)) -> I:
    """Smallest X0 for which the linearised bound c/(3 log2 X0) proves K >= K_target."""
    return I(c) / (3 * LN2() * threshold_eps(K_target))


def staircase(start: Fraction, steps: int):
    """The successive best upper approximations of delta below ``start``.

    Yields (p, q, eps_q) where p/q is the smallest-denominator fraction in
    (delta, previous) and eps_q = p/q - delta: an interval (delta, delta+eps)
    gives K >= q exactly when eps > eps_q is false for all earlier steps, i.e.
    K >= q_{i+1} as soon as eps <= eps_i."""
    from .cf import simplest_between

    dlo, dhi = delta().fractions()
    f = start
    for _ in range(steps):
        g = simplest_between(dlo, f)
        if simplest_between(dhi, f) != g:
            raise RuntimeError("precision too low for staircase")
        f = g
        yield f.numerator, f.denominator, I(f) - delta()
