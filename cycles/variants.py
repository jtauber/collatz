"""The same methods applied to other maps T(n) = n/2 (n even), (a n + d)/2 (n odd).

3n+1 has one known cycle.  3n-1, which is 3n+1 on the negative integers, has
three: {1}, {5, 7, 10} and an 11-member cycle starting at 17.  5n+1 also has
three, although most of its orbits appear to grow without bound.  Running the
cycle-bound and density machinery on maps whose cycles are known checks that the
bounds really are bounds: they must never rule out a cycle that exists.  It also
shows what is special about 3n+1.

Cycle bounds
------------
A cycle with K odd members n_i and L even members (N = K + L) satisfies the
product formula (exact, from multiplying T(n)/n around the cycle)

    2^N = prod_{n_i odd} (a + d/n_i).

If every member exceeds X0 then N/K lies in

    (log2 a, log2(a + d/X0)]     (d > 0)    or    [log2(a - |d|/X0), log2 a)   (d < 0),

so cycles of 3n+1 and 5n+1 sit just *above* log2 a and cycles of 3n-1 just
*below* it.  K is at least the smallest denominator of a fraction in that
interval (Eliahou's method; ``eliahou_bound``).  The census establishes X0: every
odd n <= X0 must drop below itself, return to itself (a cycle minimum), or be
reported as unresolved (5n+1 has many such orbits).

1-circuits
----------
A 1-circuit is K odd steps from its minimum x followed by L even steps back to x.
With u = (a-2) n + d an odd step multiplies u by a/2, which forces

    x = (2^K c - d)/(a - 2),     c = d (2^L - 1)/(2^N - a^K)  an integer.

For |d| = 1 a solution needs |N - K log2 a| < 3 * 2^-K, which the continued
fraction of log2 a rules out for all K from about 100 up to the next convergent
denominator (``one_circuit_range``).  Steiner's theorem does the 3n+1 case for
every K, using a transcendence bound we do not have for log2 5.

Stopping times (Terras)
-----------------------
The parity vectors of length k of the residues mod 2^k are all 2^k words, each
once, for every odd a and d.  So the distribution of the coefficient stopping
time (the first j with a^(o_j) < 2^j, o_j = number of odd steps among the
first j) depends only on a.  It is computed exactly by counting words
(``stopping_time_counts``).  For a = 3 it is a probability distribution
(Terras's theorem).  For a = 5 the walk drifts upward, log2 5 > 2, and a
positive fraction of residue classes never drops.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from fractions import Fraction
from math import ceil

from .cf import cf_of_interval, simplest_between
from .numbers import LN2, I, ln, precision


# ----- the maps ---------------------------------------------------------------


@dataclass(frozen=True)
class Map:
    a: int
    d: int

    def __post_init__(self):
        if self.a < 3 or self.a % 2 == 0 or self.d % 2 == 0 or self.d <= -self.a:
            raise ValueError("need odd a >= 3 and odd d > -a")

    @property
    def name(self) -> str:
        return f"{self.a}n{self.d:+d}"

    def T(self, n: int) -> int:
        return (self.a * n + self.d) >> 1 if n & 1 else n >> 1

    def log2a(self) -> I:
        return ln(self.a) / LN2()

    def log2_shifted(self, X0: int) -> I:
        """log2(a + d/X0)."""
        return (ln(self.a * X0 + self.d) - ln(X0)) / LN2()


MAPS = {m.name: m for m in (Map(3, 1), Map(3, -1), Map(5, 1), Map(5, -1))}


@dataclass(frozen=True)
class Cycle:
    members: tuple[int, ...]  # in orbit order, starting at the minimum

    @property
    def N(self) -> int:
        return len(self.members)

    @property
    def K(self) -> int:
        return sum(n & 1 for n in self.members)

    @property
    def L(self) -> int:
        return self.N - self.K

    @property
    def min(self) -> int:
        return self.members[0]

    @property
    def max(self) -> int:
        return max(self.members)

    @property
    def circuits(self) -> int:
        """Number of maximal runs of odd members (the m of an m-cycle)."""
        if self.L == 0:
            return 1
        ms = self.members
        return sum(1 for i in range(self.N) if ms[i] & 1 and not ms[i - 1] & 1)

    @property
    def parity(self) -> str:
        return "".join("1" if n & 1 else "0" for n in self.members)


def cycle_from(m: Map, n: int, max_len: int = 10**6) -> Cycle:
    """The cycle through n (which must be periodic), rotated to start at its minimum."""
    orbit = [n]
    x = m.T(n)
    while x != n:
        orbit.append(x)
        if len(orbit) > max_len:
            raise ValueError(f"{n} not periodic within {max_len} steps")
        x = m.T(x)
    i = orbit.index(min(orbit))
    return Cycle(tuple(orbit[i:] + orbit[:i]))


def product_formula_holds(m: Map, c: Cycle) -> bool:
    """2^N == prod over odd members of (a + d/n), exactly."""
    p = Fraction(1)
    for n in c.members:
        if n & 1:
            p *= Fraction(m.a * n + m.d, n)
    return p == 2**c.N


# ----- census and cycle bound -------------------------------------------------------


def _pad() -> Fraction:
    return Fraction(1, 10 ** (precision() - 5))


def eliahou_interval(m: Map, X0: int) -> tuple[Fraction, Fraction]:
    """(lo, hi) with lo < N/K < hi for every cycle all of whose members exceed X0.

    An outer enclosure: the smallest denominator in (lo, hi) is a lower bound for K."""
    la, ls = m.log2a(), m.log2_shifted(X0)
    if m.d > 0:
        lo, hi = la.fractions()[0], ls.fractions()[1]
    else:
        lo, hi = ls.fractions()[0], la.fractions()[1]
    return lo - _pad(), hi + _pad()


def eliahou_bound(m: Map, X0: int) -> Fraction:
    """N/K with the smallest K (and N) that a cycle with all members > X0 can have."""
    return simplest_between(*eliahou_interval(m, X0))


def _length_ratio(m: Map, n0: int) -> Fraction:
    """c with N <= c K for every cycle whose members are all >= n0 (rigorous upper bound)."""
    if m.d > 0:  # 2^N = prod (a + d/n_i) <= (a + d/n0)^K
        return m.log2_shifted(n0).fractions()[1]
    return m.log2a().fractions()[1]  # 2^N < a^K


def _census_chunk(a: int, d: int, lo: int, hi: int, lim: list[float]):
    """Odd n in [lo, hi): iterate until the orbit drops below n or returns to n, or until
    steps + t >= lim[bit length of n - 1], where x > 2^t n.  Returns (cycle minima,
    excluded) with excluded = [(n, steps, t)]."""
    mins, excl = [], []
    for n in range(lo | 1, hi, 2):
        x, j, nb = n, 0, n.bit_length()
        L = lim[nb - 1]
        while True:
            for _ in range(64):
                x = (a * x + d) >> 1 if x & 1 else x >> 1
                if x <= n:
                    break
            else:
                j += 64
                t = x.bit_length() - nb - 1
                if j + t >= L:
                    excl.append((n, j, max(t, 0)))
                    break
                continue
            if x == n:
                mins.append(n)
            break
    return mins, excl


@dataclass
class Census:
    map: Map
    X0: int
    K_target: int
    cycles: list[Cycle] = field(default_factory=list)
    excluded: list[tuple[int, int, int]] = field(default_factory=list)  # (n, steps, t)
    K_eliahou: int = 0  # cycles with all members > X0 have K >= this ...
    N_eliahou: int = 0  # ... and N >= this
    K_excluded: int | None = None  # cycles whose minimum is an excluded n have K >= this
    K_bound: int = 0  # every cycle not in `cycles` has K >= K_bound


def census(m: Map, X0: int, K_target: int | None = None, workers: int = 1,
           chunk: int = 1 << 20, min_steps: int = 1024) -> Census:
    """Find every cycle with K < K_bound (rigorous).

    Odd n <= X0 are iterated until they drop below n (then n is not a cycle minimum)
    or return to n (a cycle).  An n that does neither in s steps, ending at x > 2^t n,
    can only be the minimum of a cycle with N >= s + t + 1 members (each step at most
    halves), hence K >= N/c where N <= c K (``_length_ratio``); and K is also at least
    the Eliahou bound for members >= n.  Iteration stops once this reaches K_target
    (default: the Eliahou bound at X0, which covers cycles with all members > X0), and
    in any case not before min_steps steps."""
    f = eliahou_bound(m, X0)
    if K_target is None:
        K_target = f.denominator
    res = Census(m, X0, K_target, K_eliahou=f.denominator, N_eliahou=f.numerator)
    # per bucket i (2^i <= n < 2^(i+1)): the Eliahou K for members >= 2^i, and c
    nbits = X0.bit_length()
    K_eli = [1] + [eliahou_bound(m, (1 << i) - 1).denominator for i in range(1, nbits)]
    c = [_length_ratio(m, 1 << i) for i in range(nbits)]
    lim = [max(min_steps, 0.0 if K_eli[i] >= K_target else float(K_target * c[i]) + 1)
           for i in range(nbits)]
    ranges = [(lo, min(lo + chunk, X0 + 1)) for lo in range(1, X0 + 1, chunk)]
    if workers > 1:
        from concurrent.futures import ProcessPoolExecutor

        with ProcessPoolExecutor(workers) as ex:
            futs = [ex.submit(_census_chunk, m.a, m.d, lo, hi, lim) for lo, hi in ranges]
            parts = [f.result() for f in futs]
    else:
        parts = [_census_chunk(m.a, m.d, lo, hi, lim) for lo, hi in ranges]
    for mins, excl in parts:
        res.cycles += [cycle_from(m, n) for n in mins]
        res.excluded += excl
    K = res.K_eliahou
    if res.excluded:
        res.K_excluded = min(
            max(K_eli[n.bit_length() - 1], ceil((s + t + 1) / c[n.bit_length() - 1]))
            for n, s, t in res.excluded)
        K = min(K, res.K_excluded)
    res.K_bound = K
    return res


# ----- continued fractions of log2 a ------------------------------------------


def convergents(m: Map) -> list[tuple[int, int]]:
    """Convergents p/q of log2 a that are certain at the current precision."""
    lo, hi = m.log2a().fractions()
    p0, q0, p1, q1 = 1, 0, 0, 1  # p_{-1}/q_{-1}, p_{-2}/q_{-2}
    out = []
    for t in cf_of_interval(lo, hi):
        p0, q0, p1, q1 = t * p0 + p1, t * q0 + q1, p0, q0
        out.append((p0, q0))
    return out


def approximation_kind(m: Map, p: int, q: int) -> str:
    """'convergent', 'semiconvergent' or 'other' for the fraction p/q (lowest terms)."""
    lo, hi = m.log2a().fractions()
    terms = cf_of_interval(lo, hi)
    P, Q = [1, terms[0]], [0, 1]  # P[i+1]/Q[i+1] = i-th convergent
    if (p, q) == (terms[0], 1):
        return "convergent"
    for t in terms[1:]:
        for j in range(1, t + 1):
            pj, qj = P[-2] + j * P[-1], Q[-2] + j * Q[-1]
            if qj > q:
                return "other"
            if (pj, qj) == (p, q):
                return "convergent" if j == t else "semiconvergent"
        P.append(P[-2] + t * P[-1])
        Q.append(Q[-2] + t * Q[-1])
    raise ValueError("raise the precision")


# ----- 1-circuits ----------------------------------------------------------------


def _check_circuit(m: Map, x: int, K: int, L: int) -> bool:
    y = x
    for _ in range(K):
        if not y & 1:
            return False
        y = m.T(y)
    for _ in range(L):
        if y & 1:
            return False
        y >>= 1
    return y == x


def one_circuits(m: Map, K0: int) -> list[Cycle]:
    """Every 1-circuit with K <= K0 odd steps (exact integer search, |d| = 1)."""
    if abs(m.d) != 1:
        raise ValueError("1-circuit search implemented for d = +-1")
    a, d = m.a, m.d
    found = []
    # L = 0: a fixed point x = -d/(a-2)
    if (-d) % (a - 2) == 0 and -d // (a - 2) >= 1 and _check_circuit(m, -d // (a - 2), 1, 0):
        found.append(cycle_from(m, -d // (a - 2)))
    for K in range(1, K0 + 1):
        aK, pK = a**K, 2**K
        # need |2^N - a^K| <= 2^L - 1, so 2^L (2^K - 1) <= a^K
        L = 1
        while (pK - 1) << L <= aK:
            D = (pK << L) - aK
            if D:
                num = d * ((1 << L) - 1)
                if num % D == 0:
                    X = pK * (num // D) - d
                    if X % (a - 2) == 0:
                        x = X // (a - 2)
                        if x >= 1 and _check_circuit(m, x, K, L):
                            found.append(cycle_from(m, x))
            L += 1
    return found


@dataclass
class CircuitRange:
    map: str
    K_searched: int  # exhaustive search up to here ...
    gap: Fraction  # ... and ||K log2 a|| >= gap for all K < Q ...
    Q: int  # ... which rules out K_searched < K < Q
    circuits: list[Cycle]


def one_circuit_range(m: Map, min_Q: int = 10**40) -> CircuitRange:
    """All 1-circuits with K < Q, for a Q >= min_Q (a convergent denominator of log2 a).

    A 1-circuit with L >= 1 has |2^N - a^K| <= 2^L - 1, so |1 - a^K/2^N| < 2^-K and
    |N - K log2 a| < 3 * 2^-K.  For K < q_{n+1}, ||K log2 a|| >= |q_n log2 a - p_n|
    (best approximation), so only K with 3 * 2^-K > that gap need the exact search."""
    conv = convergents(m)
    for i in range(len(conv) - 1):
        if conv[i + 1][1] >= min_Q:
            break
    else:
        raise ValueError("raise the precision")
    p, q = conv[i]
    Q = conv[i + 1][1]
    gap_iv = I(q) * m.log2a() - I(p)
    lo, hi = gap_iv.fractions()
    gap = min(abs(lo), abs(hi)) if lo * hi > 0 else None
    if gap is None:
        raise ValueError("raise the precision")
    K0 = 1
    while Fraction(3, 2**K0) > gap:
        K0 += 1
    return CircuitRange(m.name, K0, gap, Q, one_circuits(m, K0))


# ----- stopping times -------------------------------------------------------------


def stopping_time_counts(a: int, kmax: int) -> tuple[list[int], list[int]]:
    """Exact counts of parity words, for j = 0..kmax:

    first[j] = words of length j whose coefficient walk first drops at step j
               (a^o_j < 2^j, and a^o_i > 2^i for 1 <= i < j),
    alive[j] = words of length j that have not dropped yet.

    By Terras's bijection P(sigma = j) = first[j] / 2^j and P(sigma > j) = alive[j] / 2^j
    for every map with this a, whatever d is."""
    first, alive = [0] * (kmax + 1), [1] + [0] * kmax
    surv, off = [1], 0  # surv[i] = words with off + i odd steps that have not dropped
    t, at = -1, 1  # t = largest o with a^o < 2^j; at = a^(t+1)
    for j in range(1, kmax + 1):
        new = surv + [0]
        for i in range(len(surv) - 1, -1, -1):
            new[i + 1] += surv[i]
        pj = 1 << j
        while at < pj:
            t, at = t + 1, at * a
        cut = t - off + 1
        if cut > 0:
            first[j] = sum(new[:cut])
            new, off = new[cut:], off + cut
        surv = new
        alive[j] = sum(surv)
    return first, alive


def chernoff_rate(a: int) -> I:
    """A lower bound for D(beta || 1/2), beta = 1/log2 a.

    P(Bin(j, 1/2) <= beta j) <= exp(-j D) for beta < 1/2 (a > 4), and
    P(Bin(j, 1/2) >= beta j) <= exp(-j D) for beta > 1/2 (a = 3).  D is decreasing in
    beta below 1/2 and increasing above, so it is evaluated at the end of the beta
    enclosure nearer 1/2."""
    blo, bhi = (LN2() / ln(a)).fractions()
    B = I(bhi if bhi < Fraction(1, 2) else blo)
    D = B * (2 * B).ln() + (1 - B) * (2 * (1 - B)).ln()
    return I(D.lo)


@dataclass
class StoppingStats:
    a: int
    kmax: int
    p_finite: tuple[Fraction, Fraction]  # P(sigma < infinity) lies in [lo, hi]
    mean: tuple[Fraction, Fraction]  # E[sigma | sigma < infinity] lies in [lo, hi]
    first: list[int]
    alive: list[int]

    def p_eq(self, j: int) -> Fraction:
        return Fraction(self.first[j], 1 << j)

    def p_le(self, k: int) -> Fraction:
        return Fraction(1) - Fraction(self.alive[k], 1 << k)


def stopping_stats(a: int, kmax: int) -> StoppingStats:
    """Rigorous brackets for P(sigma < inf) and E[sigma | sigma < inf]: exact counts up
    to kmax plus Chernoff tails beyond."""
    first, alive = stopping_time_counts(a, kmax)
    den = 1 << kmax
    p = Fraction(den - alive[kmax], den)  # P(sigma <= kmax)
    m1 = Fraction(sum(j * f << (kmax - j) for j, f in enumerate(first)), den)  # E[sigma; sigma <= kmax]
    q = Fraction(I(-chernoff_rate(a).lo).exp().hi)  # >= e^-D
    if a < 4:
        # P(sigma > j) <= P(a^o_j > 2^j) <= q^j, so sigma < inf almost surely (Terras)
        # and E sigma = sum_{j >= 0} P(sigma > j)
        head = sum(Fraction(alive[j], 1 << j) for j in range(kmax))
        tail = q**kmax / (1 - q)
        return StoppingStats(a, kmax, (Fraction(1), Fraction(1)), (head, head + tail), first, alive)
    # P(sigma = j) <= P(a^o_j < 2^j) <= q^j
    r = q ** (kmax + 1)
    tail0 = r / (1 - q)  # sum_{j > kmax} q^j
    tail1 = r * ((kmax + 1) * (1 - q) + q) / (1 - q) ** 2  # sum_{j > kmax} j q^j
    return StoppingStats(a, kmax, (p, p + tail0), (m1 / (p + tail0), (m1 + tail1) / p), first, alive)


def drop_thresholds(a: int, kmax: int) -> list[int]:
    """thr[j] = largest o with a^o < 2^j (j >= 1): the coefficient walk has dropped at
    step j iff o_j <= thr[j]."""
    thr, t, at = [-1] * (kmax + 1), -1, 1
    for j in range(1, kmax + 1):
        while at < 1 << j:
            t, at = t + 1, at * a
        thr[j] = t
    return thr


def stopping_time_histogram(m: Map, lo: int, hi: int, cap: int) -> dict:
    """For lo <= n < hi: the stopping time sigma(n) (first j >= 1 with T^j(n) < n) and
    the coefficient stopping time tau(n) (first j with a^o_j < 2^j along n's orbit).

    hist[j] counts sigma = j for j <= cap; 'not_dropped' counts sigma > cap (cycle
    minima included).  'mismatch' lists n with sigma(n) != tau(n); 'undecided' counts n
    with both beyond cap."""
    a, d = m.a, m.d
    thr = drop_thresholds(a, cap)
    hist = [0] * (cap + 1)
    never, undecided, mismatch = 0, 0, []
    for n in range(lo, hi):
        x, o, tau, sigma = n, 0, 0, 0
        for j in range(1, cap + 1):
            if x & 1:
                o += 1
                x = (a * x + d) >> 1
            else:
                x >>= 1
            if not tau and o <= thr[j]:
                tau = j
            if x < n:
                sigma = j
                break
        if sigma:
            hist[sigma] += 1
        else:
            never += 1
        # tau is only tracked up to sigma: for d > 0, tau <= sigma always (T^j n < n needs
        # a^o_j < 2^j); for d < 0, tau >= sigma, and tau = 0 at the break means tau > sigma
        if sigma != tau:
            mismatch.append(n)
        elif not sigma:
            undecided += 1
    return {"lo": lo, "hi": hi, "cap": cap, "hist": hist, "not_dropped": never,
            "undecided": undecided, "mismatch": mismatch}
