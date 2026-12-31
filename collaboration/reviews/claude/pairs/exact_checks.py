"""Exact checks for pairs.md (Claude's review). Pure Python, no shared code.

A. Polynomial drift identities of §§2-3 (H4, K, XY(Y-X), H6), proved by
   exact evaluation on a grid that determines the polynomials.
B. The tail-swap identity behind (2), for an arbitrary terminal weight,
   checked as an identity of integer path counts for every terminal value.
C. The cycle-lemma bound of §4: at least u/beta positive rotations, and its
   consequence P_{t,k}/C(t,k) >= h(t,k)/(beta t) for positive bridges.

Heights are exact: a point B*gamma - C with integers B, C, gamma = log2 3.
B*gamma > C  <=>  3^B > 2^C (as rationals).
Run: python3 -B exact_checks.py
"""
from fractions import Fraction as Fr
from math import comb
import itertools


def pos(B, C):
    """B*gamma - C > 0 with gamma = log2 3, exactly."""
    return Fr(3) ** B > Fr(2) ** C


# ---------------------------------------------------------------- A
def moments(beta):
    p = 1 / (1 + beta)
    q = beta / (1 + beta)
    return p, q, [p * (-beta) ** k + q * 1 ** k for k in range(7)]


def drift(f, a, c, beta):
    p, q, _ = moments(beta)
    steps = [(-beta, p), (Fr(1), q)]
    tot = Fr(0)
    for (s, ps), (t, pt) in itertools.product(steps, steps):
        tot += ps * pt * f(a + s, c + t)
    return tot - f(a, c)


def part_a():
    betas = [Fr(k, 13) for k in range(1, 13)]  # 12 values in (0,1)
    grid = range(8)                              # 8x8 grid, degrees <= 6
    H4 = lambda a, c: a * c * (c * c - a * a)
    H6 = lambda a, c: a * c ** 5 - a ** 5 * c
    T3 = lambda X, Y: X * Y * (Y - X)
    bad = 0
    for beta in betas:
        p, q, mu = moments(beta)
        assert p + q == 1 and mu[1] == 0
        assert mu[2] == beta and mu[3] == beta * (1 - beta)
        assert mu[5] > 0 and mu[3] > 0
        K = lambda X, Y, b=beta: X * Y * (Y - X) * (X + Y - (1 - b))
        for a in grid:
            for c in grid:
                a, c = Fr(a), Fr(c)
                if drift(H4, a, c, beta) != mu[3] * (a - c):
                    bad += 1
                if drift(T3, a, c, beta) != beta * (a - c):
                    bad += 1
                if drift(K, a, c, beta) != 0:
                    bad += 1
                want6 = (10 * beta * H4(a, c) + 10 * mu[3] * a * c * (c - a)
                         + mu[5] * (a - c))
                if drift(H6, a, c, beta) != want6:
                    bad += 1
    print("A. drift identities: H4 -> mu3(a-c), XY(Y-X) -> beta(X-Y),"
          " K harmonic, H6 formula")
    print(f"   {len(betas)} rational beta x 8x8 grid, mismatches: {bad}")
    print("   (after multiplying by (1+beta)^2 each difference is a polynomial"
          " with degree <= 6 in a, <= 6 in c, <= 8 in beta; zeros on an"
          " 8 x 8 x 40 product grid force it to vanish identically)")
    # Degree in beta after clearing denominators: check more betas to be safe.
    more = [Fr(k, 29) for k in range(1, 29)]
    bad2 = 0
    for beta in more:
        p, q, mu = moments(beta)
        K = lambda X, Y, b=beta: X * Y * (Y - X) * (X + Y - (1 - b))
        for a in grid:
            for c in grid:
                a, c = Fr(a), Fr(c)
                bad2 += drift(H4, a, c, beta) != mu[3] * (a - c)
                bad2 += drift(K, a, c, beta) != 0
                want6 = (10 * beta * H4(a, c) + 10 * mu[3] * a * c * (c - a)
                         + mu[5] * (a - c))
                bad2 += drift(H6, a, c, beta) != want6
    print(f"   repeated at 28 further beta values (40 in all):"
          f" mismatches {bad2}")
    return bad + bad2


# ---------------------------------------------------------------- B
# Reversed walk: step -beta (prob p): (B,C) -> (B-1, C-1); step +1: C -> C-1.
def single_counts(B0, C0, m, first_zero):
    """Counts of paths of m steps from B0*gamma-C0.
    first_zero=True: positive at times 0..m-1 and exactly 0 at time m.
    first_zero=False: positive at times 0..m; returns dict final B -> count."""
    cur = {B0: 1}
    C = C0
    for i in range(1, m + 1):
        nxt = {}
        C -= 1
        for B, n in cur.items():
            for nb in (B - 1, B):
                if i == m and first_zero:
                    if nb == 0 and C == 0:
                        nxt[nb] = nxt.get(nb, 0) + n
                elif pos(nb, C):
                    nxt[nb] = nxt.get(nb, 0) + n
        cur = nxt
    return cur


