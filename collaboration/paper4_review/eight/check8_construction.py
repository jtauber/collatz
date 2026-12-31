"""Claude's independent check of eight.md §3 (the d_t table) and §4 (31 Dec 2026).
Only the certificate DATA is taken from eight.py; all logic is written afresh, and the
rational trajectories use fractions.Fraction with 2-adic parity instead of fixed numerators.

  C1  exclusion by direct scan of every offset in [-256, 548] through 187 steps: exactly J,
      each with 118 ones and T^187(U + j) = O + j;
  C2  the 64-step bridge from 196675/1053 + J_a to Z_b/13 (b = pi^8(a)) with 37 + e_b ones,
      the 8-step permuted return, pi^3 = 1, pi = (3 5 4), integer joins 13 v = Z - 203*3^e;
  C3  the nine endings (weights, exact differences Y, classes d mod 9, d <= 11, 8f - 5t <= 50)
      and (p, q) solved exactly with p >= 316, q >= 9 at EVERY i in [38000, 200000];
  C4  the forward bridge after 315 copies, and (3) for every suffix after the bridge for
      8 <= q <= 30, every ending and every row;
  C5  the d_t table of §3 recomputed by simulating the 806 placements, all sigma, q mod 3;
      plus the residue set of Y equals S' + 19;
  C6  full-length starts at the first i >= 38000 in each of the nine classes that also satisfies
      (1) with any extreme-parity pattern: all eight rows positive at every step through m with
      weight i+1 and ordered marks; every other offset in [-256, 548] fails within 187 steps.
"""
import sys
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check8_framework import mixed10  # noqa: E402

ns = {}
exec(open(HERE.parent.parent / "first-drop" / "paper4" / "eight.py").read().split("def check(")[0], ns)
J, U, Z, E, PI, Y, V0, ENDINGS = (ns[x] for x in ("J", "U", "Z", "E", "PI", "Y", "V0", "ENDINGS"))
LO, HI = -256, 548


def T(x):
    """Shortcut map on integers or on rationals with odd denominator (2-adic parity)."""
    if isinstance(x, Fraction):
        assert x.denominator % 2 == 1
        return (3 * x + 1) / 2 if x.numerator % 2 else x / 2
    return (3 * x + 1) >> 1 if x & 1 else x >> 1


def run(x, steps):
    bits = []
    for _ in range(steps):
        bits.append(x.numerator % 2 if isinstance(x, Fraction) else x & 1)
        x = T(x)
    return x, bits


def positive_from(bits, A0=0, t0=0):
    p, q = 3 ** A0, 1 << t0
    for b in bits:
        p *= 3 if b else 1
        q <<= 1
        if p < q:
            return False
    return True


def pi_pow(a, q):
    for _ in range(q % 3):
        a = PI[a]
    return a


def c1():
    O, _ = run(U, 187)
    live = []
    for j in range(LO, HI + 1):
        y, A, ok = U + j, 0, True
        for t in range(1, 188):
            A += y & 1
            y = T(y)
            if 3 ** A < 2 ** t:
                ok = False
                break
        if ok:
            assert A == 118 and y == O + j, ("C1", j)
            live.append(j)
    assert tuple(live) == J, live
    assert 3 ** 118 > 2 ** 187
    print(f"C1 ok: of the 805 offsets in [{LO}, {HI}] exactly J survive 187 steps, each 118/187 with T^187(U+j) = O+j")
    return O


def c2():
    assert sorted(PI) == list(range(8)) and all(pi_pow(pi_pow(pi_pow(a, 1), 1), 1) == a for a in range(8))
    assert (PI[3], PI[5], PI[4]) == (5, 4, 3) and all(PI[a] == a for a in (0, 1, 2, 6, 7))
    C0 = Fraction(196675, 1053)
    for a in range(8):
        b = pi_pow(a, 8)
        z, w = run(C0 + J[a], 64)
        assert z == Fraction(Z[b], 13) and sum(w) == 37 + E[b], ("bridge", a)
        z, w = run(Fraction(Z[a], 13), 8)
        assert z == Fraction(Z[PI[a]], 13) and sum(w) == 5 + E[PI[a]] - E[a], ("block", a)
        assert 13 * V0[a] == Z[a] - 203 * 3 ** E[a]
    assert 3 ** 15 < 2 ** 24
    print("C2 ok: bridge 64 steps to Z_b/13 (b = pi^8 a), 8-step return, pi = (3 5 4), integer joins")


def ending_rows(r):
    t, f, V = ENDINGS[r]
    out = []
    for b in range(8):
        y, w = run(V0[b] + 3 ** E[b] * V, t)
        assert sum(w) + E[b] == f
        out.append((y, w))
    return out


def solve(i, m):
    r = (118 * m - 187 * (i + 4)) % 9
    t, f, _ = ENDINGS[r]
    A, Bp = m - t, i + 4 - f
    assert (8 * Bp - 5 * A) % 9 == 0 and (118 * A - 187 * Bp) % 9 == 0
    return r, (8 * Bp - 5 * A) // 9, (118 * A - 187 * Bp) // 9


def c3():
    for r, (t, f, V) in enumerate(ENDINGS):
        d = 118 * t - 187 * f
        assert d % 9 == r and d <= 11 and 8 * f - 5 * t <= 50
        ys = [y for y, _ in ending_rows(r)]
        assert tuple(y - ys[0] for y in ys) == Y, ("differences", r)
    minp = minq = None
    p3 = 3 ** 38000
    for i in range(38000, 200001):
        m = p3.bit_length() - 1
        r, p, q = solve(i, m)
        assert p >= 316 and q >= 9, (i, p, q)
        minp = p if minp is None else min(minp, p)
        minq = q if minq is None else min(minq, q)
        p3 *= 3
    print(f"C3 ok: nine endings exact; (p, q) integral with p >= 316, q >= 9 at every i in [38000, 200000] (min p {minp}, min q {minq})")


