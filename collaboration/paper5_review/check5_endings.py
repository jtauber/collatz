"""Claude's independent check of Paper 5 §3 and §4 (31 Dec 2026). Logic written afresh; data from p5data.

  E1  the nine endings of §4 (five from eight_lower.py, four new): class D = 118t-187f = r mod 9, D <= 79,
      8f-5t <= 50; from V0_b + 3^(E_b) V each row takes t steps with f - E_b ones and ends at common + Y_b;
      the printed table (t, f, 8f-5t, D) matches the note;
  E2  forward bridge after 315 copies; every suffix after the bridge satisfies 3^(c+1) <= 2^(s+3), checked
      DIRECTLY for 8 <= q <= QMAX (not only q <= 13), every row and ending; the repeat part has period 24 with
      15 ones and 3^15 < 2^24; the worst ratio 3^c/2^s over q = 8..13 equals the note's (c, s) in each class;
  E3  §3 at EVERY tie: two bits, both ending tables (pair.md's for sigma = +-1 and §4's), 60231 <= n <= NMAX:
      9p = 8k-5n+26-(8f-5t), p >= 315, q >= 8, p > n/190 - 3, 187p <= m;
      three bits (seven.md's 13 endings), 72300 <= n <= NMAX: 13p = 8k-5n+31-(8f-5t), p >= 265, p > n/275,
      q >= 13, 271p <= n-3; plus the rational facts the general proof uses.
Usage: python3 -B check5_endings.py [NMAX] [QMAX]
"""
import sys
from fractions import Fraction

from p5data import END, P4, assignments, c7, c8

J, Z, E, PI, V0, Y = c8.J, c8.Z, c8.E, c8.PI, c8.V0, (0, 3, 11, 54, 57, 24, 21, 14)
PAIR_END = assignments(P4 / "pair.py")["ENDINGS"]
NOTE = {0: (708, 447, 36, -45, 305, 482), 1: (645, 407, 31, 1, 346, 547), 2: (892, 563, 44, -25, 505, 799),
        3: (781, 493, 39, -33, 399, 631), 4: (889, 561, 43, -5, 481, 761), 5: (949, 599, 47, -31, 522, 826),
        6: (878, 554, 42, 6, 493, 780), 7: (839, 529, 37, 79, 452, 715), 8: (1038, 655, 50, -1, 558, 883)}


def walk(x, t):
    w = []
    for _ in range(t):
        w.append(x & 1)
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return x, w


def tails(r):
    t, f, V = END[r]
    out = []
    for b in range(8):
        y, w = walk(V0[b] + 3 ** E[b] * V, t)
        assert sum(w) + E[b] == f, ("ending weight", r, b)
        out.append((y, w))
    assert tuple(y - out[0][0] for y, _ in out) == Y, ("marks", r)
    return out


def e1():
    for r in range(9):
        t, f, _ = END[r]
        d = 118 * t - 187 * f
        assert d % 9 == r and d <= 79 and 8 * f - 5 * t <= 50, ("class", r)
        assert (t, f, 8 * f - 5 * t, d) == NOTE[r][:4], ("table", r)
        tails(r)
    print("E1 ok: nine endings in classes 0..8, D <= 79, 8f-5t <= 50, rows end at common + Y_b; table matches the note")


def e2(qmax):
    C0 = Fraction(196675, 1053)
    assert 3 ** 15 < 1 << 24
    for a in range(8):
        _, w = c8.run(C0 + J[a], 64)
        assert c8.positive_from(w, 118 * 315, 187 * 315), ("forward bridge", a)
    T = {r: tails(r) for r in range(9)}
    worst = {r: (Fraction(0), None) for r in range(9)}
    tight = 0.0
    for q in range(8, qmax + 1):
        for a in range(8):
            _, w = c8.run(C0 + J[a], 8 * q)
            b = c8.pi_pow(a, q)
            rep = w[64:]
            assert all(rep[s] == rep[s + 24] for s in range(len(rep) - 24))
            assert all(sum(rep[s:s + 24]) == 15 for s in range(0, len(rep) - 23, 24))
            for r in range(9):
                c, p3, p2 = 0, 1, 1
                for s, bit in enumerate(reversed(rep + T[r][b][1]), 1):
                    if bit:
                        c += 1
                        p3 *= 3
                    p2 <<= 1
                    assert 3 * p3 <= 8 * p2, ("suffix bound", q, a, r, s)
                    tight = max(tight, 3 * p3 / (8 * p2))
                    if q <= 13 and Fraction(p3, p2) > worst[r][0]:
                        worst[r] = (Fraction(p3, p2), (c, s))
    for r in range(9):
        c, s = NOTE[r][4:]
        assert worst[r][0] == Fraction(3 ** c, 1 << s), ("worst (c, s)", r, worst[r][1], (c, s))
    print(f"E2 ok: forward bridge after 315 copies; 3^(c+1) <= 2^(s+3) for every post-bridge suffix, 8 <= q <= {qmax},"
          f" all rows, all nine endings (largest 3^(c+1)/2^(s+3) = {tight:.4f}); period 24, 15 ones;"
          f" worst ratio per class over q = 8..13 equals the note's 3^c/2^s")


