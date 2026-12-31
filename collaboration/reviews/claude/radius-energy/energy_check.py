"""Independent checks of energy.md (Claude review). Standard library only.

Run from this folder:  nice -n 10 python3 -B energy_check.py

Part 1  derive the drop labels from the multiplicative drop test at every tie n <= 70
Part 2  the four-entry tables U_w, F_w and the Gram coefficients, from the labels
Part 3  the energy identity K_w = aD + 2cA on all M in {-2..2}^4
Part 4  direct enumeration of integers at tied dates 5, 10, 13, 18: votes and
        zero-state histograms computed by walking the shortcut map; every claim of
        sections 1-2 tested at every base endpoint (dates 5, 10) or at 10000 (13)
        and 4000 (18) random ones
Part 5  random histograms: the two tests imply wins, with the stated margins,
        also after adversarial sign flips of M and re-splits of the other cell
Part 6  the stored histograms of split.txt (onebit.md section 1, independently
        replayed in OnebitReview.md) and the n = 70 example of section 3
"""
import random
from array import array
from itertools import product
from pathlib import Path

SPLIT = Path(__file__).resolve().parents[3] / "first-drop" / "onebit" / "split.txt"


def need(ok, msg):
    if not ok:
        raise SystemExit("FAIL: " + msg)