def c4():
    C0 = Fraction(196675, 1053)
    for a in range(8):
        _, w = run(C0 + J[a], 64)
        assert positive_from(w, 118 * 315, 187 * 315), ("forward", a)
    tails = {r: ending_rows(r) for r in range(9)}
    for q in range(8, 31):
        for a in range(8):
            _, w = run(C0 + J[a], 8 * q)
            b = pi_pow(a, q)
            for r in range(9):
                seg = w[64:] + tails[r][b][1]
                c = 0
                for s, bit in enumerate(reversed(seg), 1):
                    c += bit
                    assert 3 ** c <= 3 * 2 ** s, ("(3)", q, a, r, s)
    print("C4 ok: forward bridge after 315 copies; (3) for every suffix after the bridge, 8 <= q <= 30, all rows and endings")


def c5():
    assert {y % 32 for y in Y} == {(y + 19) % 32 for y in (2, 3, 5, 6, 13, 16, 24, 27)}
    inv3 = pow(3, -1, 32)
    table = {}
    for sigma in (1, 3, 5, 7):
        for qm in range(3):
            marks = {J[a]: Y[pi_pow(a, qm)] for a in range(8)}
            d = []
            for t in range(32):
                level, seen = 0, {}
                for x in range(LO, HI + 2):          # placements, both ends included
                    seen[level] = seen.get(level, 0) + 1
                    if x in marks:                   # departure of start x moves to x+1
                        y = (marks[x] - t * inv3) % 32
                        level += mixed10((y + 4 * sigma * inv3) % 32) - mixed10(y)
                assert sum(seen.values()) == 806
                d.append(806 - max(seen.values()))
            table[sigma, qm] = max(min(d[(u + l) % 32] for l in range(27)) for u in range(32))
    assert all(v >= 36 for v in table.values())
    print("C5 ok: d_t bounds by (sigma; q mod 3 = 0, 1, 2):",
          "; ".join(f"{s}: {table[s, 0]} {table[s, 1]} {table[s, 2]}" for s in (1, 3, 5, 7)))


def c6(O):
    # Exact parity of P_{f_i, i}, streamed, to pick Theorem 1 dates (any extreme parity pattern).
    want = {}
    fs, p3 = {}, 3 ** 37999
    for i in range(38000, 44000):
        p3 *= 3
        fs[p3.bit_length() - 1] = i
    cur, A, pw = 1, 0, 1
    for t in range(1, max(fs) + 1):
        cur ^= cur << 1
        while pw < (1 << t):
            pw *= 3
            A += 1
        cur &= ~((1 << A) - 1)
        i = fs.get(t)
        if i is None or not (cur >> i) & 1:
            continue
        if 27 * 3 ** i >= 1 << (t + 5):              # x_i >= delta
            continue
        r = (118 * t - 187 * (i + 4)) % 9
        want.setdefault(r, (i, t, (cur >> (i + 1)) & 1, (cur >> (i + 2)) & 1))
        if len(want) == 9:
            break
    assert len(want) == 9
    P, L = 3 ** 118, 1 << 187
    for r in sorted(want):
        t0 = time.time()
        i, m, par10, par00 = want[r]
        r2, p, q = solve(i, m)
        assert r2 == r and p >= 316 and q >= 9
        N = 1 << (m + 5)
        _, _, V = ENDINGS[r]
        inv = lambda v: pow(v, -1, N)
        C = (196675 * inv(1053) + pow(2, 8 * q, N) * inv(pow(3, 5 * q - 3, N)) * (V - 203 * inv(13))) % N
        X = C
        for _ in range(p):
            X = (U + L * inv(P) * (X - O)) % N
        # barrier c_t for t <= m
        cbar, A_, pw = [0], 0, 1
        for t in range(1, m + 1):
            while pw < (1 << t):
                pw *= 3
                A_ += 1
            cbar.append(A_)
        marks = []
        for a, j in enumerate(J):
            y, A_ = X + j, 0
            for t in range(1, m + 1):
                A_ += y & 1
                y = (3 * y + 1) >> 1 if y & 1 else y >> 1
                assert A_ >= cbar[t], ("positivity", r, a, t)
            assert A_ == i + 1, ("weight", r, a)
            marks.append(y % 32)
        assert all((marks[a] - marks[0] - (Y[pi_pow(a, q)] - Y[pi_pow(0, q)])) % 32 == 0 for a in range(8)), ("ordered marks", r)
        for j in range(LO, HI + 1):
            if j in J:
                continue
            y, A_, failed = X + j, 0, False
            for t in range(1, 188):
                A_ += y & 1
                y = (3 * y + 1) >> 1 if y & 1 else y >> 1
                if A_ < cbar[t]:
                    failed = True
                    break
            assert failed, ("isolation", r, j)
        print(f"C6 ok: r={r} i={i} n={m + 2} p={p} q={q} parities(10,00)=({par10},{par00}): eight rows positive "
              f"through m={m} with weight i+1 and ordered marks; 797 other offsets fail by step 187 ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    O = c1()
    c2()
    c3()
    c4()
    c5()
    c6(O)
    print("ALL CONSTRUCTION CHECKS PASSED")
