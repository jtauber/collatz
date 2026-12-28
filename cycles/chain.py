"""Exact cycle equations (no approximation at all).

An m-cycle of T(n) = n/2, (3n+1)/2 is described by its m runs: from local
minimum x_i there are k_i odd ("up") steps to the local maximum y_i, then l_i
even ("down") steps to the next local minimum x_{i+1}.  With x_i = a_i 2^{k_i} - 1
(Lemma 8 of Hercher), y_i = a_i 3^{k_i} - 1 and the chain equation is

    3^{k_i} a_i - 1 = 2^{k_{i+1} + l_i} a_{i+1} - 2^{l_i}       (Simons-de Weger 2.1)

Going once around the cycle gives a_0 = N / (2^{K+L} - 3^K) for an explicit
integer N, so a given shape (k_i, l_i) has at most one candidate cycle and it is
a genuine cycle iff all a_i are positive odd integers.
"""

from __future__ import annotations

from fractions import Fraction
from math import ceil


def solve_chain(ks: list[int], ls: list[int]) -> list[int] | None:
    """Return [a_0, ..., a_{m-1}] if the run shape (ks, ls) is realised by an
    integer cycle, else None.  Exact integer arithmetic."""
    m = len(ks)
    if len(ls) != m or m == 0 or min(ks) < 1 or min(ls) < 1:
        raise ValueError("need m >= 1 runs with k_i, l_i >= 1")
    # compose the affine maps a -> (3^{k_i} a + 2^{l_i} - 1) / 2^{k_{i+1} + l_i}
    num_a, num_c, den = 1, 0, 1  # current value = (num_a * a0 + num_c) / den
    for i in range(m):
        k, l, k_next = ks[i], ls[i], ks[(i + 1) % m]
        num_a, num_c = num_a * 3**k, num_c * 3**k + den * (2**l - 1)
        den *= 2 ** (k_next + l)
    # fixed point: a0 = (num_a a0 + num_c)/den  =>  a0 (den - num_a) = num_c
    D = den - num_a  # = 2^{K+L} - 3^K
    if D <= 0 or num_c % D:
        return None
    a = [num_c // D]
    for i in range(m - 1):
        k, l, k_next = ks[i], ls[i], ks[i + 1]
        t = 3**k * a[-1] + 2**l - 1
        if t % 2 ** (k_next + l):
            return None
        a.append(t // 2 ** (k_next + l))
    if any(x < 1 or x % 2 == 0 for x in a):
        return None
    return a


def cycle_from_chain(ks: list[int], ls: list[int], a: list[int]) -> list[int]:
    """Expand a solved chain into the actual cycle members (T-map)."""
    out = []
    for k, l, ai in zip(ks, ls, a):
        x = ai * 2**k - 1
        for _ in range(k + l):
            out.append(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
    return out


def one_cycles_up_to(K_max: int) -> list[tuple[int, int, int]]:
    """All 1-cycles (single run: K up-steps then L down-steps) with K <= K_max.

    For a 1-cycle the chain equation is a (2^{K+L} - 3^K) = 2^L - 1, so we need
    2^{K+L} > 3^K and 2^{K+L} - 3^K <= 2^L - 1; for each K only one or two L
    qualify.  Returns (K, L, x_min) for every integer solution."""
    out = []
    for K in range(1, K_max + 1):
        threeK = 3**K
        L = max(1, (threeK.bit_length()) - K)  # 2^{K+L} >= 2^{bitlen(3^K)} > 3^K
        while L > 1 and 2 ** (K + L - 1) > threeK:
            L -= 1
        while True:
            D = 2 ** (K + L) - threeK
            if D <= 0:
                L += 1
                continue
            if D > 2**L - 1:
                break
            if (2**L - 1) % D == 0:
                a = (2**L - 1) // D
                if a % 2 == 1:
                    out.append((K, L, a * 2**K - 1))
            L += 1
    return out
