"""Claude's independent check of seven.md §§3-4 (31 Dec 2026). Takes only the certificate DATA from
the note (U, J, Z, E, PI, Y, the 13 endings); all logic is written afresh.

  C1  the up block: (5) at the seven offsets, and exclusion by a direct scan of every U+j,
      -W <= j <= 204+W, through 271 steps (no residue-tree shortcut);
  C2  the bridge (104 steps from 2649/13 + J_i), the 8-step return, pi^3 = 1, integer joins;
  C3  the 13 endings: weights, exact differences Y, residues mod 13, and (6) solvable with
      p >= 265, q >= 13 at EVERY tied n in [72300, 200000] (exact integer tests, no gamma bounds);
  C4  positivity of the whole word, from first principles: forward through the bridge with
      265 copies, and every terminal segment after the bridge for 13 <= q <= 30;
  C5  the alternating-path hypothesis from (3) and the marks, for sigma = 1, 3, 5 and 7, plus
      a control (random 7-mark sets often fail it);
  C6  full-length integer starts built by the explicit backward recursion of §4.1-4.2 at the
      first tied date of each class (lower/upper phase, k odd/even), walked through n-3 steps.
"""
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_framework import components_ok, label  # noqa: E402

DATA = Path(__file__).resolve().parent.parent / "first-drop" / "paper4" / "seven.py"
ns = {}
src = open(DATA).read()
exec(src.split("def check(")[0], ns)          # data block only: constants and ENDINGS
J, U, Z, E, PI, Y, W, ENDINGS = (ns[x] for x in ("J", "U", "Z", "E", "PI", "Y", "WIDTH", "ENDINGS"))


def walk(num, t, den=1):
    bits = []
    for _ in range(t):
        b = num % 2
        bits.append(b)
        num = (3 * num + den) // 2 if b else num // 2
    return num, bits


def positive_prefix(bits, start_ones=0, start_len=0):
    """3^(start_ones + A_t) > 2^(start_len + t) for every t (exact)."""
    p, q = 3 ** start_ones, 1 << start_len
    for b in bits:
        p *= 3 if b else 1
        q <<= 1
        if p <= q:
            return False
    return True


def c1():
    t0 = time.time()
    O, _ = walk(U, 271)
    for j in J:
        z, w = walk(U + j, 271)
        assert z == O + j and sum(w) == 171 and positive_prefix(w), ("C1 return", j)
    live = []
    for j in range(-W, J[-1] + W + 1):
        y, p, q, ok = U + j, 1, 1, True
        for _ in range(271):
            if y % 2:
                p *= 3
                y = (3 * y + 1) >> 1
            else:
                y >>= 1
            q <<= 1
            if p <= q:
                ok = False
                break
        if ok:
            live.append(j)
    assert tuple(live) == J, ("C1 exclusion", live[:20])
    print(f"C1 ok: seven returns 271/171; direct scan of {J[-1] + 2 * W + 1} offsets finds exactly J ({time.time() - t0:.0f} s)")
    return O


def c2():
    for i in range(7):
        assert PI[PI[PI[i]]] == i
        z, w = walk(2649 + 13 * J[i], 104, 13)
        assert z == Z[PI[i]] and sum(w) == 62 + E[PI[i]], ("C2 bridge", i)
        z, w = walk(Z[i], 8, 13)
        assert z == Z[PI[i]] and sum(w) == 5 + E[PI[i]] - E[i], ("C2 block", i)
        assert (Z[i] - 179 * 3 ** E[i]) % 13 == 0
    assert 3 ** 15 < 2 ** 24 and 3 ** 171 > 2 ** 271
    print("C2 ok: bridge, 8-step return with pi^3 = 1, integer joins")


