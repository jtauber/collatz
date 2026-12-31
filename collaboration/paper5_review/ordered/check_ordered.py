"""Claude's independent check of Astra's ordered.md (frozen copy, 31 Dec 2026).

Written from the note's statements only; it imports nothing from Astra's scripts.
Python 3.9+, standard library only.  Run:  python3 -B check_ordered.py [A|B|D|E ...]
(part C, the reachable gap intervals, is the C program gaps.c in this folder).

A  Section 2 by brute force at small sizes: the column functions F are independent
   of the suffix, every column sums to zero, F changes only at departures and
   exactly by (1), necessity when N | w, and the three-departure lemma on every
   window where its hypotheses hold.
B  Section 4 bookkeeping for N = 2 .. 2^16: greedy block sequence, running
   products, the radius recursion, L <= 31N+80, lambda_* range, suffix ratios.
D  Section 5 end to end: build actual bases from the head U by lifting, with
   random block choices, then walk every input of the window -3..15 for m steps.
E  Section 5 constants exhaustively: for every n in a range and every j allowed,
   p >= 1, q >= 0, alpha*m < u < alpha*m + j + 3, and the exponent bounds.
"""

import random
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations, product

getcontext().prec = 80
LOG2_3 = Decimal(3).ln() / Decimal(2).ln()      # log_2 3
ALPHA = 1 / LOG2_3                                # log_3 2

failures = []


def need(ok, msg):
    if not ok:
        failures.append(msg)
        print("  FAIL:", msg)


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def walk(x, steps):
    """Final state and parity word (list of bits) after `steps` steps."""
    bits = []
    for _ in range(steps):
        bits.append(x % 2)
        x = T(x)
    return x, bits


def positive(bits):
    """3^{A_i} > 2^i for every prefix length i >= 1."""
    a = 0
    for i, b in enumerate(bits, 1):
        a += b
        if 3 ** a <= 2 ** i:
            return False
    return True


def C(word):
    """The note's C(s) = sum 2^{i_nu} 3^{r-nu} (ones at i_1 < ... < i_r)."""
    ones = [i for i, b in enumerate(word) if b]
    r = len(ones)
    return sum(2 ** i * 3 ** (r - nu) for nu, i in enumerate(ones, 1))


