"""Independent checks for CutoffBound/atoms.md sections 2-4 (body 08d6df2a33b4). Standard library only.

1. The constant mu*P*phi(0) and the mass of the phase density p for a = 0.
2. The weight identity behind (2): with exact negative binomial masses NB(l, v) = 2^-v C(v-1, l-1),
   R(x, z) = (mu/alpha) phi(x) sum_{|s|<=S} NB(n+k_s, u+s) / (sqrt(L) NB(n, u))  should tend to 1,
   where k_s is the copy index with -alpha < z + s - alpha k <= 0 and x = (u-2n)/sqrt(L).
3. First hits at date t = 2m of the band y <= 2^round(m - t/c) restricted to a multiplicative phase arc,
   by direct iteration from every start 1..2^m, with the limit mu*phi(0)*(mean of p on the arc) beside it.
"""
from math import log, log2, sqrt, pi, exp, lgamma, ceil, floor

ALPHA = log2(3); MU = 2 - ALPHA; C = 2 / MU; GAMMA = MU / ALPHA
phi = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
P = 3 * log(2) / 2
print(f"mu*P*phi(0) = {MU * P * phi(0):.7f}")
print(f"mass of p on (-alpha,0] for a=0: {1.5 * (1 - 2 ** -ALPHA):.12f}")

def lnb(l, v):
    if v < l: return float("-inf")
    return lgamma(v) - lgamma(l) - lgamma(v - l + 1) - v * log(2)

print("\nL        x     z      R(x,z)")
worst = {}
for L in (4096, 65536, 1048576):
    S = ceil(sqrt(L) * log(L) ** 2); n = floor((L - L ** (2 / 3)) / 2)
    w = 0.0
    for x in (-1.5, 0.0, 1.5):
        u = 2 * n + round(x * sqrt(L)); xx = (u - 2 * n) / sqrt(L)
        base = lnb(n, u)
        for z in (-1.5, -0.8, -0.1):
            tot = 0.0
            for s in range(-S, S + 1):
                k = ceil((z + s) / ALPHA)            # -alpha < z+s-alpha*k <= 0
                if n + k >= 1:
                    tot += exp(lnb(n + k, u + s) - base)
            R = GAMMA * phi(xx) * tot / sqrt(L)   # tot already holds the sum divided by NB(n, u)
            w = max(w, abs(R - 1))
            if L == 1048576: print(f"{L:8d} {xx:5.2f} {z:5.1f} {R:.5f}")
    worst[L] = w
for L, w in worst.items(): print(f"L={L:8d}: max |R-1| over 9 pairs = {w:.5f}")

def T(x): return x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1

def in_arc(y, shift, num, den):
    v = y << shift                       # y * 2^(t-m)
    p3 = 1
    while p3 < v: p3 *= 3                # least power of 3 that is >= v
    return den * v > num * p3            # v / 3^k in (num/den, 1]

print("\nm  t height arc        hits  sqrt(t)*prob  limit mu*phi(0)*mean(p)")
for m in (12, 15, 17):
    t = 2 * m; N = 1 << m; top = 1 << round(m - t / C)
    for num, den in ((1, 3), (2, 3), (4, 5)):
        hits = 0
        for x0 in range(1, N + 1):
            x = x0; ok = True
            for i in range(t):
                if x <= top and in_arc(x, t - m, num, den): ok = False; break
                x = T(x)
            if ok and x <= top and in_arc(x, t - m, num, den): hits += 1
        arc = -log2(num / den)
        meanp = P * (1 - num / den) / log(2) / arc
        print(f"{m:2d} {t:2d} {round(m - t / C):3d}   ({num}/{den},1] {hits:6d}  {sqrt(t) * hits / N:.7f}   {MU * phi(0) * meanp:.5f}")
