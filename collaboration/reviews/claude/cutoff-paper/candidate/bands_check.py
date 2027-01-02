"""Claude's separate count for the two 'best band' columns in section 9 of first-visits.md (0739265c9e91):
for each phase E, every delay d up to floor(sqrt(t)) and every cut q, the number of starts whose first visit to
T^{-d}{y in the band : r(y) > q} falls on date t-1 or t. Written from the paper's text, not the supplement's code."""
from fractions import Fraction
from math import isqrt
import sys

T = lambda x: x // 2 if x % 2 == 0 else (3 * x + 1) // 2
for m in (int(a) for a in sys.argv[1:]):
    N, t = 2 ** m, 2 * m; Rb = (3 ** m * 2 ** int(t ** 0.25)) // 2 ** m; D = isqrt(t)
    for E in (Fraction(1), Fraction(2, 3)):
        def r(y):
            v = Fraction(2 ** m * y) / E
            while v > 1: v /= 3
            while 3 * v <= 1: v *= 3
            return v
        band = [y for y in range(1, Rb + 1) if y * 2 ** 16 > Rb]
        vals = sorted({r(y) for y in band}); rank = {v: i + 1 for i, v in enumerate(vals)}
        rk = [0] * (Rb + 1)
        for y in band: rk[y] = rank[r(y)]
        diff = [[[0] * (len(vals) + 2) for _ in (0, 1)] for _ in range(D + 1)]
        for x in range(1, N + 1):
            ranks = []; v = x
            for _ in range(t + D + 1):
                ranks.append(rk[v] if v <= Rb else 0); v = T(v)
            for d in range(D + 1):
                mx = max(ranks[d:d + t - 1]) if t > 1 else 0
                for which, i in ((0, t - 1), (1, t)):
                    if which: mx = max(mx, ranks[d + t - 1])
                    if mx < ranks[d + i]: diff[d][which][mx] += 1; diff[d][which][ranks[d + i]] -= 1
        best = (-1,)
        for d in range(D + 1):
            a = b = 0
            for cut in range(len(vals) + 1):          # cut 0 keeps the whole band; cut c keeps ranks above c
                a += diff[d][0][cut]; b += diff[d][1][cut]
                if a + b > best[0]: best = (a + b, d, cut, a, b)
        q = vals[best[2] - 1] if best[2] else "below every site"
        print(f"N = 2^{m}, E = {E}: best {best[0]} (dates {t-1}, {t}: {best[3]}, {best[4]}) at delay {best[1]}, q = {q}; {len(band)} band sites, {len(vals)} cuts, delays 0..{D}")
