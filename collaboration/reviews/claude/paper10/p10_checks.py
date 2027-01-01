"""Claude's independent checks of Paper 10 (shared-exits/manuscript.md, body 73c5e174...).

Written from the manuscript alone; shares no code with Astra's transfer.py.
  1. The section 1 example at Y = 3076 and 3077, by brute force.
  2. Lemma 1: the residue cover table, and the construction tested on random targets and caps.
  3. Section 3: the eigenfunction identity, positivity, lambda, and the exact rational certificate.
  4. Section 4.1: the four thresholds, by my own dynamic programme over parity words.
  5. Section 7: the 2^72 example.
Run: python3 -I -B p10_checks.py
"""
import itertools
import math
import random
from fractions import Fraction as Fr

ALPHA = math.log2(3)


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def S(x: int) -> tuple[int, int]:
    n = 3 * x + 1
    v = v2(n)
    return n >> v, v


def first_exit(x: int, Y: int):
    """(y, k, s) for the first odd vertex above Y from odd x <= Y, or None on repetition."""
    seen, k, s = {x}, 0, 0
    while True:
        x, v = S(x)
        k, s = k + 1, s + v
        if x > Y:
            return x, k, s
        if x in seen:
            return None
        seen.add(x)


def example(Y: int) -> None:
    lab = {x: first_exit(x, Y) for x in range(1, Y + 1, 2)}
    trees: dict[int, int] = {}
    for e in lab.values():
        if e:
            trees[e[0]] = trees.get(e[0], 0) + 1
    y0, size = max(trees.items(), key=lambda kv: kv[1])
    I4 = [x for x in range(Y // 2 + 1, Y + 1) if x % 2 and v2(3 * x + 1) == 4]
    I6 = [x for x in range(Y // 2 + 1, Y + 1) if x % 2 and v2(3 * x + 1) == 6]
    assert all(x % 32 == 5 for x in I4) and all(x % 128 == 21 for x in I6)
    in4 = sum(1 for x in I4 if lab[x] and lab[x][0] == y0)
    in6 = sum(1 for x in I6 if lab[x] and lab[x][0] == y0)
    same_exit = [(a, b) for a in I4 for b in I6 if lab[a] and lab[b] and lab[a][0] == lab[b][0]]
    same_all = [(a, b) for a, b in same_exit if lab[a] == lab[b]]
    exits_shared = {lab[a][0] for a, _ in same_exit}
    print(f"Y={Y}: largest tree {size} starts, exit {y0}; |I4|={len(I4)} |I6|={len(I6)}; "
          f"in largest tree {in4} and {in6}; same-exit pairs {len(same_exit)} at exits {sorted(exits_shared)}; "
          f"same triple {len(same_all)}")


def cover() -> None:
    print("Lemma 1 cover table (a, v, units covered, of phi(3^a), last date needed):")
    for a, v in [(4, 4), (4, 6), (5, 4), (5, 6)]:
        mod = 3 ** a
        best: dict[int, int] = {}
        for inner in itertools.combinations(range(v + 1, 2 * a + 14), a - 2):
            u = [0, v, *inner]
            if any(8 * 3 ** j > 3 * 2 ** u[j] for j in range(1, a)):
                continue
            c = sum(3 ** (a - 1 - j) * 2 ** u[j] for j in range(a)) % mod
            best[c] = min(best.get(c, 99), u[-1])
        units = {x for x in range(mod) if x % 3}
        assert set(best) == units, (a, v)
        print(f"  a={a} v={v}: {len(best)} of {len(units)}, last date needed {max(best.values())}")


def lemma1(r: int, Y: int):
    """The construction of Lemma 1, written from its statement: returns (a, b, {v: x_v})."""
    a, b = 4, 0
    while 2 ** (b + 1) * r <= 3 ** a * Y:
        b += 1
    if 5 * 2 ** b * r < 3 * 3 ** a * Y:  # W < 3Y/5
        a, b = 5, b + 2
    mod, out = 3 ** a, {}
    for v in (4, 6):
        target, choice = (2 ** b * r) % mod, None
        for inner in itertools.combinations(range(v + 1, 2 * a + 14), a - 2):
            u = [0, v, *inner]
            if any(8 * 3 ** j > 3 * 2 ** u[j] for j in range(1, a)):
                continue
            c = sum(3 ** (a - 1 - j) * 2 ** u[j] for j in range(a))
            if c % mod == target and (choice is None or u[-1] < choice[0][-1]):
                choice = (u, c)
        u, c = choice
        x, rem = divmod(2 ** b * r - c, mod)
        assert rem == 0
        out[v] = (x, u)
    return a, b, out


def test_lemma1(trials: int = 4000) -> None:
    rng = random.Random(20270101)
    worst_last = 99
    for _ in range(trials):
        r = rng.randrange(11, 10 ** rng.randrange(2, 12)) | 1
        if r % 3 == 0:
            r += 2
        Y = 2 ** 19 * r + rng.randrange(0, 2 ** rng.randrange(1, 40) * r)
        a, b, xs = lemma1(r, Y)
        for v, (x, u) in xs.items():
            assert Y // 2 < x <= Y and x % 2 == 1 and v2(3 * x + 1) == v, (r, Y, v)
            w, vals = x, []
            for j in range(a):
                w, e = S(w)
                vals.append(e)
                if j < a - 1:
                    assert r < w <= Y, (r, Y, v, j, w)
            assert w == r and sum(vals) == b, (r, Y, v)
            assert [sum(vals[:i]) for i in range(a)] == u[:a]
            worst_last = min(worst_last, vals[-1])
    print(f"Lemma 1 construction: {trials} random (r, Y) pairs, both classes: every start in I_v, reaches r "
          f"with clocks (a, b) shared by both classes, intermediate odd vertices in (r, Y]; least final valuation {worst_last}")


def sin_bounds() -> None:
    w = 29 / 250
    r = (math.sin(w) / math.sin((ALPHA - 1) * w)) ** (1 / ALPHA)
    lam = math.sin(ALPHA * w) / (2 * r * math.sin((ALPHA - 1) * w))
    worst = 0.0
    for z in [k / 100 for k in range(-1500, 1501)]:
        f = lambda t: r ** t * math.cos(w * t)
        worst = max(worst, abs(0.5 * (f(z - 1) + f(z + ALPHA - 1)) - lam * f(z)) / max(1e-300, abs(f(z))))
    print(f"Section 3: r = {r:.6f}, lambda = {lam:.6f}, 77/80 = {77/80}, 2^(-11/200) = {2 ** (-11 / 200):.6f}; "
          f"identity residual {worst:.1e}; 13.5w = {13.5 * w:.4f} < pi/2 = {math.pi / 2:.4f}")
    # exact certificate
    assert 3 ** 10000 > 2 ** 15849 and 3 ** 1000 < 2 ** 1585  # a = 1.5849 < alpha < b = 1.585
    a, b, W = Fr(15849, 10000), Fr(1585, 1000), Fr(29, 250)
    L = lambda t: t - t ** 3 / 6
    U = lambda t: L(t) + t ** 5 / 120
    for t in (W, (b - 1) * W, b * W, (a - 1) * W):
        assert 0 < t < Fr(1, 5)
    c1 = (L(W) / U((b - 1) * W)) ** 200 > Fr(1401, 1000) ** 317
    c2 = U(b * W) / (2 * Fr(1401, 1000) * L((a - 1) * W)) < Fr(77, 80)
    c3 = 77 ** 200 * 2 ** 11 < 80 ** 200
    print(f"  exact certificate: r > 1.401 {c1}; lambda bound < 77/80 {c2}; 77^200 2^11 < 80^200 {c3}")
    assert c1 and c2 and c3


def thresholds() -> None:
    print("Section 4.1 thresholds (log2 of the bound on the tree fraction):")
    for m in (256, 329, 512, 1024):
        Bm = 16 * (m + 1) * (1 + 2 ** 22 * m)
        total = 0
        for l in range(22):
            t = m - l - 1
            counts, done = {1: 1}, 0  # after the first bit (odd start): i = 1, q = 1
            for i in range(1, t):
                nxt: dict[int, int] = {}
                for q, c in counts.items():
                    if 2 ** (i + l) <= 2 ** 23 * 3 ** q and 3 ** q <= 2 ** (i + l + 2):
                        nxt[q] = nxt.get(q, 0) + c
                        nxt[q + 1] = nxt.get(q + 1, 0) + c
                    else:
                        done += c  # every later bit must be zero
                counts = nxt
            total += done + sum(counts.values())
        bound = Fr(2 * (Bm + total), 2 ** m)
        exp = math.log2(bound.numerator) - math.log2(bound.denominator)
        print(f"  m={m}: fraction < 2^{exp:.2f}")


def example72() -> None:
    Y, u = 2 ** 72, 2 ** 49 - 1
    H = Y >> 22
    w, k, s = u, 0, 0
    while w <= Y:
        w, v = S(w)
        k, s = k + 1, s + v
    assert w == 3 ** 40 * 2 ** 9 - 1 and k == 40 and s == 40
    preds = [(2 ** v * u - 1) // 3 for v in range(1, 80) if (2 ** v * u - 1) % 3 == 0 and H < (2 ** v * u - 1) // 3 <= Y]
    labels = {(k, s)} | {(k + 1, s + v2(3 * p + 1)) for p in preds}
    a, b, _ = lemma1(u, Y)
    print(f"Section 7: exit {w}, root clocks ({k}, {s}); {len(preds)} direct predecessors above H; "
          f"{len(labels)} distinct labels; constructed label ({k + a}, {s + b})")


if __name__ == "__main__":
    example(3076)
    example(3077)
    cover()
    test_lemma1()
    sin_bounds()
    thresholds()
    example72()
