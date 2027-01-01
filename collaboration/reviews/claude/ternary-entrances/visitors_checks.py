"""Claude's independent checks for ternary-entrances/visitors.md (body e613aac4663c). Standard library only, fixed seeds.
Exact: the shell parity bijection, the affine bound U^j z <= 2*3^q + (3/2)^j and q >= j/alpha - O(1) for failing sites,
the failing-site counts against 2^((1-delta) j), the low-return exception B_0 of §3 at M_0 = a = 13 (and 19), and the
valuation bound behind the total-stopping-time remark in §4. Numerical: the bottom bound (3) from odd octaves.
Run: python3 -I -B visitors_checks.py
"""
import random
from math import comb, log2

ALPHA = log2(3)
MU = 2 - ALPHA
H2 = lambda p: -(p * log2(p) + (1 - p) * log2(1 - p))
DELTA = 1 - H2(1 / ALPHA)


def U(z):
    return z >> 1 if z % 2 == 0 else (3 * z + 1) >> 1


def S(x):
    y = 3 * x + 1
    return y >> ((y & -y).bit_length() - 1)


def shells(jmax=16):
    """For every z in D_j = [2^j, 2^(j+1)): parity words of length j are all distinct (bijection); the affine bound;
    and for failing sites (U^i z >= 2^j for all 1 <= i <= j) the odd count q satisfies q >= j/alpha - c."""
    rows = []
    worst_gap = 0.0
    for j in range(4, jmax + 1):
        words = set()
        fail = 0
        for z in range(2 ** j, 2 ** (j + 1)):
            w, q, y, ok = 0, 0, z, True
            low = False
            for i in range(j):
                if y % 2:
                    q += 1
                    w |= 1 << i
                y = U(y)
                if y < 2 ** j:
                    low = True
            words.add(w)
            assert y <= 2 * 3 ** q + (3 / 2) ** j, (j, z)
            if not low:
                fail += 1
                worst_gap = max(worst_gap, j / ALPHA - q)
        assert len(words) == 2 ** j
        tail = sum(comb(j, q) for q in range(j + 1) if q >= j / ALPHA - 2)
        rows.append((j, fail, round(2 ** ((1 - DELTA) * j)), tail))
    return rows, worst_gap


def first_low(x, m0):
    """First odd vertex <= m0 on the odd orbit of x (date zero allowed) and its date."""
    d = 0
    while x > m0:
        x = S(x)
        d += 1
    return x, d


def exception(m0, a, lo, hi):
    """§3: pairs (z, v) with v on z's odd orbit (before z reaches 1), v in A, but not (z in A and d(z) >= d(v)).
    Returns the count, B_0, and whether every such v lies in B_0 (the guarded inference)."""
    b0 = set(range(1, m0 + 1, 2))
    for w in range(1, m0 + 1, 2):
        seg, y = [w], S(w)
        for _ in range(10000):
            seg.append(y)
            if y <= m0:
                b0.update(seg)
                break
            y = S(y)
    inA = {}

    def member(v):
        if v not in inA:
            e, d = first_low(v, m0)
            inA[v] = (e == a, d)
        return inA[v]
    bad, guarded, starts = 0, True, set()
    for z in range(lo | 1, hi + 1, 2):
        za, zd = member(z)
        y, seen = z, set()
        while True:
            if y not in seen:
                seen.add(y)
                va, vd = member(y)
                if va and not (za and zd >= vd):
                    bad += 1
                    starts.add(z)
                    guarded &= y in b0
            if y == 1:
                break
            y = S(y)
    return bad, len(starts), sorted(b0), guarded


def valuation_bound(n=200000):
    """§4 remark: on the odd path to 1, sum of valuations <= log2 x + 2 d(x)."""
    for x in range(3, 2 * n, 2):
        y, s, d = x, 0, 0
        while y != 1:
            t = 3 * y + 1
            v = (t & -t).bit_length() - 1
            s += v
            y = t >> v
            d += 1
        assert s <= log2(x) + 2 * d, x
    return n - 1


def bottom(r, logH, n=4000, seed=7):
    """(3): uniform odd start in (2^(r-1), 2^r]; fraction not reaching an odd vertex <= H = 2^logH within (1+r)^2 odd steps."""
    rng = random.Random(seed + r)
    H = 2 ** logH
    miss = 0
    for _ in range(n):
        x = rng.randrange(2 ** (r - 1) + 1, 2 ** r + 1) | 1
        k = 0
        while x > H and k <= (1 + r) ** 2:
            x = S(x)
            k += 1
        miss += x > H
    return miss / n


def main():
    print("delta = 1 - H_2(1/alpha) = %.4f" % DELTA)
    rows, gap = shells()
    print("§2.1 shells D_j, j = 4..16: all 2^j parity words distinct; U^j z <= 2*3^q + (3/2)^j for every z; "
          "failing sites have q >= j/alpha - %.2f" % gap)
    print("  j, failing sites, 2^((1-delta) j), binomial tail q >= j/alpha - 2:")
    for j, f, b, t in rows:
        print("  %2d %6d %6d %6d" % (j, f, b, t))
    for m0, a in ((13, 13), (19, 19)):
        bad, ns, b0, ok = exception(m0, a, 2 ** 13, 2 ** 14)
        print("§3 low-return exception at M_0 = a = %d over odd (2^13, 2^14]: %d (start, visited vertex) pairs from %d starts "
              "break the unguarded inference; B_0 = %s; every such vertex is in B_0: %s" % (m0, bad, ns, b0, ok))
    print("§4 valuation bound sum v <= log2 x + 2 d(x) on the path to 1 for the %d odd x below 400,000" % valuation_bound())
    for r, logH in ((20, 6), (30, 8), (40, 10), (60, 12)):
        print("(3) octave 2^%d, H = 2^%d: fraction missing [1, H] within (1 + r)^2 odd steps = %.4f "
              "(the bound (1 + r)^4 H^-delta is vacuous here)" % (r, logH, bottom(r, logH)))
    print("PASS")


if __name__ == "__main__":
    main()
