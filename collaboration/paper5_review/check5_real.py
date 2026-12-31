"""Claude's end-to-end check of Paper 5 with real integers (31 Dec 2026). Logic written afresh.

  T1  two bits, §4 endings: at a real tie in every class r (for r = 2, 3, 5, 8 the first tie where the OLD
      endings failed the lower-phase test, i.e. a previously uncovered date; otherwise the first lower-phase
      tie), back-solve a start with 35 copies of U then RANDOM returns from the 16; walk all eight rows
      through m = n-2: positive at every step, weight k-1, marks Y_(pi^q(a)) in order mod 32; the start is
      U mod 2^187 (so the window isolation of the first copy applies; offsets in [-256, 548] rechecked);
  T2  disjointness, two bits: three return sequences at one date (random; the same with only the last copy
      changed; all U): starts equal mod 2^187, pairwise distinct mod 2^m, and the sets
      {start + o + 2^m s : -256 <= o <= 548, 0 <= s < 32} pairwise disjoint mod Q = 2^(m+5);
  T3  three bits: at the first lower- and upper-phase ties n >= 72300 with odd k, 31 copies of U then random
      returns from the 64; seven rows positive through n-3, weight k-1, marks a translate of seven.md's Y
      mod 64; start = U mod 2^271; plus disjointness of two sequences differing only in the last copy.
"""
import random
import time

from check5_census import OLD, parity_rows, worst_ratio
from fractions import Fraction
from p5data import END, THREE, TWO, c7, c8

J8, V0, E8 = c8.J, c8.V0, c8.E
Y8 = (0, 3, 11, 54, 57, 24, 21, 14)


def ties(lo, hi):
    out = []
    k, p3 = 1, 3
    for n in range(2, hi + 1):
        while p3.bit_length() <= n:
            p3 *= 3
            k += 1
        if n >= lo and p3.bit_length() >= n + 2 and (3 * p3).bit_length() <= n + 3:
            out.append((n, k))
    return out


def pick_two():
    old = {r: worst_ratio(OLD, r) for r in range(9)}
    T = ties(60231, 80000)
    rows = parity_rows(80000 - 2, keep={n - 2 for n, _ in T})
    pick = {}
    for n, k in T:
        m, i = n - 2, k - 2
        if 3 ** i > 1 << m:
            continue                                   # upper phase
        r = (118 * m - 187 * (i + 4)) % 9
        N = lambda w: (rows[m] >> w) & 1
        uncovered_before = k % 2 and not N(k - 1) and (N(k) or N(k - 2)) and Fraction(3 ** (k - 1), 1 << m) < old[r]
        if r in (2, 3, 5, 8):
            if uncovered_before:
                pick.setdefault(r, (n, k))
        else:
            pick.setdefault(r, (n, k))
    assert set(pick) == set(range(9))
    return pick


def build_two(n, k, seq):
    m, i = n - 2, k - 2
    r = (118 * m - 187 * (i + 4)) % 9
    t, f, V = END[r]
    A, C = m - t, i + 4 - f
    p, q = (8 * C - 5 * A) // 9, (118 * A - 187 * C) // 9
    if seq is None:
        return r, p, q
    assert len(seq) == p and seq[:35] == [c8.U] * 35
    N = 1 << (m + 5)
    inv = lambda v: pow(v, -1, N)
    X = (196675 * inv(1053) + pow(2, 8 * q, N) * inv(pow(3, 5 * q - 3, N)) * (V - 203 * inv(13))) % N
    step = ((1 << 187) * inv(3 ** 118)) % N
    for u in reversed(seq):
        X = (u + step * (X - OUT2[u])) % N
    return X, r, p, q


def walk_rows(X, J, m, k, modulus):
    cbar, A_, pw = [0], 0, 1
    for t in range(1, m + 1):
        while pw <= (1 << t):
            pw *= 3
            A_ += 1
        cbar.append(A_)
    marks = []
    for j in J:
        y, A_ = X + j, 0
        for t in range(1, m + 1):
            A_ += y & 1
            y = (3 * y + 1) >> 1 if y & 1 else y >> 1
            assert A_ >= cbar[t], ("positivity", m, j, t)
        assert A_ == k - 1, ("weight", m, j)
        marks.append(y % modulus)
    return marks


def t1(rng):
    for r, (n, k) in sorted(pick_two().items()):
        t0 = time.time()
        p = build_two(n, k, None)[1]
        seq = [c8.U] * 35 + [rng.choice(TWO) for _ in range(p - 35)]
        X, r2, p, q = build_two(n, k, seq)
        assert r2 == r and X % (1 << 187) == c8.U % (1 << 187)
        marks = walk_rows(X, J8, n - 2, k, 32)
        assert all((marks[a] - marks[0] - (Y8[c8.pi_pow(a, q)] - Y8[c8.pi_pow(0, q)])) % 32 == 0 for a in range(8))
        distinct = len(set(seq[35:]))
        print(f"T1 ok: r={r} n={n} k={k} p={p} q={q} (lower phase{', old endings failed here' if r in (2, 3, 5, 8) else ''}):"
              f" {p - 35} random returns ({distinct} of 16 used); eight rows positive through m, weight k-1,"
              f" marks in order ({time.time() - t0:.0f} s)", flush=True)


