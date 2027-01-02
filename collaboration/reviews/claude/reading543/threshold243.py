"""Numbers behind the first comment on rStation post 243: the root s* of rho(s) = 1, the proposed
threshold s*/(1 - s*), the growth rate of the ballot lower bound, and exact second moments of the
fibre sizes in square blocks (t = L).  Usage: threshold243.py [largest L]."""
import sys
from collections import Counter
from math import log

def root(l, q):
    rho = lambda s: l ** (s - 1) * (1 + (l - 1) * q ** -s)
    lo, hi = 1e-9, 1.0                       # rho < 1 just above 0, rho(1) >= 1 in these cases
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if rho(mid) < 1 else (lo, mid)
    return lo

def rate(l, q, delta):                       # the comment's exponent, per step, in units of ln l
    s = root(l, q); p = (l - 1) / (l - 1 + q ** s)
    H = -(p * log(p) + (1 - p) * log(1 - p)) / log(l)
    return (1 + delta) * (H + p * log(l - 1, l)) - 1 - delta * p * log(q, l), p

def second_moment(q, L):
    m, N = 2 ** L, 2 * L
    total, best = 0, (0, None)
    for J in range(2 ** (N - L)):
        fibre = Counter(); weight = {}
        for r in range(m):
            x, k = m * J + r, 0
            for _ in range(N):
                if x & 1: x, k = (q * x + 1) >> 1, k + 1
                else: x >>= 1
            fibre[x] += 1; weight.setdefault(x, set()).add(k)
        total += sum(g * g for g in fibre.values())
        b, g = fibre.most_common(1)[0]
        if g > best[0]: best = (g, sorted(weight[b]))
    return total / (m * 2 ** (N - L)), best

top = int(sys.argv[1]) if len(sys.argv) > 1 else 10
for q in (5, 7):
    s = root(2, q); d = s / (1 - s); r0, p = rate(2, q, d)
    print(f"q = {q}: s* = {s:.5f}, s*/(1 - s*) = {d:.5f}, p* = {p:.5f}, p* log2 q = {p * log(q, 2):.5f}, "
          f"rate at the threshold {r0:+.2e}, at threshold + 0.1 {rate(2, q, d + 0.1)[0]:+.5f}, at threshold - 0.1 {rate(2, q, d - 0.1)[0]:+.5f}")
    for L in range(6, top + 1, 2):
        mean, (g, ks) = second_moment(q, L)
        print(f"  L = {L:2d}, N = {2 * L}: mean of g = {mean:.3f}, largest fibre {g} with odd counts {ks}", flush=True)
