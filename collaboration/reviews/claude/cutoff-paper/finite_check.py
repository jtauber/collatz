"""Finite tests for the draft "Time shifts and first visits in Collatz orbits" (body b66b0eb9e3fa) and its
appendix (edc56030dcd3). Written before reading the authors' check.py and check_shifts.py.

Every start in (4N/5, N], N = 2^m, is iterated under the shortcut map and the exact histograms are kept.
Part 1 (Theorem 1, (7), (9)): at chosen dates t
    D        the unmatched fraction between dates t and t+1
    off      1 - (mass on the cycle {1,2})              (7) says D = off up to small errors
    nonper   the overlap on values other than 1, 2      (7) says this is O(1/sqrt m)
    two      nu_t(B) - nu_{t+1}(B) for the set B of (9) (9) says two = D + o(1)
    1-G      the Gaussian profile of Theorem 1, centred at c m and at c(m + E log2(X/N))
    1-IG     the inverse Gaussian first-passage profile from height m + E log2(X/N): same limit, skewed at finite m
Also the largest value of D - off over dates t >= m, which (6) says tends to zero (the two cycle vertices balance).
Part 2 (Theorem B, appendix): D(t,q) at t = m for lags q = 1..Q beside R(L,q) = min(1, q/sqrt L + ||q log_3 2||).
Part 3 (Theorem A): the largest single-date first-visit probability to 4 times sqrt(m).
Run: python3 -I -B finite_check.py M [Q]"""
import math, sys
from fractions import Fraction

AL = math.log2(3); MU = 2 - AL; C = 2 / MU; S = AL * math.sqrt(2 / MU**3); BETA = 1 / AL
Phi = lambda u: 0.5 * math.erfc(-u / math.sqrt(2))       # erfc keeps the far lower tail, which IG needs


def IG(t, h):     # first passage below 0 of a walk from height h with drift -MU/2 and variance AL^2/4 a step (inverse Gaussian)
    if t <= 0: return 0.0
    mean, lam = 2 * h / MU, 4 * h * h / AL**2; r = math.sqrt(lam / t)
    return Phi(r * (t / mean - 1)) + math.exp(min(700, 2 * lam / mean) + math.log(max(1e-300, Phi(-r * (t / mean + 1)))))


def step(h):
    n = {}
    for x, c in h.items():
        y = (3 * x + 1) >> 1 if x & 1 else x >> 1
        n[y] = n.get(y, 0) + c
    return n


def inB(y, t, N):                       # exact: (4/5) N 3^j < 2^t y <= (6/5) N 3^j for some integer j
    v = y << t
    j = round(math.log(v / N, 3)) if v < 2**1000 * N else round((v.bit_length() - N.bit_length()) / AL)
    for jj in (j - 1, j, j + 1):
        lo, hi = (Fraction(4, 5) * N * Fraction(3) ** jj, Fraction(6, 5) * N * Fraction(3) ** jj)
        if lo < v <= hi: return True
    return False


def overlap(a, b): return sum(min(c, b.get(x, 0)) for x, c in a.items())


def run(m, Q):
    N = 2**m; lo = 4 * N // 5; n = N - lo
    shift = sum(math.log2(x / N) for x in range(lo + 1, N + 1, max(1, n // 4096))) / len(range(lo + 1, N + 1, max(1, n // 4096)))
    dates = sorted({0, m, 2 * m, 3 * m, 4 * m, int(C * m) - 10, int(C * m), int(C * m) + 10, 5 * m, 6 * m, 7 * m})
    h = dict.fromkeys(range(lo + 1, N + 1), 1)
    print(f"m = {m}: {n} starts in (4N/5, N]; c m = {C*m:.1f}, s sqrt(m) = {S*math.sqrt(m):.1f}, E log2(X/N) = {shift:.3f}")
    print("     t        D      off   nonper      two   1-G(cm)  1-G(shifted)     1-IG   distinct")
    gap, gap_at = 0.0, None
    best4, at4, lagrows = 0, None, []
    for t in range(dates[-1] + 1):
        nx = step(h)
        first4 = h.get(8, 0) + h.get(5, 0) * 0      # a first visit to 4 at date t+1 comes from 8 only (T^-1(4) = {8}); 1 is on the cycle
        if first4 > best4: best4, at4 = first4, t + 1
        if t >= m:
            g1 = (h.get(1, 0) + h.get(2, 0) - min(h.get(1, 0), nx.get(1, 0)) - min(h.get(2, 0), nx.get(2, 0))) / n
            if g1 > gap: gap, gap_at = g1, t
        if t in dates:
            ov = overlap(h, nx); per = h.get(1, 0) + h.get(2, 0)
            ovp = min(h.get(1, 0), nx.get(1, 0)) + min(h.get(2, 0), nx.get(2, 0))
            two = sum(c for y, c in h.items() if inB(y, t, N)) - sum(c for y, c in nx.items() if inB(y, t, N))
            G = Phi((t - C * m) / (S * math.sqrt(m))); G2 = Phi((t - C * (m + shift)) / (S * math.sqrt(m)))
            print(f"  {t:4d}  {1-ov/n:.5f}  {1-per/n:.5f}  {(ov-ovp)/n:.5f}  {two/n:.5f}   {1-G:.5f}   {1-G2:.5f}   {1-IG(t, m+shift):.5f}   {len(h)}")
        if t == m and Q:
            g = nx
            for q in range(1, Q + 1):
                R = min(1, q / math.sqrt(m) + abs(q * BETA - round(q * BETA)))
                lagrows.append((q, 1 - overlap(h, g) / n, R)); g = step(g)
        h = nx
    if Q:
        print(f"  lags at t = m (L = m): q, D(t,q), R(L,q), ratio")
        for q, d, R in lagrows: print(f"   {q:3d}  {d:.4f}  {R:.4f}  {d/R:.2f}")
    print(f"  largest periodic mass left unmatched at one date t >= m: {gap:.5f} at t = {gap_at}")
    print(f"  largest first-visit probability to 4 at one date: {best4/n:.5f} at t = {at4}; times sqrt(m): {best4/n*math.sqrt(m):.3f}")


run(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 0)