def t2(rng):
    n, k = pick_two()[2]
    m = n - 2
    p = build_two(n, k, None)[1]
    a = [c8.U] * 35 + [rng.choice(TWO) for _ in range(p - 35)]
    b = a[:-1] + [next(u for u in TWO if u != a[-1])]
    c = [c8.U] * p
    Xs = []
    for seq in (a, b, c):
        X, _, _, q = build_two(n, k, seq)
        marks = walk_rows(X, J8, m, k, 32)
        assert all((marks[i] - marks[0] - (Y8[c8.pi_pow(i, q)] - Y8[c8.pi_pow(0, q)])) % 32 == 0 for i in range(8))
        Xs.append(X)
    Q = 1 << (m + 5)
    assert len({X % (1 << 187) for X in Xs}) == 1 and len({X % (1 << m) for X in Xs}) == 3
    sets = [{(X + o + (s << m)) % Q for o in range(-256, 549) for s in range(32)} for X in Xs]
    assert all(len(S) == 805 * 32 for S in sets)
    assert not (sets[0] & sets[1]) and not (sets[0] & sets[2]) and not (sets[1] & sets[2])
    val = lambda d: (d & -d).bit_length() - 1
    vab, vac, vbc = val(Xs[0] - Xs[1]), val(Xs[0] - Xs[2]), val(Xs[1] - Xs[2])
    assert 187 * (p - 1) <= vab < 187 * p <= m and 187 * 35 <= min(vac, vbc) and max(vac, vbc) < m
    print(f"T2 ok: n={n} p={p}: three sequences (random / last copy changed / all U) all valid; starts equal mod 2^187;"
          f" 2-adic valuations of the differences {vab} (in [187(p-1), 187p)), {vac}, {vbc}, all < m = {m};"
          f" the three placement sets (25,760 each) are pairwise disjoint mod Q")


def build_three(n, seq):
    k = (n * 971) // 1539
    p3 = 3 ** k
    while p3 <= (1 << n):
        p3 *= 3
        k += 1
    r = (171 * (n - 3) - 271 * (k + 2)) % 13
    t, f, V = c7.ENDINGS[r]
    A, Eq = n - 3 - t, k + 2 - f
    p, q = (8 * Eq - 5 * A) // 13, (171 * A - 271 * Eq) // 13
    if seq is None:
        return k, p, q
    assert len(seq) == p and seq[:31] == [c7.U] * 31
    N = 1 << (n + 3)
    inv = lambda a: pow(a, -1, N)
    X = (2649 * inv(13) + (1 << (8 * q)) * inv(3 ** (5 * q - 3)) * (V - 179 * inv(13))) % N
    step = ((1 << 271) * inv(3 ** 171)) % N
    for u in reversed(seq):
        X = (u + step * (X - OUT3[u])) % N
    return X, k, p, q


def t3(rng):
    picks = {}
    for n, k in ties(72300, 90000):
        if k % 2:
            phase = "lower" if 4 * 3 ** k < 9 * (1 << n) else "upper"
            picks.setdefault(phase, (n, k))
    for phase, (n, k) in sorted(picks.items()):
        t0 = time.time()
        _, p, q = build_three(n, None)
        seq = [c7.U] * 31 + [rng.choice(THREE) for _ in range(p - 31)]
        X, k2, p, q = build_three(n, seq)
        assert k2 == k and X % (1 << 271) == c7.U % (1 << 271)
        marks = walk_rows(X, c7.J, n - 3, k, 64)
        assert any(sorted((x + c) % 64 for x in marks) == sorted(c7.Y) for c in range(64))
        seq2 = seq[:-1] + [next(u for u in THREE if u != seq[-1])]
        X2 = build_three(n, seq2)[0]
        walk_rows(X2, c7.J, n - 3, k, 64)
        assert X2 % (1 << 271) == X % (1 << 271) and (X2 - X) % (1 << (n - 3)) != 0
        print(f"T3 ok: n={n} k={k} ({phase} phase) p={p} q={q}: {p - 31} random returns ({len(set(seq[31:]))} of 64 used);"
              f" seven rows positive through n-3, weight k-1, marks a translate of Y; a second sequence differing in the"
              f" last copy is also valid, equal mod 2^271, distinct mod 2^(n-3) ({time.time() - t0:.0f} s)", flush=True)


OUT2 = {u: c8.run(u, 187)[0] for u in TWO}
OUT3 = {u: c7.walk(u, 271)[0] for u in THREE}

if __name__ == "__main__":
    rng = random.Random(2026)
    t1(rng)
    t2(rng)
    t3(rng)
    print("ALL REAL-TRAJECTORY CHECKS PASSED")
