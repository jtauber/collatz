"""Brute-force checks of the relaxed mark model of controls.md at small ties.

Written for the second review; shares no code with controls.py.
Every vote is computed by summing labels over all endpoints mod Q = 2^(n+3).
Run: python3 -B model_check.py
"""
import random

random.seed(20261231)
ELL = [1, -1, 1, -1, 1, 1, -1, -1]


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def cc(i):
    a = 0
    while 3 ** a < 2 ** i:
        a += 1
    return a


def walk(x, steps):
    bits = []
    for _ in range(steps):
        bits.append(x % 2)
        x = T(x)
    return bits, x


def votes_from_contrib(contrib, Q, width):
    """D(x) = sum_{x'=x}^{x+width-1} contrib[x' mod Q] for all x mod Q."""
    pre = [0] * (Q + width + 1)
    for i in range(Q + width):
        pre[i + 1] = pre[i] + contrib[i % Q]
    return [pre[x + width] - pre[x] for x in range(Q)]


def setup(n, L):
    k = cc(n)
    m = n - L
    d, M, B, Q = 2 ** L, 2 ** m, 2 ** n, 2 ** (n + 3)
    c = [cc(i) for i in range(n + 1)]
    return k, m, d, M, B, Q, c


def actual_contrib(n, k, Q, c):
    """Direct: walk every residue mod Q for n steps (parities and state mod 8)."""
    con = [[0] * Q, [0] * Q]
    for x in range(Q):
        bits, y = walk(x, n)
        A = 0
        good = True
        for j in range(n):
            A += bits[j]
            if A < c[j + 1]:
                good = False
                break
        if good and A == k:
            con[bits[-1]][x] = ELL[y % 8]
    return con


def prefixes(m, M, d, c):
    """List of (z, u, y) for positive length-m prefixes; y = T^m(z) mod 8d."""
    out = []
    for z in range(M):
        bits, y = walk(z, m)
        A = 0
        good = True
        for j in range(m):
            A += bits[j]
            if A < c[j + 1]:
                good = False
                break
        if good:
            out.append((z, A, y % (8 * d)))
    return out


def read(mark, u, L, m, k, c):
    """Suffix bits, eligibility and state mod 8 read from a mark mod 8d."""
    bits, y = walk(mark, L)
    A = u
    for r in range(L):
        A += bits[r]
        if A < c[m + r + 1]:
            return bits, False, y % 8
    return bits, A == k, y % 8


def model_contrib(pref, marks, n, L, k, m, d, M, Q, c):
    con = [[0] * Q, [0] * Q]
    for (z, u, _), y in zip(pref, marks):
        for t in range(8 * d):
            mk = (y + pow(3, u) * t) % (8 * d)
            bits, elig, st = read(mk, u, L, m, k, c)
            if elig:
                con[bits[-1]][z + t * M] = ELL[st]
    return con


def all_votes(con, Q, B):
    return {(b, w): votes_from_contrib(con[b], Q, w * B) for b in (0, 1) for w in (1, 3, 5, 7, 9)}


def P(s):
    cnt = {0: 1}
    for j in range(1, s + 1):
        new = {}
        for a, v in cnt.items():
            for b in (0, 1):
                if a + b >= cc(j):
                    new[a + b] = new.get(a + b, 0) + v
        cnt = new
    return cnt


def check(cond, name):
    if not cond:
        raise SystemExit("FAIL: " + name)


