"""Steiner's theorem (1977): the only 1-cycle is the trivial cycle {1, 2}.

A 1-cycle is a single run: from x_0 = a 2^K - 1 there are K odd steps up to
y_0 = a 3^K - 1 and then L even steps back down to x_0.  The chain equation is

    a (2^{K+L} - 3^K) = 2^L - 1.                                   (*)

Proof structure (fully explicit):

1. Elementary bound (Simons-de Weger, Lemma 4).  Lambda = (K+L) log 2 - K log 3
   > 0, and since log(1+t) < t, (*) gives
   Lambda < 2^{K+L}/3^K - 1 = (2^L - 1)/(a 3^K) < 2^L/(a 3^K) = 2^L/(y_0 + 1).
   The descent gives y_0 = 2^L x_0, so Lambda < 2^L/(2^L x_0 + 1) < 1/x_0
   <= 1/(2^K - 1).  Also K+L < K delta + 1.

2. Transcendence (Rhin 1987, as used by Simons-de Weger Lemma 12):
   Lambda >= H^{-13.3} with H = K + L.  Hence 2^K - 1 < (delta K + 1)^{13.3},
   which bounds K <= K_max (about a hundred).

3. Exhaustive search.  For every K <= K_max (we go much further) solve (*)
   exactly in integers.  Only K = L = 1, a = 1 (x_0 = 1) survives.

No verification bound X0 is used anywhere.
"""

from __future__ import annotations

from fractions import Fraction

from .chain import one_cycles_up_to
from .numbers import I, delta


def steiner_K_max() -> int:
    """Largest K with 2^K - 1 < (delta K + 1)^13.3 (certified)."""
    d = delta()
    e = I(Fraction(133, 10))
    K = 1
    last_ok = 0
    # the inequality holds for small K and fails for all K beyond a point
    # (2^K grows faster); scan until it has failed for a long stretch
    fails = 0
    while fails < 200:
        lhs = I(2**K - 1)
        rhs = (d * I(K) + 1).powr(e)
        if lhs.certainly_ge(rhs):
            fails += 1
        else:
            last_ok = K
            fails = 0
        K += 1
    return last_ok


def steiner(search_to: int | None = None) -> dict:
    K_max = steiner_K_max()
    search_to = max(search_to or 0, K_max)
    sols = one_cycles_up_to(search_to)
    return {"K_max_from_Rhin": K_max, "searched_K_up_to": search_to, "solutions": sols}
