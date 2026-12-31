"""Claude's independent check of Paper 5 §5's census (31 Dec 2026). Logic written afresh.

At a tie, a positive length-n word of weight k with suffix (b, b') has a positive length-(n-2) prefix of
weight k-b-b'; the steps n-1 and n are automatic (3^(k-b') > 2^(n-1) since theta > gamma - 1, and k = c_n).
So P_00 = N(k), P_01 = P_10 = N(k-1), P_11 = N(k-2), where N(w) counts positive words of length n-2.
  S1  that identity, and my parity recursion for N, against brute-force enumeration at every tie n <= 18;
  S2  the census at w = 1, 60231 <= n <= 100000: k even (sigma = 1); else odd mixed; else odd extreme,
      split into upper phase or old threshold met (eight.md/eight_lower endings) vs. new endings needed;
      else all four even. The note says [5205, 2535, 1508, 206, 960] with first dates
      [60237, 60232, 60264, 60283, 60251]; also which classes r the "new endings" cases fall in.
"""
from fractions import Fraction
from itertools import product

from p5data import EIGHT, LOWER, c8

V0, E, J, Y = c8.V0, c8.E, c8.J, (0, 3, 11, 54, 57, 24, 21, 14)
OLD = {r: (LOWER[r] if r in LOWER else EIGHT["ENDINGS"][r]) for r in range(9)}


def cmin(L):
    """least w with 3^w > 2^L"""
    w, p = 0, 1
    while p <= 1 << L:
        p *= 3
        w += 1
    return w


def walk(x, t):
    w = []
    for _ in range(t):
        w.append(x & 1)
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return x, w


def is_tie(n, k):
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)


def s1():
    checked = 0
    for n in range(3, 19):
        k = cmin(n)
        if not is_tie(n, k):
            continue
        pos = lambda w: all(3 ** sum(w[:t]) > 2 ** t for t in range(1, len(w) + 1))
        P = {s: 0 for s in product((0, 1), repeat=2)}
        N = {}
        for w in product((0, 1), repeat=n):
            if pos(w):
                if sum(w) == k:
                    P[w[-2:]] += 1
        for w in product((0, 1), repeat=n - 2):
            if pos(w):
                N[sum(w)] = N.get(sum(w), 0) + 1
        g = lambda x: N.get(x, 0)
        assert (P[(0, 0)], P[(0, 1)], P[(1, 0)], P[(1, 1)]) == (g(k), g(k - 1), g(k - 1), g(k - 2)), n
        bits = parity_rows(n - 2)[n - 2]
        assert all((bits >> x) & 1 == g(x) % 2 for x in range(n + 1)), n
        checked += 1
    print(f"S1 ok: at all {checked} ties n <= 18, (P00, P01, P10, P11) = (N(k), N(k-1), N(k-1), N(k-2)) by brute force,"
          f" and my parity recursion gives N mod 2")


def parity_rows(Lmax, keep=None):
    """bit w of row L = N_L(w) mod 2, N_L(w) = [3^w > 2^L] (N_(L-1)(w) + N_(L-1)(w-1))."""
    rows, cur = {}, 1
    lo, p = 0, 1
    for L in range(1, Lmax + 1):
        while p <= 1 << L:
            p *= 3
            lo += 1
        cur = (cur ^ (cur << 1)) & ~((1 << lo) - 1)
        if keep is None or L in keep:
            rows[L] = cur
    return rows


def worst_ratio(table, r):
    t, f, V = table[r]
    ends = [walk(V0[b] + 3 ** E[b] * V, t) for b in range(8)]
    assert tuple(y - ends[0][0] for y, _ in ends) == Y and all(sum(w) + E[b] == f for b, (_, w) in enumerate(ends))
    best = Fraction(0)
    C0 = Fraction(196675, 1053)
    for q in range(8, 14):
        for a in range(8):
            _, w = c8.run(C0 + J[a], 8 * q)
            seq = w[64:] + ends[c8.pi_pow(a, q)][1]
            p3, p2 = 1, 1
            for bit in reversed(seq):
                p3 *= 3 if bit else 1
                p2 <<= 1
                best = max(best, Fraction(p3, p2))
    return best


def s2(lo=60231, hi=100000):
    old = {r: worst_ratio(OLD, r) for r in range(9)}
    ties = []
    k, p3 = 1, 3
    for n in range(2, hi + 1):
        while p3.bit_length() <= n:
            p3 *= 3
            k += 1
        if n >= lo and p3.bit_length() >= n + 2 and (3 * p3).bit_length() <= n + 3:
            ties.append((n, k))
    rows = parity_rows(hi - 2, keep={n - 2 for n, _ in ties})
    total, first, new_r = [0] * 5, [None] * 5, {}
    for n, k in ties:
        m, i = n - 2, k - 2
        N = lambda w: (rows[m] >> w) & 1
        if k % 2 == 0:
            c = 0
        elif N(k - 1):
            c = 1
        elif N(k) or N(k - 2):
            upper = 3 ** i > 1 << m
            r = (118 * m - 187 * (i + 4)) % 9
            c = 2 if upper or Fraction(3 ** (k - 1), 1 << m) >= old[r] else 3
            if c == 3:
                new_r[r] = new_r.get(r, 0) + 1
        else:
            c = 4
        total[c] += 1
        first[c] = first[c] or n
    assert len(ties) == 10414
    print(f"S2: {len(ties)} ties in [{lo}, {hi}]: even k {total[0]}, odd mixed {total[1]}, odd extreme with old test {total[2]},"
          f" odd extreme needing new endings {total[3]} (by class r: {dict(sorted(new_r.items()))}), all even {total[4]}")
    print(f"S2: first dates {first}")
    assert total == [5205, 2535, 1508, 206, 960] and first == [60237, 60232, 60264, 60283, 60251]
    assert set(new_r) <= {2, 3, 5, 8}
    print("S2 ok: matches the note: 9,454 covered, 960 open (all four populations even), first open n = 60251")


if __name__ == "__main__":
    s1()
    s2()
    print("ALL CENSUS CHECKS PASSED")