def ends_for(r):
    t, f, v = ENDINGS[r]
    out = []
    for i in range(7):
        y, w = walk((Z[i] - 179 * 3 ** E[i]) // 13 + 3 ** E[i] * v, t)
        assert sum(w) + E[i] == f, ("C3 weight", r, i)
        out.append((y, w))
    return out


def c3():
    for r, (t, f, v) in enumerate(ENDINGS):
        assert (171 * t - 271 * f) % 13 == r
        ys = [y for y, _ in ends_for(r)]
        assert tuple(y - ys[1] for y in ys) == tuple(Y), ("C3 differences", r)
    # (6) at every tied n in a long range, by exact integer tests.
    minp = minq = None
    # Incremental exact computation of c_n and the tie test.
    n, k, p3 = 72300, None, None
    k = (72300 * 971) // 1539            # below c_n
    p3 = 3 ** k
    while p3 < (1 << n):
        p3 *= 3
        k += 1
    ties = 0
    while n <= 200000:
        while p3 < (1 << n):
            p3 *= 3
            k += 1
        if p3 > (1 << (n + 1)) and 3 * p3 < (1 << (n + 3)):
            ties += 1
            r = (171 * (n - 3) - 271 * (k + 2)) % 13
            t, f, _ = ENDINGS[r]
            A, Eq = n - 3 - t, k + 2 - f
            assert (8 * Eq - 5 * A) % 13 == 0 and (171 * A - 271 * Eq) % 13 == 0, ("C3 integrality", n)
            p, q = (8 * Eq - 5 * A) // 13, (171 * A - 271 * Eq) // 13
            assert p >= 265 and q >= 13, ("C3 counts", n, p, q)
            minp = p if minp is None else min(minp, p)
            minq = q if minq is None else min(minq, q)
        n += 1
    print(f"C3 ok: 13 endings; (6) solvable with p >= 265, q >= 13 at all {ties} tied n in [72300, 200000] (min p {minp}, min q {minq})")


def c4():
    for i in range(7):
        _, w = walk(2649 + 13 * J[i], 104, 13)
        assert positive_prefix(w, 171 * 265, 271 * 265), ("C4 forward bridge", i)
    worst = None
    for r in range(13):
        ends = ends_for(r)
        for q in range(13, 31):
            for i in range(7):
                z, w = walk(2649 + 13 * J[i], 8 * q, 13)
                a = i
                for _ in range(q - 12):
                    a = PI[a]
                assert z == Z[a]
                _, tail = walk((z - 179 * 3 ** E[a]) // 13 + 3 ** E[a] * ENDINGS[r][2], ENDINGS[r][0])
                assert tail == ends[a][1]
                seg = w[104:] + tail
                # every terminal segment: 3^(c+1) < 2^(b+4)
                c = 0
                for b, bit in enumerate(reversed(seg), 1):
                    c += bit
                    assert 3 ** (c + 1) < 2 ** (b + 4), ("C4 terminal", r, q, i, b)
    print("C4 ok: forward bridge after 265 copies; every terminal segment after the bridge for 13 <= q <= 30, all 13 endings")


def deltas(marks, sigma):
    d = [0] * 64
    for y in marks:
        for j in range(8):
            d[(8 * j - 3 * y) % 64] += label((j + sigma) % 8) - label(j)
    return d


def c5():
    res = {s: components_ok(deltas(Y, s)) for s in (1, 3, 5, 7)}
    assert all(res.values()), ("C5", res)
    rnd = random.Random(1)
    fails = sum(not components_ok(deltas(rnd.sample(range(64), 7), rnd.choice((1, 3, 5, 7))))
                for _ in range(2000))
    print(f"C5 ok: hypothesis holds for sigma 1, 3, 5, 7; control: {fails}/2000 random 7-mark sets fail it")


def build(n, O):
    k = 0
    p3 = 1
    k = (n * 971) // 1539
    p3 = 3 ** k
    while p3 <= (1 << n):
        p3 *= 3
        k += 1
    assert p3 > (1 << (n + 1)) and 3 * p3 < (1 << (n + 3)), "not tied"
    phase = "lower" if 4 * p3 < 9 * (1 << n) else "upper"
    r = (171 * (n - 3) - 271 * (k + 2)) % 13
    t, f, V = ENDINGS[r]
    A, Eq = n - 3 - t, k + 2 - f
    p, q = (8 * Eq - 5 * A) // 13, (171 * A - 271 * Eq) // 13
    N = 1 << (n + 3)
    inv = lambda a: pow(a, -1, N)
    C = (2649 * inv(13) + (1 << (8 * q)) * inv(3 ** (5 * q - 3)) * (V - 179 * inv(13))) % N
    X = C
    step_up = ((1 << 271) * inv(3 ** 171)) % N
    for _ in range(p):
        X = (U + step_up * (X - O)) % N
    assert (X - U) % (1 << 271) == 0
    m = n - 3
    marks = []
    for j in J:
        y, P, Q2, A_ = X + j, 1, 1, 0
        for _ in range(m):
            if y & 1:
                y = (3 * y + 1) >> 1
                P *= 3
                A_ += 1
            else:
                y >>= 1
            Q2 <<= 1
            assert P > Q2, ("C6 positivity", n, j)
        assert A_ == k - 1, ("C6 weight", n, j, A_, k - 1)
        marks.append(y % 64)
    assert any(sorted((x + c) % 64 for x in marks) == sorted(Y) for c in range(64)), ("C6 marks", marks)
    print(f"C6 ok: n={n} k={k} ({phase} phase, k {'odd' if k % 2 else 'even'}) r={r} p={p} q={q}: seven starts positive through n-3, weight k-1, marks a translate of (2)")


def c6(O):
    """The first tied date n >= 72300 in each of the four classes (lower/upper phase, k odd/even)."""
    found = {}
    n = 72300
    while len(found) < 4:
        k = (n * 971) // 1539
        p3 = 3 ** k
        while p3 <= (1 << n):
            p3 *= 3
            k += 1
        if p3 > (1 << (n + 1)) and 3 * p3 < (1 << (n + 3)):
            key = ("lower" if 4 * p3 < 9 * (1 << n) else "upper", k % 2)
            if key not in found:
                found[key] = n
                build(n, O)
        n += 1


if __name__ == "__main__":
    O = c1()
    c2()
    c3()
    c4()
    c5()
    c6(O)
    print("ALL CONSTRUCTION CHECKS PASSED")
