"""Claude's independent check of Paper 5 §2 (the return alphabets), 31 Dec 2026. Logic written afresh.

  R1  two bits: 16 returns, t=187, f=118, J of eight.md; first is eight.md's isolated U; distinct mod 2^t;
      for every u and j: the t-step word of u+j has weight f and T^t(u+j) = T^t(u) + j; barrier (1) with d=35;
  R2  three bits: 64 returns, t=271, f=171, J of seven.md; first is seven.md's U; same tests with d=31;
  R3  the least d that each alphabet needs (so d=35 and d=31 are enough, and how much slack there is);
  R4  the lift identity used to prescribe outputs: u + 2^t z keeps the t bits and adds 3^f z, for random
      integer z and for z with odd denominator (2-adically), at every offset;
  R5  the isolation of the first copy: every other offset in the window fails positivity within t steps
      (my earlier C1 checks for eight.md and seven.md, rerun).
"""
import random
from fractions import Fraction

from p5data import TWO, THREE, c7, c8


def bits_of(x, t):
    out = []
    for _ in range(t):
        out.append(x & 1)
        x = (3 * x + 1) >> 1 if x & 1 else x >> 1
    return x, out


def barrier(bits, d, t, f):
    """3^(d f + A_l) >= 2^(d t + l) for l = 1..t."""
    p, q = 3 ** (d * f), 1 << (d * t)
    for b in bits:
        if b:
            p *= 3
        q <<= 1
        if p < q:
            return False
    return True


def least_d(bits, t, f):
    d = 0
    while not barrier(bits, d, t, f):
        d += 1
    return d


def alphabet(name, words, J, t, f, d, K, first):
    assert len(words) == K and words[0] == first, (name, "size / first word")
    assert 3 ** f > 1 << t
    assert len({u % (1 << t) for u in words}) == K, (name, "distinct mod 2^t")
    need = []
    for u in words:
        O, _ = bits_of(u, t)
        worst = 0
        for j in J:
            y, w = bits_of(u + j, t)
            assert y == O + j and sum(w) == f, (name, "exact return", u, j)
            assert barrier(w, d, t, f), (name, "barrier (1)", u, j)
            worst = max(worst, least_d(w, t, f))
        need.append(worst)
    print(f"{name} ok: {K} returns distinct mod 2^{t}, all exact at offsets {J} with weight {f}; barrier (1) holds with d={d};"
          f" least d per word: max {max(need)}, min {min(need)}, first word {need[0]}")
    return need


def lift(name, words, J, t, f, trials=6):
    rng = random.Random(5)
    for u in words[:4] + words[-2:]:
        O, _ = bits_of(u, t)
        for _ in range(trials):
            z = rng.randrange(-(1 << 300), 1 << 300)
            for j in J:
                y, w = bits_of(u + j + (z << t), t)
                y0, w0 = bits_of(u + j, t)
                assert w == w0 and y == O + j + 3 ** f * z
        # odd denominator: z = a/b, b odd; walk the rational with c8.run (exact Fractions)
        z = Fraction(rng.randrange(1, 10 ** 30), 2 * rng.randrange(1, 10 ** 6) + 1)
        for j in J[:3]:
            y, w = c8.run(u + j + z * (1 << t), t)
            _, w0 = bits_of(u + j, t)
            assert w == w0 and y == O + j + 3 ** f * z
    print(f"{name} lift ok: u + 2^t z keeps the {t} bits and adds 3^{f} z (integer and odd-denominator z)")


if __name__ == "__main__":
    alphabet("R1 two bits", TWO, c8.J, 187, 118, 35, 16, c8.U)
    alphabet("R2 three bits", THREE, c7.J, 271, 171, 31, 64, c7.U)
    lift("R4 two bits", TWO, c8.J, 187, 118)
    lift("R4 three bits", THREE, c7.J, 271, 171)
    c8.c1()
    c7.c1()
    print("R5 ok: the first copy (the original U) isolates its window in both constructions")
    print("ALL RETURN CHECKS PASSED")
