"""Claude's checks for ternary-entrances/boundary.md (body 6b8f5d82c940). Standard library only, fixed seeds.
Exact: (4) at every integer level for whole octaves, and the §6 counts at Y = 2^18 recomputed independently.
Sampling at 2^60: the correlation sqrt(r) of (1) and the success rate of the remaining-clock rule, which
tends to 1/2 + arcsin(sqrt r)/pi (3); the note claims nothing at finite caps.
Run: python3 -I -B boundary_checks.py
"""
import random
from collections import Counter, defaultdict
from math import asin, log2, pi, sqrt

ALPHA = log2(3)
MU = 2 - ALPHA


def S(x):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


def orbit(x):
    """Odd orbit to 1: list of (value, cumulative valuation) at odd dates 0, 1, ..."""
    out = [(x, 0)]
    V = 0
    while x != 1:
        x, v = S(x)
        V += v
        out.append((x, V))
    return out


def afresh(z):
    o = orbit(z)
    return len(o) - 1, o[-1][1]  # (K(z), tau(z)): the first minimum of an orbit reaching 1 is 1


def check4(L):
    """(4): K - J(H) = K(E_H) and tau - V_J = tau(E_H) at every integer level H, for every odd start in
    (2^(L-1), 2^L]; J is the first odd date at or below H (the minimum is 1, so no level is missing)."""
    n = 0
    cache = {}
    for x in range(2 ** (L - 1) + 1, 2 ** L + 1, 2):
        o = orbit(x)
        K, tau = len(o) - 1, o[-1][1]
        # walk levels: the first entry below H changes only at the running minima of the orbit
        run = []
        best = None
        for j, (z, V) in enumerate(o):
            if best is None or z < best:
                best = z
                run.append((z, j, V))
        for z, j, V in run:
            if z not in cache:
                cache[z] = afresh(z)
            assert (K - j, tau - V) == cache[z]
            n += 1
    return n


def section6(L=18):
    """At Y = 2^18, H = 2^9: constant majority, remaining-clock rule (predict long iff K(E_H) > log2 H / mu)
    and the best rule (the larger outcome count in each entry class), for K > L/mu."""
    H = 2 ** (L // 2)
    byclass = defaultdict(Counter)
    total = Counter()
    rule = 0
    for x in range(2 ** (L - 1) + 1, 2 ** L + 1, 2):
        o = orbit(x)
        K = len(o) - 1
        longd = K > L / MU
        j = next(j for j, (z, _) in enumerate(o) if z <= H)
        E = o[j][0]
        KE = K - j
        byclass[E][longd] += 1
        total[longd] += 1
        rule += (KE > (L // 2) / MU) == longd
    best = sum(max(c.values()) for c in byclass.values())
    return sum(total.values()), max(total.values()), rule, best


def large(L=60, r=0.5, n=20000, seed=9):
    """At 2^60 with H = 2^(rL): correlation of R_L(r) and G_L, and the remaining-clock rule's success."""
    rng = random.Random(seed)
    H = 2 ** int(r * L)
    Rs, Gs, ok = [], [], 0
    for _ in range(n):
        x = rng.randrange(2 ** (L - 1) + 1, 2 ** L + 1) | 1
        z, K, j = x, 0, None
        while z != 1:
            if j is None and z <= H:
                j = K
            z, _ = S(z)
            K += 1
        if j is None:
            j = K
        G = (K - L / MU) / sqrt(L)
        R = ((K - j) - log2(H) / MU) / sqrt(L)
        Rs.append(R)
        Gs.append(G)
        ok += (R > 0) == (G > 0)
    mr, mg = sum(Rs) / n, sum(Gs) / n
    cov = sum((a - mr) * (b - mg) for a, b in zip(Rs, Gs)) / n
    vr = sum((a - mr) ** 2 for a in Rs) / n
    vg = sum((b - mg) ** 2 for b in Gs) / n
    return cov / sqrt(vr * vg), sqrt(r), vr, 2 * r / MU ** 3, ok / n, 0.5 + asin(sqrt(r)) / pi


def main():
    for L in (12, 16, 18):
        print("(4) exact at every integer level, all odd starts in (2^%d, 2^%d]: %d (start, level) cases" % (L - 1, L, check4(L)))
    n, maj, rule, best = section6()
    print("§6 at Y = 2^18, H = 2^9: %d starts; constant majority %d, remaining-clock rule %d, best rule %d" % (n, maj, rule, best))
    for r in (0.25, 0.5, 0.75):
        c, pc, vr, pv, s, ps = large(r=r)
        print("at 2^60, r = %.2f: corr(R_L, G_L) = %.3f vs sqrt r = %.3f; var R_L = %.2f vs sigma^2 r = %.2f; "
              "rule success %.3f vs limit %.3f" % (r, c, pc, vr, pv, s, ps))
    print("PASS")


if __name__ == "__main__":
    main()