# ----------------------------------------------------------------------------- A
def part_A(m=6, L=4, only=None, ws=(1, 2, 3, 4, 5, 6, 8)):
    print(f"== A. Section 2 identities by brute force (m={m}, L={L})")
    n = m + L
    d, M = 2 ** L, 2 ** m
    labels = {  # balanced labels on y mod 8 with least periods 2, 4, 4, 8
        "N2 parity": [1, -1, 1, -1, 1, -1, 1, -1],
        "N4 {0,1}": [1, 1, -1, -1, 1, 1, -1, -1],
        "N4 {0,3}": [1, -1, -1, 1, 1, -1, -1, 1],
        "N8 {0,1,2,4}": [1, 1, 1, -1, 1, -1, -1, -1],
    }
    # identity 2^L T^L(y) = 3^r y + C(s) on the residue with word s
    for y in range(2 ** 12):
        st, word = walk(y, L)
        need(2 ** L * st == 3 ** sum(word) * y + C(word), f"lift identity y={y}")
    # every word of length m: positivity and weight
    pre = {x: walk(x, m) for x in range(M)}
    pos_pre = {x for x, (_, w) in pre.items() if positive(w)}
    words_L = [list(t) for t in product([0, 1], repeat=L)]
    combos = 0
    lemma_windows = lemma_wins = aba = core_ok = core_n = 0
    for name, lab in labels.items():
        if only and name not in only:
            continue
        N = next(p for p in (2, 4, 8) if all(lab[i] == lab[i % p] for i in range(8)))
        Q = N * 2 ** n
        ell = [lab[i % 8] for i in range(N)]       # least period N: values mod N
        need(sum(ell) == 0, f"{name} balanced")
        # full words: survivors are inputs whose n-word is positive (cutoff assumed)
        full = []
        for x in range(Q):
            y, word = walk(x, n)
            full.append((y, word, positive(word)))
        for u in range(1, m + 1):
            for r in range(0, L + 1):
                k = u + r
                # S: weight-r suffixes admissible after EVERY positive weight-u prefix
                prefs = [w for x, (_, w) in pre.items() if x in pos_pre and sum(w) == u]
                if not prefs:
                    continue
                S = [s for s in words_L if sum(s) == r and all(positive(p + s) for p in prefs)]
                if len(S) < 2:
                    continue
                inv3k = pow(3, -k, Q)
                rho = M * inv3k % Q
                for w in ws:
                    combos += 1
                    W = w * 2 ** n
                    # f_s over residues mod Q, then cyclic window sums D_s(x)
                    def Dtable(s):
                        f = [0] * Q
                        for x in range(Q):
                            y, word, ok = full[x]
                            if ok and sum(word) == k and word[m:] == s:
                                f[x] = ell[y % N]
                        cum = [0]
                        for v in f + f * (w // N + 2):
                            cum.append(cum[-1] + v)
                        return [cum[x + W] - cum[x] for x in range(Q)]
                    D = {tuple(s): Dtable(s) for s in S}
                    if w % N == 0:  # necessity: every suffix cell is zero
                        for s in words_L:
                            if sum(s) <= k:
                                tab = Dtable(s) if tuple(s) not in D else D[tuple(s)]
                                need(all(v == 0 for v in tab), f"{name} N|w={w} suffix {s} not balanced")
                    # F_a(x) = D_s(x + (a - C(s)) rho), independent of s
                    F = {}
                    for s in S:
                        cs = C(s)
                        tab = D[tuple(s)]
                        G = [[tab[(x + (a - cs) * rho) % Q] for x in range(Q)] for a in range(d * N)]
                        if not F:
                            F = G
                        else:
                            need(G == F, f"{name} u={u} r={r} w={w}: F depends on s")
                    # columns sum to zero
                    for a in range(d):
                        for x in range(Q):
                            if sum(F[a + d * i][x] for i in range(N)) != 0:
                                need(False, f"{name} u={u} r={r} w={w}: column {a} sum at x={x}")
                    # changes only at departures, exactly as (1)
                    deps = []
                    for x in range(Q):
                        x1 = (x + 1) % Q
                        delta = [F[a][x1] - F[a][x] for a in range(d * N)]
                        p = x % M
                        is_dep = p in pos_pre and sum(pre[p][1]) == u
                        if not is_dep:
                            if any(delta):
                                need(False, f"{name}: change without departure at x={x}")
                            continue
                        y = walk(x, m)[0] % (d * N)          # mark: state after m steps mod dN
                        deps.append((x, y))
                        want = [0] * (d * N)
                        for i in range(N):
                            want[(-3 ** r * y + d * i) % (d * N)] = ell[(i + 3 ** k * w) % N] - ell[i]
                        need(delta == want, f"{name} u={u} r={r} w={w}: update (1) at x={x}")
                        need(any(want) == (w % N != 0), f"{name}: nonzero update iff N does not divide w")
                    # the three-departure lemma on every window where it applies
                    diffs = {(C(s) - C(t)) % (d * N) for s in S for t in S}
                    for j in range(len(deps)):
                        (x0, y0), (x1_, y1), (x2, y2) = deps[j], deps[(j + 1) % len(deps)], deps[(j + 2) % len(deps)]
                        colA, colB = (-3 ** r * y0) % d, (-3 ** r * y1) % d
                        if (-3 ** r * y2) % d != colA or colA == colB:
                            continue
                        aba += 1
                        if w % N:
                            # combinatorial core of the lemma, no comparability assumed: some stage has
                            # a column-A site and a column-B site with opposite strict signs
                            pv = deps[(j - 1) % len(deps)][0]
                            nx = deps[(j + 3) % len(deps)][0]
                            core = False
                            for lo in (pv + 1, x0 + 1, x1_ + 1, x2 + 1):
                                xx = lo % Q
                                A_ = [F[(colA + d * i) % (d * N)][xx] for i in range(N)]
                                B_ = [F[(colB + d * i) % (d * N)][xx] for i in range(N)]
                                if (max(A_) > 0 and min(B_) < 0) or (min(A_) < 0 and max(B_) > 0):
                                    core = True
                            core_ok += core
                            core_n += 1
                            if not core:
                                need(False, f"{name} u={u} r={r} w={w}: lemma core fails at {x0}")
                        sitesA = [(colA + d * i) % (d * N) for i in range(N)]
                        sitesB = [(colB + d * i) % (d * N) for i in range(N)]
                        if not all((b - a) % (d * N) in diffs for a in sitesA for b in sitesB):
                            continue
                        if w % N == 0:
                            continue
                        lemma_windows += 1
                        prev = deps[(j - 1) % len(deps)][0]
                        nxt = deps[(j + 3) % len(deps)][0]
                        stages = [(prev + 1, x0), (x0 + 1, x1_), (x1_ + 1, x2), (x2 + 1, nxt)]
                        won = False
                        for lo, hi in stages:
                            xx = lo % Q
                            vals = [F[a][xx] for a in range(d * N)]
                            for a in range(d * N):
                                for b in range(d * N):
                                    if vals[a] > 0 > vals[b] and (b - a) % (d * N) in diffs:
                                        won = True
                        lemma_windows_ok = won
                        lemma_wins += won
                        need(won, f"{name} u={u} r={r} w={w}: lemma window at {x0} has no win")
    print(f"  {combos} (label, u, r, w) cases; {aba} windows with marks in columns A,B,A; "
          f"all cross pairs comparable (lemma applies) on {lemma_windows}; a winning stage on {lemma_wins}")
    print(f"  lemma core (opposite signs across columns A, B in some stage, N not dividing w): {core_ok}/{core_n} windows")


# ----------------------------------------------------------------------------- B
UP = (19, 12, Fraction(3 ** 12, 2 ** 19), 3, 5)        # length, weight, slope, delta, suffix cap C
DOWN = (16, 10, Fraction(3 ** 10, 2 ** 16), Fraction(3, 2), 4)


def greedy(N):
    """Section 4: three seed ups, T0 greedy blocks, three zeros."""
    T0 = -(-8 * N // 5)
    blocks = [UP] * 3
    e3, e2 = 36, 57                                    # running product 3^e3 / 2^e2
    for _ in range(T0):
        # down iff product * b >= 1, compared exactly in log_2 with 80 digits
        x = (e3 + 10) * LOG2_3 - (e2 + 16)
        need(abs(x) > Decimal("1e-40"), f"near tie N={N}")
        if x >= 0:
            blocks.append(DOWN); e3 += 10; e2 += 16
        else:
            blocks.append(UP); e3 += 12; e2 += 19
    return T0, blocks


def part_B():
    print("== B. Section 4 bookkeeping")
    worst_suffix = Decimal(0)
    for e in range(1, 17):
        N = 2 ** e
        T0, blocks = greedy(N)
        need(blocks[3] is UP, f"first extra block up N={N}")
        logp = Decimal(0)
        lo_bound, hi_bound = Decimal(0), (Decimal(9) / 8).ln()
        lnslope = {UP: (Decimal(3 ** 12) / 2 ** 19).ln(), DOWN: (Decimal(3 ** 10) / 2 ** 16).ln()}
        boundaries = [Decimal(0)]
        for blk in blocks:
            logp += lnslope[blk]
            boundaries.append(logp)
            need(lo_bound - Decimal("1e-60") <= logp <= hi_bound + Decimal("1e-60"),
                 f"product outside [1, 9/8] N={N}")
        # radius recursion K_{t+1} = lambda K_t + delta from K = 16 after the seed
        K = 16.0
        for t, blk in enumerate(blocks[3:]):
            need(K >= 13 / float(blk[2]), f"radius {K:.3f} below 13/lambda before block {t} N={N}")
            if t >= 1:
                need(K > 16, f"radius {K:.3f} not above 16 at boundary {t} N={N}")
            K = float(blk[2]) * K + float(blk[3])
        need(K > 4 * N, f"final radius {K} <= 4N N={N}")
        v = sum(1 for b in blocks[3:] if b is DOWN)
        need(8 * v <= T0 + 3, f"down count N={N}")
        need(K >= 247 / 18 + 2.5 * T0 - 1e-6 * K, f"stated radius bound N={N}")
        Lw = sum(b[0] for b in blocks) + 3
        r = sum(b[1] for b in blocks)
        need(Lw <= 31 * N + 80, f"L={Lw} > 31N+80 N={N}")
        lam = Decimal(3 ** r) / Decimal(2 ** Lw) if Lw < 4000 else (r * LOG2_3 - Lw)
        if Lw < 4000:
            need(Decimal(1) / 8 <= lam <= Decimal(9) / 64, f"lambda_* N={N}")
        else:
            need(-3 <= lam <= (Decimal(9) / 64).ln() / Decimal(2).ln(), f"lambda_* N={N}")
        # worst suffix ratio: partial block (cap C) * whole blocks after it * 1/8
        for i, blk in enumerate(blocks):
            after = boundaries[-1] - boundaries[i + 1]
            ratio = Decimal(blk[4]) * after.exp() / 8
            worst_suffix = max(worst_suffix, ratio)
        if e in (1, 2, 4, 8, 12, 16):
            print(f"  N=2^{e}: T0={T0} down={v} L={Lw} (31N+80={31 * N + 80}) final radius {K:.1f} > 4N={4 * N}")
    need(worst_suffix < 1, "suffix ratio")
    print(f"  worst suffix ratio over all N: {float(worst_suffix):.4f} (note's bound 45/64 = {45 / 64:.4f})")


# ----------------------------------------------------------------------------- D
U = 488060929395154635847200399515
Z = 991507586719487529035848376801


def table19():
    D, P = 2 ** 19, 3 ** 12
    state, weight = [0] * D, [0] * D
    for x in range(D):
        y, a = x, 0
        for _ in range(19):
            if y & 1:
                y = (3 * y + 1) >> 1; a += 1
            else:
                y >>= 1
        state[x], weight[x] = y, a
    return state, weight


def part_D(seed=2026):
    print("== D. Section 5 end to end")
    rows = []
    for e in range(-3, 16):
        y, bits = walk(U + e, 102)
        if positive(bits):
            rows.append((e, sum(bits), y))
    need(rows == [(0, 65, Z + 9), (4, 65, Z), (12, 65, Z + 9)], f"head rows {rows}")
    print("  head: offsets", [r[0] for r in rows], "weights 65, outputs z+9, z, z+9")
    state, weight = table19()
    D19, P19 = 2 ** 19, 3 ** 12
    into, to9 = {}, {}
    totals, nines = [], []
    for g in range(2, 21):
        lst, lst9 = [], []
        for x in range(D19):
            if weight[x] != 12:
                continue
            y = x + g
            sy = state[y] if y < D19 else state[y - D19] + P19
            wy = weight[y] if y < D19 else weight[y - D19]
            if wy != 12:
                continue
            h = sy - state[x]
            if 2 <= h <= 20:
                lst.append(x)
            if h == 9:
                lst9.append(x)
        into[g], to9[g] = lst, lst9
        totals.append(len(lst)); nines.append(len(lst9))
    print("  19/12 choices staying in 2..20 per input gap:", totals)
    print("  19/12 choices returning to 9 per input gap:  ", nines)
    need(totals == [2237, 2579, 3334, 2498, 3069, 2376, 4044, 2676, 3027, 2978, 3661, 3003, 3256,
                    2724, 4771, 2812, 2915, 2134, 2400], "transition totals differ from certificate.txt")
    need(nines == [305, 478, 566, 431, 500, 541, 1115, 597, 568, 506, 514, 410, 238, 167, 178,
                   188, 137, 121, 76], "returns to 9 differ from certificate.txt")
    rng = random.Random(seed)
    bases = {}
    for (p, q) in [(1, 0), (1, 0), (2, 3), (3, 20), (10, 58), (4, 59)]:
        B, pos, A = U, 102, 65
        Ym, Yo = walk(U + 4, 102)[0], walk(U, 102)[0]
        plan = [(11, 7, (1854, 1086, 1598, 1982))] * 64 + [(19, 12, None)] * p + [(8, 5, (156, 157))] * q
        choices = []
        for bi, (s, f, opts) in enumerate(plan):
            g = Yo - Ym
            if opts is None:
                last = bi == 64 + p - 1
                opts = to9[g] if last else into[g]
            c = rng.choice(opts)
            choices.append(c)
            t = (c - Ym) * pow(3 ** A, -1, 2 ** s) % 2 ** s
            B += 2 ** pos * t; Ym += 3 ** A * t; Yo += 3 ** A * t
            Ym2, wm = walk(Ym, s); Yo2, wo = walk(Yo, s)
            need(sum(wm) == f and sum(wo) == f, "block weights")
            Ym, Yo, A, pos = Ym2, Yo2, A + f, pos + s
        m, u = pos, A
        need(m == 806 + 19 * p + 8 * q and u == 513 + 12 * p + 5 * q, "length/weight bookkeeping")
        ok_offsets, states = [], {}
        for e in range(-3, 16):
            y, bits = walk(B + e, m)
            if positive(bits) and sum(bits) == u:
                ok_offsets.append(e); states[e] = y
        need(ok_offsets == [0, 4, 12], f"p={p} q={q}: departures {ok_offsets}")
        if ok_offsets == [0, 4, 12]:
            need(states[0] == states[12] and states[0] - states[4] == 9, f"p={p} q={q}: marks")
        key = B % 2 ** m
        need((m, key) not in bases or bases[(m, key)] == choices, "two choice sequences, one base")
        bases[(m, key)] = choices
        ratio_bits = float(u * LOG2_3 - m)
        print(f"  p={p:2} q={q:2}: m={m} u={u} log2(3^u/2^m)={ratio_bits:.3f}  window departures {ok_offsets}, "
              f"marks y+9, y, y+9: {states.get(0, 0) - states.get(4, 0) == 9 and states.get(0) == states.get(12)}")
    print(f"  {len(bases)} distinct bases from {len(bases)} distinct choice sequences")


# ----------------------------------------------------------------------------- E
def part_E():
    print("== E. Section 5 constants, exhaustively")
    need(Decimal(971) / 1539 < ALPHA < Decimal(80000) / 126797, "log bounds")
    checked = 0
    worst_p, worst_q, worst_gap = None, None, None
    for e in (1, 2, 3, 4, 6, 8, 10):
        N = 2 ** e
        _, blocks = greedy(N)
        L = sum(b[0] for b in blocks) + 3
        r = sum(b[1] for b in blocks)
        lam_log2 = r * LOG2_3 - L
        for m in range(1600, 60001):
            n = m + L
            cn = int(n * ALPHA) + 1                    # n*alpha is never an integer
            am = ALPHA * m
            for j in range(0, m // 1600 + 1):
                k = cn + j
                u = k - r
                p = 8 * u - 5 * m - 74
                q = 12 * m - 19 * u + 75
                checked += 1
                if not (19 * p + 8 * q == m - 806 and 12 * p + 5 * q == u - 513):
                    need(False, "solve")
                if p < 1 or q < 0:
                    need(False, f"N={N} m={m} j={j}: p={p} q={q}")
                if not (am < u < am + j + 3):
                    need(False, f"u range N={N} m={m} j={j}")
                expo = 69 * u - 43 * m - 616
                if expo != 128 + 11 * (p - 1) + 6 + q:
                    need(False, "exponent identity")
                if m >= 19000 and 2 * expo < m:
                    need(False, f"exponent below m/2 at m={m}")
                worst_p = p if worst_p is None else min(worst_p, p)
                worst_q = q if worst_q is None else min(worst_q, q)
    print(f"  {checked:,} (N, n, j) cases: min p = {worst_p}, min q = {worst_q}")


if __name__ == "__main__":
    parts = sys.argv[1:] or ["A", "B", "D", "E"]
    for part in parts:
        {"A": part_A, "B": part_B, "D": part_D, "E": part_E,
         "A2": lambda: part_A(8, 5, only=("N2 parity",), ws=(1, 3))}[part]()
    print("ALL CHECKS PASSED" if not failures else f"{len(failures)} FAILURES")
    sys.exit(1 if failures else 0)
