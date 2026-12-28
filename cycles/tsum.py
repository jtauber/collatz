"""Automated proof of  sum_i T(n_i) <= c * K / X0  for every nontrivial cycle.

This is the computer-assisted method of Hercher (2023), Lemma 26 / Theorem 27 /
Corollary 29, implemented independently.  This module is the reference
implementation; ``tsum-rs/`` is a line-by-line Rust port of it (same floating
point operations in the same order) used for the large runs.  The two must
agree exactly on node count, evaluation count and leaf hash.

Notation (Hercher, Definition 6).  The cycle's local minima are n_1, n_2, ...;
after n_i come exactly k_i odd steps and then exactly l_i even steps of
C(n) = n/2, (3n+1)/2, reaching n_{i+1}.  T(n_i) = sum_{t<k_i} 1/C^t(n_i) and
K = sum k_i.  By Lemma 8, C^t(n_i) = (3/2)^t (n_i + 1) - 1 for t <= k_i, so

    n_{i+1} = (3^k (n_i + 1) - 2^k) / 2^{k + l}.

Facts used about a nontrivial cycle (all minima n_i):
  (F1) n_i > X0                                   (verification bound)
  (F2) if l_i >= 2 then n_i >= 2 X0 + 3           (Hercher Lemma 9: (n_i - 1)/2 merges)
  (F3) the parity pattern 1^{k_0} 0^{l_0} 1^{k_1} ... of consecutive runs
       fixes n_0 modulo 2^N (N = pattern length).

Scale-free bounds.  Write n_r = alpha_r n_0 + gamma_r for the minima of a block
(alpha_r = prod (3/2)^k / 2^l over the earlier runs; gamma_r >= 0 by induction).
Since C^t(n) >= (3/2)^t n and n_r >= alpha_r n_0,

    T(n_r) <= A(k_r) / (alpha_r n_0),      A(k) = sum_{t<k} (2/3)^t.

So a block n_0..n_j is *good*, i.e. sum T(n_r) <= c (sum k_r) / X0, as soon as

    S_j / K_j  <=  c n_0 / X0,     S_j = sum_{r<=j} A(k_r)/alpha_r,  K_j = sum k_r,

for the smallest n_0 allowed by (F1)-(F3) (the left side of the original
inequality is decreasing in n_0).

The case tree.  ``cover(prefix)`` proves: for every next run (k, l) after an
exactly specified prefix, some initial segment of the runs is a good block.
Cases: k = 1, 2, ... until "k >= k" is good at once; for each exact k first
"any l", then l = 1, 2, ... until "l >= l" is good; an exact (k, l) that is not
good is extended by recursion.  Every test uses the newest information - the
residue of n_0 and the lower bounds from every minimum, including the one
after the newest run - for *all* initial segments.  Once the residue class of
n_0 has no small member, a short initial segment closes (Hercher's pruning in
Cor. 29).  A lumped "k_R >= k" is accepted only if in addition the next term
(2/3)^k / alpha_R * X0/n_0 is <= c, so more odd steps cannot hurt.

Then the cycle, traversed t times, splits greedily into good blocks plus a
bounded remainder; t -> infinity gives sum_i T(n_i) <= c K / X0 (Hercher,
proofs of Corollary 17 and Theorem 27), and with Theorem 16,
(K+L)/K < delta + c / (3 log 2 X0).

Rigor of the floating point: every quantity that enters an acceptance is an
upper bound computed in IEEE double with < 1e-13 relative error, and every
acceptance requires a relative margin of 1e-9 (MARGIN).  Lower bounds on n_0
are shrunk by a factor (1 - 1e-12) before rounding down, so they stay valid.
The residue of n_0 is exact integer arithmetic, refined while N < 112 and
fewer than 78 odd bits (this keeps the Rust port inside u128).  Past that cap
n_0 is either the residue r itself or >= r + 2^N, so the search follows the
actual trajectory of the integer r (v = C^steps(r)): a parity bit that differs
from r's forces n_0 >= r + 2^N ("dev").  If that trajectory value would leave
u128 it is no longer followed ("lost"; sound, only weaker).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction

MARGIN = 1e-9
SHRINK = 1.0 - 1e-12
NCAP = 112  # residue of n_0 kept modulo at most 2^112 ...
OCAP = 78  # ... and only while fewer than 78 odd bits (3^o fits u128 with headroom)
LBCAP = 1 << 120  # lower bounds above this are capped (still valid; never binding in practice)
KMAX = LMAX = 400

P15 = [1.0]  # 1.5^k
P23 = [1.0]  # (2/3)^k
for _ in range(KMAX + 1):
    P15.append(P15[-1] * 1.5)
    P23.append(P23[-1] * (2.0 / 3.0))
INV2 = [1.0]  # 2^-l
for _ in range(LMAX + 2):
    INV2.append(INV2[-1] * 0.5)
A = [3.0 * (1.0 - p) for p in P23]  # sum_{t<k} (2/3)^t

KLUMP, ANYL, LMIN, EXACT = 1, 2, 3, 4
M64 = (1 << 64) - 1


def splitmix64(z: int) -> int:
    z = (z + 0x9E3779B97F4A7C15) & M64
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
    return z ^ (z >> 31)


def mix(h: int, x: int) -> int:
    return splitmix64(h ^ ((x * 0x9E3779B97F4A7C15) & M64))


@dataclass
class Stats:
    nodes: int = 0
    evals: int = 0
    leaves: int = 0
    max_depth: int = 0
    max_bits: int = 0
    worst: float = 0.0  # largest certified ratio (sum T) X0 / (sum k); always <= c
    leaf_hash: int = 0
    bits_hist: dict = field(default_factory=dict)


@dataclass
class Node:
    R: int = 0  # number of exact runs in the prefix
    K: int = 0  # their sum of k
    al: float = 1.0  # n_R >= al * n_0
    ga: float = 0.0  # n_R = al n_0 + ga
    S: float = 0.0  # sum_{r<R} A(k_r) / al_r
    rho: float = float("inf")  # min_{j<R} S_j / K_j
    lb: int = 0  # n_0 >= lb
    N: int = 0  # residue bits
    res: int = 0  # n_0 mod 2^N
    v: int = 0  # C^N(res)
    p3: int = 1  # 3^o
    o: int = 0  # odd bits among the N
    h: int = 0  # path hash
    dev: bool = False  # past the cap and off the trajectory of res: n_0 >= res + 2^N
    lost: bool = False  # past the cap, trajectory no longer followed


U128 = 1 << 128


def push_bits(N, res, v, p3, o, dev, lost, k, l, tail_one, ncap=NCAP):
    """extend what is known about n_0 by the parity bits 1^k 0^l [1]"""
    for i in range(k + l + tail_one):
        b = 1 if (i < k or i == k + l) else 0
        if dev or lost:
            break
        if N < ncap and o < OCAP:  # refine the residue
            if (v & 1) != b:
                res += 1 << N
                v += p3
            if b:
                v = (3 * v + 1) >> 1
                p3 *= 3
                o += 1
            else:
                v >>= 1
            N += 1
        else:  # n_0 = res exactly, or n_0 >= res + 2^N
            if (v & 1) != b:
                dev = True
            elif b:
                if 3 * v + 1 >= U128:
                    lost = True
                else:
                    v = (3 * v + 1) >> 1
            else:
                v >>= 1
    return N, res, v, p3, o, dev, lost


def need(bound: float, al: float, ga: float) -> int:
    """a valid lower bound for n_0 from  al n_0 + ga >= bound"""
    y = (bound - ga) / al * SHRINK
    if not y >= 1.0:
        return 0
    if y >= float(LBCAP):
        return LBCAP
    return int(y) - 1


def n0_min(lb: int, N: int, res: int) -> int:
    if res >= lb:
        return res
    M = 1 << N
    return res + M * ((lb - res + M - 1) // M)


class Prover:
    def __init__(self, X0: int, c: Fraction, max_depth: int = 400, ncap: int = NCAP):
        self.X0 = X0
        self.c = Fraction(c)
        self.cf = self.c.numerator / self.c.denominator
        self.xf = float(X0)
        self.max_depth = max_depth
        assert ncap <= NCAP
        self.ncap = ncap  # a lower cap only serves to test the past-the-cap mode
        self.stats = Stats()
        self.fail_reason = None

    def root(self) -> Node:
        return Node(lb=self.X0 + 1)

    def evaluate(self, st: Node, k: int, kind: int, l: int = 1) -> bool:
        s = self.stats
        s.evals += 1
        xf, cf = self.xf, self.cf
        al, ga = st.al, st.ga
        lb = st.lb
        if kind == KLUMP:
            lb = max(lb, need(xf + 1.0, al, ga))
            N, res, _, _, _, dev, _ = push_bits(st.N, st.res, st.v, st.p3, st.o, st.dev, st.lost, k, 0, 0, self.ncap)
        else:
            bound = 2.0 * xf + 3.0 if l >= 2 else xf + 1.0
            lb = max(lb, need(bound, al, ga))
            f = P15[k] * INV2[l]
            al2 = al * f
            ga2 = (ga + 1.0) * f - INV2[l]
            lb = max(lb, need(xf + 1.0, al2, ga2))
            N, res, _, _, _, dev, _ = push_bits(
                st.N, st.res, st.v, st.p3, st.o, st.dev, st.lost, k, l, 1 if kind == EXACT else 0, self.ncap
            )
        if dev:
            lb = max(lb, res + (1 << N))
        if N > s.max_bits:
            s.max_bits = N
        n0 = n0_min(lb, N, res)
        u = xf / float(n0)
        ratio = None
        if st.rho * u * (1.0 + MARGIN) <= cf:
            ratio = st.rho * u
        else:
            S2 = st.S + A[k] / al
            K2 = st.K + k
            if S2 * u * (1.0 + MARGIN) - cf * K2 <= 0.0:
                ratio = S2 * u / K2
                if kind == KLUMP:
                    tail = P23[k] / al * u
                    if tail * (1.0 + MARGIN) <= cf:
                        ratio = max(ratio, tail)
                    else:
                        ratio = None
        if ratio is None:
            return False
        s.leaves += 1
        s.leaf_hash ^= mix(st.h, (k << 20) | (l << 4) | kind)
        if ratio > s.worst:
            s.worst = ratio
        return True

    def child(self, st: Node, k: int, l: int) -> Node:
        xf = self.xf
        bound = 2.0 * xf + 3.0 if l >= 2 else xf + 1.0
        lb = max(st.lb, need(bound, st.al, st.ga))
        f = P15[k] * INV2[l]
        S2 = st.S + A[k] / st.al
        K2 = st.K + k
        al2 = st.al * f
        ga2 = (st.ga + 1.0) * f - INV2[l]
        lb = max(lb, need(xf + 1.0, al2, ga2))
        rho2 = min(st.rho, S2 / K2)
        N, res, v, p3, o, dev, lost = push_bits(st.N, st.res, st.v, st.p3, st.o, st.dev, st.lost, k, l, 0, self.ncap)
        if dev:
            lb = max(lb, res + (1 << N))
        h = mix(st.h, (k << 20) | (l << 4))
        return Node(st.R + 1, K2, al2, ga2, S2, rho2, lb, N, res, v, p3, o, h, dev, lost)

    def expand(self, st: Node):
        """Run the case analysis at ``st``; return its open children, or None on failure."""
        s = self.stats
        s.nodes += 1
        depth = st.R + 1
        if depth > s.max_depth:
            s.max_depth = depth
        s.bits_hist[st.N] = s.bits_hist.get(st.N, 0) + 1
        if depth > self.max_depth:
            self.fail_reason = ("depth", st)
            return None
        out = []
        for k in range(1, KMAX):
            if self.evaluate(st, k, KLUMP):
                return out
            if self.evaluate(st, k, ANYL):
                continue
            for l in range(1, LMAX):
                if l >= 2 and self.evaluate(st, k, LMIN, l):
                    break
                if self.evaluate(st, k, EXACT, l):
                    continue
                out.append((k, l))
            else:
                self.fail_reason = ("LMAX", st, k)
                return None
        self.fail_reason = ("KMAX", st)
        return None

    def cover(self, st: Node) -> bool:
        kids = self.expand(st)
        if kids is None:
            return False
        return all(self.cover(self.child(st, k, l)) for k, l in kids)

    def prove(self) -> bool:
        return self.cover(self.root())