def pair_counts(B0, C0, m):
    """Pairs X from B0*g-C0, Y from (B0+1)*g-C0 with 0<X_i<Y_i for i<=m-1,
    X_m = 0, Y_m > 0.  Returns dict final B_Y -> count."""
    cur = {(B0, B0 + 1): 1}
    C = C0
    for i in range(1, m + 1):
        C -= 1
        nxt = {}
        for (bx, by), n in cur.items():
            for nbx in (bx - 1, bx):
                for nby in (by - 1, by):
                    if i < m:
                        ok = pos(nbx, C) and nby > nbx  # gap = (nby-nbx)*g
                    else:
                        ok = (nbx == 0 and C == 0) and pos(nby, C)
                    if ok:
                        nxt[(nbx, nby)] = nxt.get((nbx, nby), 0) + n
        cur = nxt
    out = {}
    for (bx, by), n in cur.items():
        out[by] = out.get(by, 0) + n
    return out


def positive_words(M):
    """P[m][b]: words of length m, weight b, all nonempty prefixes with
    3^(ones) > 2^(length)."""
    P = [{0: 1}]
    for m in range(1, M + 1):
        row = {}
        for b in range(0, m + 1):
            if not pos(b, m):
                continue
            v = P[m - 1].get(b - 1, 0) + P[m - 1].get(b, 0)
            if v:
                row[b] = v
        P.append(row)
    return P


def part_b(Mmax=22):
    P = positive_words(Mmax)
    checked = fails = 0
    rev_fail = 0
    nonzero = 0
    for m in range(1, Mmax + 1):
        for b in range(1, m + 1):
            if not pos(b, m):
                continue
            # x = b*g - m ; X from x, Y from x+g = (b+1)*g - m
            fx = single_counts(b, m, m, True).get(0, 0)
            fy = single_counts(b + 1, m, m, True).get(0, 0)
            # reversal: first-zero count equals P_{m,b}
            if fx != P[m].get(b, 0) or fy != P[m].get(b + 1, 0):
                rev_fail += 1
            sx = single_counts(b, m, m, False)        # X survives, ends B
            sy = single_counts(b + 1, m, m, False)    # Y survives, ends B
            pc = pair_counts(b, m, m)
            # Terminal value v = B*g - 0 (C=0 at time m).  Weight of a pair
            # depends only on the terminal B (see review), so integer counts.
            keys = set(sx) | set(sy) | set(pc)
            for B in keys:
                lhs = fx * sy.get(B, 0) - fy * sx.get(B, 0)
                rhs = pc.get(B, 0)
                checked += 1
                if lhs != rhs:
                    fails += 1
                if rhs:
                    nonzero += 1
    print(f"B. tail swap: every m <= {Mmax}, every b with h(m,b) > 0,"
          f" every terminal value")
    print(f"   reversal (first-zero count = P_m,b) failures: {rev_fail}")
    print(f"   identity count1(v) - count2(v) = count3(v):"
          f" {checked} cases, {nonzero} with count3 > 0, failures {fails}")
    return fails + rev_fail


# ---------------------------------------------------------------- C
import math
BETA = math.log2(3) - 1


def part_c(tmax=14, tbig=400):
    # (i) exhaustive cycle lemma for small t
    worst = None
    cases = 0
    for t in range(1, tmax + 1):
        for k in range(0, t + 1):
            if not pos(k, t):      # u = k*g - t must be > 0
                continue
            u = k * (BETA + 1) - t
            for ones in itertools.combinations(range(t), k):
                w = [0] * t
                for i in ones:
                    w[i] = 1
                # partial sums exactly: (#ones)*g - length; positive iff pos
                good = 0
                for s in range(t):
                    ok = True
                    A = 0
                    for i in range(1, t + 1):
                        A += w[(s + i - 1) % t]
                        if not pos(A, i):
                            ok = False
                            break
                    good += ok
                cases += 1
                ratio = good / (u / BETA)
                if worst is None or ratio < worst[0]:
                    worst = (ratio, t, k, good, u / BETA)
    print(f"C. cycle lemma, all words with t <= {tmax} and u > 0:"
          f" {cases} words")
    print(f"   min over words of (#positive rotation indices)/(u/beta) ="
          f" {worst[0]:.6f} at t={worst[1]}, k={worst[2]}"
          f" (count {worst[3]}, u/beta = {worst[4]:.6f})")
    # (ii) positive-bridge fraction P_{t,k}/C(t,k) >= h/(beta t), exact counts
    P = positive_words(tbig)
    worst2 = None
    n2 = 0
    for t in range(1, tbig + 1):
        for k, cnt in P[t].items():
            h = k * (BETA + 1) - t
            r = (cnt / comb(t, k)) / (h / (BETA * t))
            n2 += 1
            if worst2 is None or r < worst2[0]:
                worst2 = (r, t, k)
    print(f"   positive-bridge fraction / (h/(beta t)) over all t <= {tbig},"
          f" {n2} (t,k): min {worst2[0]:.6f} at t={worst2[1]}, k={worst2[2]}")
    return worst[0] >= 1 - 1e-12 and worst2[0] >= 1 - 1e-12


if __name__ == "__main__":
    a = part_a()
    b = part_b()
    c = part_c()
    print()
    print("SUMMARY: A mismatches", a, "| B failures", b,
          "| C bound holds", c)
