"""Claude's independent check of pair.md §1 (dates) and §3 (construction), 31 Dec 2026.

Only DATA is read from Astra's files: the nine (t, f, V) endings and Y from pair.py (parsed with ast,
not executed); the up-block, bridge and return data from eight.py via my own ../eight/check8_construction.py,
whose C1 (isolation) and C2 (bridge, permutation, joins) are rerun here. Logic is written afresh.

  K1  rerun my C1 and C2 for eight.md (the shared up-block, bridge and permuted return);
  K2  the nine new endings: from v_b + 3^(e_b) V, t steps with f - e_b ones, ends at common + Y_b;
      d = 118t - 187f = r mod 9, d <= 0, 8f - 5t <= 44;
  K3  every tie 60231 <= n <= NMAX (any k): r, p, q integral with p >= 315, q >= 8; counts by sign
      of xi and by parity of k; for even k, n = floor(k gamma) - 1 exactly, gaps in {3, 13, 16},
      and the density compared with 1/gamma - 1/2;
  K4  the forward bridge after 315 copies; the new suffix bound 3^(c+1) <= 2^(s+3) for every
      suffix after the bridge, 8 <= q <= QMAX, every row and ending; period 24 / 15 ones;
  K5  full-length starts at real dates (both signs of xi in each of the nine classes): all eight
      rows positive at every step through m with weight k-1 and marks Y_(pi^q(a)) mod 32 in order;
      every other offset in [-256, 548] fails positivity within 187 steps.
Usage: python3 -B check_pair_construction.py [NMAX] [K5-dates-per-class]
"""
import ast
import math
import sys
import time
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "eight"))
import check8_construction as c8  # noqa: E402

J, U, Z, E, PI, V0, LO, HI = c8.J, c8.U, c8.Z, c8.E, c8.PI, c8.V0, c8.LO, c8.HI
run, positive_from, pi_pow = c8.run, c8.positive_from, c8.pi_pow


def pair_data():
    tree = ast.parse((HERE.parent.parent / "first-drop" / "paper4" / "pair.py").read_text())
    vals = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            if node.targets[0].id in ("ENDINGS", "Y"):
                vals[node.targets[0].id] = ast.literal_eval(node.value)
    return vals["ENDINGS"], vals["Y"]


ENDINGS, Y = pair_data()
assert Y == (0, -1, 9, 42, 36, 26, 29, 27) and len(ENDINGS) == 9


def ending_rows(r):
    t, f, V = ENDINGS[r]
    out = []
    for b in range(8):
        y, w = run(V0[b] + 3 ** E[b] * V, t)
        assert sum(w) + E[b] == f, ("ending weight", r, b)
        out.append((y, w))
    return out


def k2():
    table = []
    for r, (t, f, V) in enumerate(ENDINGS):
        d = 118 * t - 187 * f
        assert d % 9 == r and d <= 0 and 8 * f - 5 * t <= 44, ("class", r)
        ys = [y for y, _ in ending_rows(r)]
        assert tuple(y - ys[0] for y in ys) == Y, ("differences", r)
        table.append((r, t, f, 8 * f - 5 * t, d))
    print("K2 ok: nine endings, rows end at common + Y_b; (r, t, f, 8f-5t, d) =", table)


def solve(i, m):
    r = (118 * m - 187 * (i + 4)) % 9
    t, f, _ = ENDINGS[r]
    A, C = m - t, i + 4 - f
    assert (8 * C - 5 * A) % 9 == 0 and (118 * A - 187 * C) % 9 == 0
    p, q = (8 * C - 5 * A) // 9, (118 * A - 187 * C) // 9
    assert 187 * p + 8 * q == A and 118 * p + 5 * q == C
    return r, p, q


