"""Claude's separate check of the finite statements in cutoff-paper/candidate/first-visits.md (0739265c9e91).
Written from the text of the paper, without reading the supplement's programs."""
from fractions import Fraction
from math import erf, exp, log, log2, pi, sqrt

al = log2(3); mu = 2 - al; c = 2 / mu; ga = mu / al
K = lambda Q: mu * log(2) / (sqrt(2 * pi) * (1 - 2 ** -Q)) if Q else mu * log(2) / sqrt(2 * pi)
print("K: tau %.9f  J %.9f  tau+J %.9f  pair %.9f" % (K(al), K(1), K(al + 1), K(None)))
p0 = 1.5 * log(2)
print("one date: mu*p(0)*phi(0) = %.9f; two dates: max p(z)+p(z-1) over p(0) = %.6f (5/3 = %.6f)" % (
    mu * p0 / sqrt(2 * pi), max(2 ** z + 2 ** ((z - 1 + al) if z - 1 <= -al else (z - 1)) for z in [-al + i * al / 200000 for i in range(1, 200001)]), 5 / 3))

F = lambda d: erf(sqrt(d)) - 2 * sqrt(d / pi) * exp(-d) if d > 0 else 0.0
c1 = 4 * sqrt(2) / (3 * mu * log(2))
def G(Q, x):
    area = lambda d: c1 * (d ** 1.5 - (max(d - Q * log(2), 0.0) ** 1.5 if Q else 0.0))
    lo, hi = 0.0, 60.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if area(mid) < x else (lo, mid)
    d = (lo + hi) / 2
    return F(d) if not Q else (F(d) - 2 ** -Q * F(d - Q * log(2))) / (1 - 2 ** -Q)
print("list of sqrt(L) guesses: pair %.4f  odd count %.4f  shortcut date %.4f" % (G(None, 1), G(1, 1), G(al, 1)))
print("small lists: G_Q(x)/x at x = 1e-6:", ["%.6f" % (G(Q, 1e-6) / 1e-6) for Q in (al, 1, al + 1, None)])

# the circular gap for b = 8 and the lower cut of the arc in (21)
pts = sorted((-j) % al for j in range(8)); gaps = [b - a for a, b in zip(pts, pts[1:] + [pts[0] + al])]
print("largest gap for b = 8: %.6f = log2(32/27) = %.6f; 2^(-4 gap) = %.9f; 531441/1048576 = %.9f" % (max(gaps), log2(32 / 27), 2 ** (-4 * max(gaps)), 531441 / 1048576))

T = lambda x: x // 2 if x % 2 == 0 else (3 * x + 1) // 2
def r23(y, m):  # the folded phase at E = 2/3: 3 * 2^m * y / 2 divided by powers of three into (1/3, 1]
    r = Fraction(3 * 2 ** m * y, 2)
    while r > 1: r /= 3
    while 3 * r <= 1: r *= 3
    return r
def first_hits(m, inB, dates):
    N, t = 2 ** m, 2 * m; out = dict.fromkeys(dates, 0)
    for x in range(1, N + 1):
        v = x
        for i in range(t + 1):
            if inB(v):
                if i in out: out[i] += 1
                break
            v = T(v)
    return out
for m in (9, 12, 15, 17):
    t = 2 * m; Rb = (3 ** m * 2 ** int(t ** 0.25)) // 2 ** m; cut = Fraction(531441, 1048576)
    B = {y for y in range(1, Rb + 1) if Fraction(Rb, 2 ** 19) < y and cut < r23(y, m) < 1}
    h = first_hits(m, B.__contains__, (t - 1, t))
    print(f"direct band (21), N = 2^{m}: R_b = {Rb}, {len(B)} sites, first hits on dates {t-1}, {t}: {h[t-1]} + {h[t]} = {h[t-1] + h[t]}")
m = 17; t = 34; Rb = (3 ** m * 4) // 2 ** m; q = Fraction(123142144, 129140163)
B = {y for y in range(1, Rb + 1) if Fraction(Rb, 2 ** 16) < y and r23(y, m) > q}
h = first_hits(m, B.__contains__, (t - 1, t))
print(f"band ending at 2/3 with q = {q}, no delay, N = 2^17: {len(B)} sites, first hits on dates 33, 34: {h[33]}, {h[34]}, total {h[33] + h[34]}")