def e3(nmax):
    # rational facts (gamma = log2 3)
    assert 3 ** 665 > 1 << 1054 and 3 ** 971 < 1 << 1539 and 3 ** 12 > 1 << 19
    assert 8 * 971 - 5 * 1539 == 73 and 118 * 1054 - 187 * 665 == 17
    assert 60231 * 971 > 38001 * 1539 and 73 * 38000 > (9 * 314 + 23) * 971
    assert 4 * 17 * 38000 > (4 * (9 * 8 + 748 + 79) + 118) * 665
    assert 73 * 190 > 9 * 1539 and 73 * 275 > 13 * 1539
    assert max(8 * f - 5 * t for t, f, _ in PAIR_END) <= 50 and max(118 * t - 187 * f for t, f, _ in PAIR_END) <= 79
    assert max(8 * f - 5 * t for t, f, _ in c7.ENDINGS) <= 31
    two = {"pair": [10 ** 9, 10 ** 9, 0], "sec4": [10 ** 9, 10 ** 9, 0]}
    three = [10 ** 9, 10 ** 9, 0]
    ties = 0
    k, p3 = 1, 3
    for n in range(2, nmax + 1):
        while p3.bit_length() <= n:
            p3 *= 3
            k += 1
        if n < 60231 or not (p3.bit_length() >= n + 2 and (3 * p3).bit_length() <= n + 3):
            continue
        ties += 1
        m, i = n - 2, k - 2
        r = (118 * m - 187 * (i + 4)) % 9
        for name, (t, f) in (("pair", PAIR_END[r][:2]), ("sec4", END[r][:2])):
            A, C = m - t, i + 4 - f
            assert (8 * C - 5 * A) % 9 == 0 and (118 * A - 187 * C) % 9 == 0, (n, name)
            p, q = (8 * C - 5 * A) // 9, (118 * A - 187 * C) // 9
            assert 187 * p + 8 * q == A and 118 * p + 5 * q == C
            assert 9 * p == 8 * k - 5 * n + 26 - (8 * f - 5 * t)
            assert p >= 315 and q >= 8 and 190 * (p + 3) > n and 187 * p <= m, (n, name, p, q)
            s = two[name]
            s[0], s[1], s[2] = min(s[0], p), min(s[1], q), s[2] + 1
        if n >= 72300:
            r3 = (171 * (n - 3) - 271 * (k + 2)) % 13
            t, f, _ = c7.ENDINGS[r3]
            A, Eq = n - 3 - t, k + 2 - f
            assert (8 * Eq - 5 * A) % 13 == 0 and (171 * A - 271 * Eq) % 13 == 0
            p, q = (8 * Eq - 5 * A) // 13, (171 * A - 271 * Eq) // 13
            assert 13 * p == 8 * k - 5 * n + 31 - (8 * f - 5 * t)
            assert p >= 265 and 275 * p > n and q >= 13 and 271 * p <= n - 3, (n, p, q)
            three[0], three[1], three[2] = min(three[0], p), min(three[1], q), three[2] + 1
    print(f"E3 ok: {ties} ties in [60231, {nmax}]; two bits, pair.md endings: min p {two['pair'][0]}, min q {two['pair'][1]};"
          f" §4 endings: min p {two['sec4'][0]}, min q {two['sec4'][1]}; p > n/190 - 3 and 187p <= m at all")
    print(f"E3 ok: three bits, {three[2]} ties in [72300, {nmax}]: 13p = 8k-5n+31-(8f-5t), min p {three[0]} (>= 265),"
          f" p > n/275, min q {three[1]} (>= 13), 271p <= n-3 at all")


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 300000
    qmax = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    e1()
    e2(qmax)
    e3(nmax)
    print("ALL ENDING CHECKS PASSED")