def run(n, L, nrand):
    k, m, d, M, B, Q, c = setup(n, L)
    stride = max(1, Q // (1 << 16)) | 1  # odd stride: sample endpoints of every residue class
    g = pow(3, k, 8)
    ginv = pow(g, -1, 8)
    p = P(n - 1)
    pops = (p.get(k, 0), p.get(k - 1, 0))
    pref = prefixes(m, M, d, c)
    true_marks = [y for (_, _, y) in pref]
    # 1. the mark model with true marks reproduces the direct walk
    act = actual_contrib(n, k, Q, c)
    mod = model_contrib(pref, true_marks, n, L, k, m, d, M, Q, c)
    check(act == mod, "mark model = direct walk n=%d L=%d" % (n, L))
    # translation law: T^m(z + tM) = T^m(z) + 3^u t mod 8d (spot check on integers)
    for (z, u, y) in pref[:50]:
        for t in range(8 * d):
            _, yy = walk(z + t * M, m)
            check(yy % (8 * d) == (y + pow(3, u) * t) % (8 * d), "translation law")
    stats = {"strict_win_true": None}
    Vtrue = all_votes(act, Q, B)
    stats["strict_win_true"] = {w: any(Vtrue[0, w][x] * Vtrue[1, w][x] < 0 for x in range(Q)) for w in (1, 3)}

    assignments = [true_marks] + [
        [(y + 2 * d * random.randrange(4)) % (8 * d) for y in true_marks] for _ in range(nrand)]
    win_counts = []
    for ai, marks in enumerate(assignments):
        con = model_contrib(pref, marks, n, L, k, m, d, M, Q, c)
        # parity words through n+1 unchanged at every input: suffix bits and b_n
        for (z, u, y0), y1 in zip(pref, marks):
            check((y1 - y0) % (2 * d) == 0, "low mark kept")
            for t in range(8 * d):
                a0 = (y0 + pow(3, u) * t) % (8 * d)
                a1 = (y1 + pow(3, u) * t) % (8 * d)
                b0, s0 = walk(a0, L)
                b1, s1 = walk(a1, L)
                check(b0 == b1 and s0 % 2 == s1 % 2, "parities through n+1")
        V = all_votes(con, Q, B)
        for b in (0, 1):
            for w in (1, 3, 5, 7):
                D = V[b, w]
                check(all((Dx - w * pops[b]) % 2 == 0 for Dx in D), "vote parity")
                check(sum(D) == 0, "mean zero")
            D1 = V[b, 1]
            # column sums: the 8 translates by B
            check(all(sum(D1[(x + i * B) % Q] for i in range(8)) == 0 for x in range(0, Q, max(1, Q // 4096))),
                  "column sums zero")
            # complementation and period 8
            check(all(V[b, 5][x] == -V[b, 3][(x + 5 * B) % Q] for x in range(Q)), "w=5 complement")
            check(all(V[b, 7][x] == -V[b, 1][(x + 7 * B) % Q] for x in range(Q)), "w=7 complement")
            check(V[b, 9] == V[b, 1], "w+8 periodic")
            # width three is the sum of width one at x, x+B, x+2B
            check(all(V[b, 3][x] == D1[x] + D1[(x + B) % Q] + D1[(x + 2 * B) % Q] for x in range(Q)),
                  "width three decomposition")
        # one step moves at most one vote, by at most two
        for w in (1, 3):
            for x in range(Q):
                d0 = V[0, w][(x + 1) % Q] - V[0, w][x]
                d1 = V[1, w][(x + 1) % Q] - V[1, w][x]
                check(abs(d0) <= 2 and abs(d1) <= 2 and (d0 == 0 or d1 == 0), "single-vote steps")
        # departure formula: at endpoint tM+z, t=c+di, change = Delta^w_{i+j}
        zmap = {z: (u, y) for (z, u, _), y in zip(pref, marks)}
        for w in (1, 3):
            vw = [sum(ELL[(g * (i + a)) % 8] for a in range(w)) for i in range(8)]
            Dl = [vw[(i + 1) % 8] - vw[i] for i in range(8)]
            for x in range(0, Q, stride):
                t, z = divmod(x, M)
                col, i = t % d, t // d
                exp = [0, 0]
                if z in zmap:
                    u, y = zmap[z]
                    bits, elig, st = read((y + pow(3, u) * col) % (8 * d), u, L, m, k, c)
                    if elig:
                        j = (ginv * st) % 8
                        exp[bits[-1]] = Dl[(i + j) % 8]
                        # state at translate c+di is g(j+i)
                        _, _, st_i = read((y + pow(3, u) * t) % (8 * d), u, L, m, k, c)
                        check(st_i == (g * (j + i)) % 8, "affine lift law")
                        # rotation by y -> y + 2da shifts j by 2a 3^{-u}
                        for a in range(4):
                            _, _, st_a = read((y + 2 * d * a + pow(3, u) * col) % (8 * d), u, L, m, k, c)
                            check((ginv * st_a - j - 2 * a * pow(3, -u, 8)) % 8 == 0, "rotation")
                for b in (0, 1):
                    check(V[b, w][(x + 1) % Q] - V[b, w][x] == exp[b], "departure formula")
        wins = {w: sum(1 for x in range(Q) if V[0, w][x] * V[1, w][x] < 0) for w in (1, 3)}
        win_counts.append(wins)
        if pops[0] % 2 == 1 and pops[1] % 2 == 1:
            check(all(wins[w] > 0 for w in (1, 3)), "both odd forces a strict win")
            check(all(Dx != 0 for b in (0, 1) for w in (1, 3) for Dx in V[b, w]), "odd votes nonzero")
    # 2. swap test: two prefixes, same weight and low mark; only endpoints strictly
    #    between the two departures change, by Delta(y2)-Delta(y1) at each translate.
    groups = {}
    for idx, (z, u, y) in enumerate(pref):
        groups.setdefault((u, y % (2 * d)), []).append(idx)
    nswap = 0
    base = model_contrib(pref, true_marks, n, L, k, m, d, M, Q, c)
    Vb = all_votes(base, Q, B)
    for key, idxs in sorted(groups.items()):
        cand = [(i1, i2) for i1 in idxs for i2 in idxs if pref[i1][0] < pref[i2][0]
                and true_marks[i1] != true_marks[i2]]
        if not cand:
            continue
        i1, i2 = random.choice(cand)
        marks = list(true_marks)
        marks[i1], marks[i2] = marks[i2], marks[i1]
        Vs = all_votes(model_contrib(pref, marks, n, L, k, m, d, M, Q, c), Q, B)
        z1, z2 = pref[i1][0], pref[i2][0]
        u = key[0]
        for w in (1, 3):
            vw = [sum(ELL[(g * (i + a)) % 8] for a in range(w)) for i in range(8)]
            Dl = [vw[(i + 1) % 8] - vw[i] for i in range(8)]

            def dep(y, t):
                col, i = t % d, t // d
                bits, elig, st = read((y + pow(3, u) * col) % (8 * d), u, L, m, k, c)
                out = [0, 0]
                if elig:
                    out[bits[-1]] = Dl[(i + (ginv * st) % 8) % 8]
                return out
            for x in range(Q):
                t, z = divmod(x, M)
                diff = [Vs[b, w][x] - Vb[b, w][x] for b in (0, 1)]
                if z1 < z <= z2:
                    # p1 (departing first, at z1) now carries y2 and p2 carries y1:
                    # change = Delta_t(y2) - Delta_t(y1), on one bit only
                    e1, e2 = dep(true_marks[i1], t), dep(true_marks[i2], t)
                    exp = [e2[b] - e1[b] for b in (0, 1)]
                else:
                    exp = [0, 0]
                check(diff == exp, "swap effect")
        nswap += 1
        if nswap >= (6 if Q <= 1 << 16 else 1):
            break
    return dict(n=n, L=L, k=k, g=g, pops=pops, prefixes=len(pref), assignments=len(assignments),
                true_strict_win=stats["strict_win_true"], wins_first=win_counts[0],
                min_wins=[min(wc[w] for wc in win_counts) for w in (1, 3)], swaps=nswap)


if __name__ == "__main__":
    for n, L, r in ((5, 1, 6), (10, 1, 6), (10, 2, 6), (10, 3, 4), (13, 1, 4), (13, 2, 4),
                    (13, 3, 3), (18, 1, 2), (18, 2, 2)):
        print(run(n, L, r), flush=True)
    print("PASS")