def k3(nmax):
    gamma = math.log2(3)
    ties, even_ties, picks = 0, [], {}
    minp = minq = None
    counts = {}
    k, p3 = 1, 3                                    # p3 = 3^k, k = c_n (least k with 3^k > 2^n)
    for n in range(2, nmax + 1):
        while p3.bit_length() <= n:                 # 3^k < 2^n  <=>  bitlen <= n
            p3 *= 3
            k += 1
        if n < 60231:
            continue
        if not (p3.bit_length() >= n + 2 and (3 * p3).bit_length() <= n + 3):
            continue                                # tie: 2^(n+1) < 3^k and 3^(k+1) < 2^(n+3)
        ties += 1
        i, m = k - 2, n - 2
        xi_pos = (p3 // 9).bit_length() > m         # 3^i > 2^m  <=>  xi > 0
        r, p, q = solve(i, m)
        assert p >= 315 and q >= 8, (n, p, q)
        minp = p if minp is None else min(minp, p)
        minq = q if minq is None else min(minq, q)
        key = (k % 2, xi_pos)
        counts[key] = counts.get(key, 0) + 1
        picks.setdefault((r, xi_pos), (n, k, i, m, p, q))
        if k % 2 == 0:
            assert n == p3.bit_length() - 2, ("n = floor(k gamma) - 1", n, k)
            even_ties.append(n)
    gaps = sorted({b - a for a, b in zip(even_ties, even_ties[1:])})
    assert set(gaps) <= {3, 13, 16}, gaps
    dens = len(even_ties) / (nmax - 60231 + 1)
    print(f"K3 ok: {ties} ties in [60231, {nmax}], (p, q) integral with p >= 315, q >= 8 at all (min p {minp}, min q {minq});"
          f" counts by (k mod 2, xi > 0) {dict(sorted(counts.items()))}")
    print(f"K3 ok: even-k ties: {len(even_ties)}, each n = floor(k gamma) - 1, gaps {gaps}, density {dens:.5f}"
          f" vs 1/gamma - 1/2 = {1 / gamma - 0.5:.5f}; first {even_ties[:3]}")
    return picks


def k4(qmax):
    C0 = Fraction(196675, 1053)
    for a in range(8):
        _, w = run(C0 + J[a], 64)
        assert positive_from(w, 118 * 315, 187 * 315), ("forward bridge", a)
    tails = {r: ending_rows(r) for r in range(9)}
    worst = None
    for q in range(8, qmax + 1):
        for a in range(8):
            _, w = run(C0 + J[a], 8 * q)
            b = pi_pow(a, q)
            rep = w[64:]
            for s0 in range(0, len(rep) - 24 + 1, 24):
                assert sum(rep[s0:s0 + 24]) == 15
            assert all(rep[s] == rep[s + 24] for s in range(len(rep) - 24))
            for r in range(9):
                seg = rep + tails[r][b][1]
                c, pw3, pw2 = 0, 3, 8
                for s, bit in enumerate(reversed(seg), 1):
                    if bit:
                        pw3 *= 3
                    pw2 <<= 1
                    assert pw3 <= pw2, ("suffix bound 3^(c+1) <= 2^(s+3)", q, a, r, s)
                    ratio = pw3 / pw2
                    worst = ratio if worst is None else max(worst, ratio)
    print(f"K4 ok: forward bridge after 315 copies; every post-bridge suffix has 3^(c+1) <= 2^(s+3) for 8 <= q <= {qmax},"
          f" all rows and endings (largest 3^(c+1)/2^(s+3) = {worst:.4f}); repeat part has period 24 with 15 ones")


def k5(O, picks, per_class):
    P, L = 3 ** 118, 1 << 187
    chosen = []
    for r in range(9):
        for xi_pos in (True, False)[:per_class]:
            if (r, xi_pos) in picks:
                chosen.append((r, xi_pos, picks[(r, xi_pos)]))
    for r, xi_pos, (n, k, i, m, p, q) in chosen:
        t0 = time.time()
        N = 1 << (m + 5)
        _, _, V = ENDINGS[r]
        inv = lambda v: pow(v, -1, N)
        X = (196675 * inv(1053) + pow(2, 8 * q, N) * inv(pow(3, 5 * q - 3, N)) * (V - 203 * inv(13))) % N
        for _ in range(p):
            X = (U + L * inv(P) * (X - O)) % N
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
                assert A_ >= cbar[t], ("positivity", n, a, t)
            assert A_ == k - 1, ("weight", n, a)
            marks.append(y % 32)
        assert all((marks[a] - marks[0] - (Y[pi_pow(a, q)] - Y[pi_pow(0, q)])) % 32 == 0 for a in range(8)), ("marks", n)
        for j in range(LO, HI + 1):
            if j in J:
                continue
            y, A_ = X + j, 0
            for t in range(1, 188):
                A_ += y & 1
                y = (3 * y + 1) >> 1 if y & 1 else y >> 1
                if A_ < cbar[t]:
                    break
            else:
                raise AssertionError(("isolation", n, j))
        print(f"K5 ok: r={r} xi{'>' if xi_pos else '<'}0 n={n} k={k} p={p} q={q} (q mod 3 = {q % 3}): eight rows positive through"
              f" m with weight k-1, marks {[(mk - marks[0]) % 32 for mk in marks]}; 797 others fail by 187 ({time.time() - t0:.0f} s)", flush=True)


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    per_class = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    O = c8.c1()
    c8.c2()
    k2()
    picks = k3(nmax)
    k4(40)
    if per_class:
        k5(O, picks, per_class)
    print("ALL PAIR CONSTRUCTION CHECKS PASSED")