def shortcut(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def barrier(n):
    """k = c_n: least k with 3^k >= 2^n."""
    k = 0
    while 3**k < 2**n:
        k += 1
    return k


def is_tie(n):
    k = barrier(n)
    return 2 ** (n + 1) < 3**k and 3 ** (k + 1) < 2 ** (n + 3)


# ---------------------------------------------------------------- Part 1
def labels_from_drop(n, k):
    """+1 if, from count k at date n, the multiplicative factor drops below one within 3 steps."""
    out = []
    for y in range(8):
        bits, z = [], y
        for _ in range(3):
            bits.append(z & 1)
            z = shortcut(z)
        ones, drop = 0, False
        for i in range(1, 4):
            ones += bits[i - 1]
            if 3 ** (k + ones) < 2 ** (n + i):
                drop = True
        out.append(1 if drop else -1)
    return out


ties = [n for n in range(1, 71) if is_tie(n)]
LAB = labels_from_drop(ties[1], barrier(ties[1]))
for n in ties:
    need(labels_from_drop(n, barrier(n)) == LAB, f"labels differ at {n}")
need(LAB == [1, -1, 1, -1, 1, 1, -1, -1], "labels are not onebit.md's")
print("Part 1: ties through 70:", ties)
print("        drop labels from the multiplicative test, identical at every tie:", LAB)


def ell(y):
    return LAB[y % 8]


# ---------------------------------------------------------------- Part 2
def Vw(g, w):
    return [sum(ell(g * (j + d)) for d in range(w)) for j in range(8)]


def UF(g, w):
    V = Vw(g, w)
    U = [(V[j] + V[(j + 4) % 8]) // 2 for j in range(8)]
    F = [(V[j] - V[(j + 4) % 8]) // 2 for j in range(8)]
    need(all(2 * U[j] == V[j] + V[(j + 4) % 8] and 2 * F[j] == V[j] - V[(j + 4) % 8] for j in range(8)), "parity")
    return U, F


TABLE = {(1, 1): ((1, 0, 0, -1), (0, -1, 1, 0)), (1, 3): ((1, -1, 0, 0), (0, 0, 1, 1)),
         (3, 1): ((1, -1, 0, 0), (0, 0, -1, -1)), (3, 3): ((0, -1, 1, 0), (-1, -2, -2, -1))}
GRAM = {(1, 1): (2, -1), (1, 3): (2, 1), (3, 1): (2, 1), (3, 3): (10, 7)}
print("Part 2: g w  U_w  F_w  Gram(F)")
for (g, w), (u, f) in TABLE.items():
    U, F = UF(g, w)
    need(tuple(U[:4]) == u and tuple(F[:4]) == f, f"table {g},{w}")
    need(all(U[j + 4] == U[j] and F[j + 4] == -F[j] for j in range(4)), "periodicity")
    gram = [sum(F[i] * F[(i + s) % 8] for i in range(4)) for s in range(4)]
    need(gram == [GRAM[g, w][0], GRAM[g, w][1], 0, -GRAM[g, w][1]], f"gram {g},{w}")
    print(f"        {g} {w}  {U[:4]}  {F[:4]}  {gram}")
for g in (1, 3):
    U1, _ = UF(g, 1)
    U3, _ = UF(g, 3)
    need(all(U3[(j + 1) % 8] == -U1[j] for j in range(8)), "U3(j+1) = -U1(j)")
print("        U_3(j+1) = -U_1(j) for g = 1, 3: yes")


# ---------------------------------------------------------------- Part 3
def DA(M):
    D = sum(m * m for m in M)
    A = M[0] * M[1] + M[1] * M[2] + M[2] * M[3] - M[3] * M[0]
    return D, A


def Ofun(M, F):
    """O(j) = sum_i M(i) F(j - i), j = 0..7, F antiperiodic of period 4 (given on 0..7)."""
    return [sum(M[i] * F[(j - i) % 8] for i in range(4)) for j in range(8)]


def Kclaim(g, w, M):
    D, A = DA(M)
    return {(1, 1): 2 * D - 2 * A, (1, 3): 2 * D + 2 * A, (3, 1): 2 * D + 2 * A, (3, 3): 10 * D + 14 * A}[g, w]


cnt = 0
for M in product(range(-2, 3), repeat=4):
    for g, w in TABLE:
        _, F = UF(g, w)
        O = Ofun(M, F)
        need(sum(o * o for o in O[:4]) == Kclaim(g, w, M), "energy identity")
        need(all(O[j + 4] == -O[j] for j in range(4)), "O antiperiodic")
        cnt += 1
print(f"Part 3: energy identity K_w = aD + 2cA exact on {cnt} (M, g, w) cases")


# ---------------------------------------------------------------- shared test logic
def votes_from_hist(H, g, w):
    """Vote at x + jB, width wB, for j = 0..7, directly from the histogram and V_w."""
    V = Vw(g, w)
    return [sum(H[q] * V[(j - q) % 8] for q in range(8)) for j in range(8)]


def stats(H, g):
    C = [H[i] + H[i + 4] for i in range(4)]
    M = [H[i] - H[i + 4] for i in range(4)]
    U1, F1 = UF(g, 1)
    E = [sum(C[i] * U1[(j - i) % 8] for i in range(4)) for j in range(8)]
    return C, M, E


def tests(H0, H1, g):
    """Return energy-test cells, orientation-free list of (b, j, margin)."""
    S = [stats(H0, g), stats(H1, g)]
    E0, E1 = S[0][2], S[1][2]
    I = [j for j in range(4) if E0[j] * E1[j] < 0]
    energy_cells, orient = [], []
    _, F1 = UF(g, 1)
    for b in (0, 1):
        C, M, E = S[b]
        Eo = S[1 - b][2]
        K = max(Kclaim(g, 1, M), Kclaim(g, 3, M))
        if sum(E[j] ** 2 for j in I) > K:
            energy_cells.append(b)
        T = sum(abs(m) for m in M)
        for j in I:
            L = sum(abs(M[i]) * abs(F1[(j - i) % 8]) for i in range(4))
            R = L if g == 1 else 2 * T - L
            need(L <= R, "L <= R")
            if abs(E[j]) > R:
                orient.append((b, j, min(abs(E[j]) - R, abs(Eo[j]))))
    return I, energy_cells, orient


def best_win(D0, D1):
    """Largest min(|D0|,|D1|) over placements with strict disagreement, or None."""
    best = None
    for a, b in zip(D0, D1):
        if a * b < 0:
            v = min(abs(a), abs(b))
            best = v if best is None or v > best else best
    return best


def check_decomposition(H, g, Dw):
    """Votes at widths 1 and 3 equal E +- O and -E +- O as in energy.md section 1."""
    C, M, E = stats(H, g)
    for w in (1, 3):
        _, F = UF(g, w)
        O = Ofun(M, F)
        for j in range(4):
            if w == 1:
                need(Dw[1][j] == E[j] + O[j] and Dw[1][j + 4] == E[j] - O[j], "width-1 decomposition")
            else:
                need(Dw[3][(j + 1) % 8] == -E[j] + O[(j + 1) % 8], "width-3 decomposition a")
                need(Dw[3][(j + 5) % 8] == -E[j] - O[(j + 1) % 8], "width-3 decomposition b")


def check_claims(H0, H1, g, D, tally):
    """D[w] = (D0 list, D1 list) of the genuine votes at widths 1,3,5,7 for translates 0..7."""
    I, cells, orient = tests(H0, H1, g)
    for w in (1, 3, 5, 7):
        win = best_win(*D[w])
        if w in (1, 3) and win is None:
            # statement (1): failure forces |O| >= |E| for j in I and both cells
            for b, H in ((0, H0), (1, H1)):
                C, M, E = stats(H, g)
                _, F = UF(g, w)
                O = Ofun(M, F)
                for j in I:
                    need(abs(O[(j + (w - 1) // 2) % 8]) >= abs(E[j]), "statement (1)")
        if cells:
            need(win is not None, f"energy test passed but no win at width {w}")
        for b, j, margin in orient:
            need(win is not None and win >= margin, f"orientation-free margin fails at width {w}")
    tally["bases"] += 1
    tally["energy"] += bool(cells)
    tally["orient"] += bool(orient)
    tally["win13"] += all(best_win(*D[w]) is not None for w in (1, 3))


# ---------------------------------------------------------------- Part 4
def enumerate_date(n):
    k = barrier(n)
    B, Q = 2**n, 2 ** (n + 3)
    c = [barrier(i) for i in range(n + 1)]
    contrib = [array("q", bytes(8 * Q)) for _ in range(2)]
    zero = [array("q", bytes(8 * Q)) for _ in range(2)]
    for y in range(B):
        z, ones, ok, last = y, 0, True, 0
        for i in range(1, n + 1):
            last = z & 1
            ones += last
            z = shortcut(z)
            if ones < c[i]:
                ok = False
                break
        if not ok or ones != k:
            continue
        for t in range(8):  # the eight lifts y + tB; T^n grows by 3^k t
            yy = y + t * B
            state = (z + 3**k * t) % 8
            contrib[last][yy] = ell(state)
            zero[last][yy] = 1 if state == 0 else 0
    pre = []
    for b in range(2):
        for arr in (contrib[b], zero[b]):
            s = array("q", [0])
            acc = 0
            for v in arr:
                acc += v
                s.append(acc)
            for v in arr:
                acc += v
                s.append(acc)
            pre.append(s)
        del contrib[b][:], zero[b][:]
    return k, B, Q, pre


def window(pre, Q, start, length):
    start %= Q
    if length <= Q:
        return pre[start + length] - pre[start]
    return (length // Q) * pre[Q] + window(pre, Q, start, length % Q)


def part4():
    print("Part 4: direct enumeration of integers (votes and histograms by walking the map)")
    for n in (5, 10, 13, 18):
        k, B, Q, pre = enumerate_date(n)
        g = pow(3, k, 8)
        need(g == 3**k % 8, "g")
        bases = range(Q) if n <= 10 else random.Random(n).sample(range(Q), 10000 if n == 13 else 4000)
        tally = dict(bases=0, energy=0, orient=0, win13=0)
        for x in bases:
            H = [[window(pre[2 * b + 1], Q, x + i * B, B) for i in range(8)] for b in (0, 1)]
            D = {}
            for w in (1, 3, 5, 7, 9):
                D[w] = tuple([window(pre[2 * b], Q, x + j * B, w * B) for j in range(8)] for b in (0, 1))
            for b in (0, 1):
                # the vote formula of onebit.md section 1 against the direct sums
                for w in (1, 3, 5, 7):
                    need(votes_from_hist(H[b], g, w) == D[w][b], "vote formula")
                need(D[9][b] == D[1][b], "period-8 widths")
                check_decomposition(H[b], g, {1: D[1][b], 3: D[3][b]})
            for j in range(8):
                for w in (1, 3):
                    for b in (0, 1):
                        need(D[8 - w][b][(j + w) % 8] == -D[w][b][j], "complement widths")
            check_claims(H[0], H[1], g, D, tally)
        del pre
        print(f"        n={n:2d} k={k:2d} g={g} bases={tally['bases']:6d}  energy test passes {tally['energy']:6d}"
              f"  orientation-free passes {tally['orient']:6d}  genuine wins at widths 1 and 3: {tally['win13']:6d}")


# ---------------------------------------------------------------- Part 5
def part5():
    print("Part 5: random histograms, implications and adversarial completions")
    rng = random.Random(2026)
    tally = dict(bases=0, energy=0, orient=0, win13=0)
    adversarial = 0
    for trial in range(30000):
        g = rng.choice((1, 3))
        scale = rng.choice((3, 20, 1000))
        base = rng.randint(0, 5 * scale)
        H0 = [base + rng.randint(0, scale) for _ in range(8)]
        H1 = [base + rng.randint(0, scale) + rng.choice((0, 0, scale)) * (i < 4) for i in range(8)]
        if rng.random() < 0.5:
            H1 = [max(0, h - rng.randint(0, scale)) for h in H1]
        D = {w: (votes_from_hist(H0, g, w), votes_from_hist(H1, g, w)) for w in (1, 3, 5, 7)}
        check_claims(H0, H1, g, D, tally)
        _, _, orient = tests(H0, H1, g)
        for b, j, margin in (orient[:1] if adversarial < 3000 else []):
            Hb, Ho = (H0, H1) if b == 0 else (H1, H0)
            C, M, _ = stats(Hb, g)
            Co, _, _ = stats(Ho, g)
            for signs in product((-1, 1), repeat=4):
                Mb = [s * abs(m) for s, m in zip(signs, M)]
                Hb2 = [(C[i] + Mb[i]) // 2 for i in range(4)] + [(C[i] - Mb[i]) // 2 for i in range(4)]
                for _ in range(2):
                    split = [rng.randint(0, Co[i]) for i in range(4)]
                    Ho2 = split + [Co[i] - split[i] for i in range(4)]
                    pair = (Hb2, Ho2) if b == 0 else (Ho2, Hb2)
                    for w in (1, 3, 5, 7):
                        win = best_win(votes_from_hist(pair[0], g, w), votes_from_hist(pair[1], g, w))
                        need(win is not None and win >= margin, "adversarial completion")
                    adversarial += 1
    print(f"        {tally['bases']} random pairs: energy test passes {tally['energy']}, orientation-free passes"
          f" {tally['orient']}, all implications hold; {adversarial} adversarial completions keep the margin")


# ---------------------------------------------------------------- Part 6
def part6():
    print("Part 6: stored histograms of split.txt")
    energy_dates, orient_dates = set(), set()
    for row in SPLIT.read_text().splitlines():
        f = row.split()
        if not f or f[0] != "bins":
            continue
        n, k, _cut, pexp, num = map(int, f[1:6])
        vals = list(map(int, f[6:]))
        need(len(vals) == 16, "bins length")
        H0, H1 = vals[:8], vals[8:]
        g = pow(3, k, 8)
        I, cells, orient = tests(H0, H1, g)
        D = {w: (votes_from_hist(H0, g, w), votes_from_hist(H1, g, w)) for w in (1, 3, 5, 7)}
        check_claims(H0, H1, g, D, dict(bases=0, energy=0, orient=0, win13=0))
        if cells:
            energy_dates.add(n)
        if orient:
            orient_dates.add(n)
        if n == 70 and num == 0:
            _, _, E0 = stats(H0, g)
            _, M0, _ = stats(H0, g)
            _, _, E1 = stats(H1, g)
            print("        n=70 x=0: g =", g, " E_0 =", E0[:4], " E_1 =", E1[:4], " I =", I)
            lhs = sum(E0[j] ** 2 for j in I)
            K1, K3 = Kclaim(g, 1, M0), Kclaim(g, 3, M0)
            print(f"        cell 0: sum_I E_0^2 = {lhs}  K_1 = {K1}  K_3 = {K3}  max = {max(K1, K3)}")
            need(lhs == 100957767667802406 and max(K1, K3) == 75773466310709338, "n=70 energy numbers")
            _, F1 = UF(g, 1)
            T = sum(abs(m) for m in M0)
            L1 = sum(abs(M0[i]) * abs(F1[(1 - i) % 8]) for i in range(4))
            R1 = 2 * T - L1
            print(f"        cell 0, j=1: T = {T}  L_1 = {L1}  R_1 = {R1}  |E_0(1)| - R_1 = {abs(E0[1]) - R1}"
                  f"  |E_1(1)| = {abs(E1[1])}")
            need((L1, R1) == (98238903, 181808365) and abs(E0[1]) - R1 == 69409400, "n=70 orientation numbers")
            for w in (1, 3, 5, 7):
                print(f"        width {w}: best genuine min(|D0|,|D1|) at a win = {best_win(*D[w])}")
            print("        orientation-free entries (cell, j, margin):", orient)
            # adversarial completions: every sign pattern of M_0, extreme and random splits of C_1
            C0, M0, _ = stats(H0, g)
            C1, _, _ = stats(H1, g)
            rng = random.Random(70)
            splits = [[0] * 4, C1[:]] + [[rng.randint(0, c) for c in C1] for _ in range(40)]
            worst = None
            for signs in product((-1, 1), repeat=4):
                Mb = [s * abs(m) for s, m in zip(signs, M0)]
                G0 = [(C0[i] + Mb[i]) // 2 for i in range(4)] + [(C0[i] - Mb[i]) // 2 for i in range(4)]
                for sp in splits:
                    G1 = sp + [C1[i] - sp[i] for i in range(4)]
                    for w in (1, 3, 5, 7):
                        win = best_win(votes_from_hist(G0, g, w), votes_from_hist(G1, g, w))
                        need(win is not None and win >= 69409400, "n=70 adversarial margin")
                        worst = win if worst is None else min(worst, win)
            print(f"        16 sign patterns x {len(splits)} splits x 4 widths: smallest best margin {worst} >= 69409400")
    print("        energy test dates:", sorted(energy_dates), " orientation-free dates:", sorted(orient_dates))
    need(sorted(orient_dates) == [24, 37, 43, 51, 62, 70], "orientation-free dates")
    need(sorted(energy_dates) == [24, 51, 62, 70], "energy dates")


if __name__ == "__main__":
    part4()
    part5()
    part6()
    print("PASS")
