"""Brute-force G_h(2^n) over many translates for small n. Claude review.

Run: python3 -B brute_G.py   (standard library only, single core)
For each n and clock h = j*n (j=1..6), slide a window of 2^n consecutive
integers over [0, X) and over a few far-away blocks, counting distinct pairs
(T^h x, a_h). This is a lower bound for the supremum G_h(2^n), compared with
2^n, F(n), and the right side of (5). Below n=198 the right side of (5) exceeds
2^n at every j <= 6, so the comparison is necessarily slack: a sanity check only.
"""
from collections import Counter
from math import log, log2

p = log(2) / log(3)
theta = -(p * log2(p) + (1 - p) * log2(1 - p))


def F(n):
    return 2.0 ** (theta * n) / (1 + n) ** 1.5


def rhs5(n, j):
    P = n / 16 * (17 / 50) ** j
    return 5 * 2 ** 19 * F(n) * (1 + P / 16) * 2 ** P


def pair(x, h):
    a = 0
    for _ in range(h):
        if x & 1:
            x = (3 * x + 1) >> 1
            a += 1
        else:
            x >>= 1
    return (x, a)


def max_window(starts, n, h):
    W = 1 << n
    best = 0
    for base in starts:
        vals = [pair(x, h) for x in range(base, base + W + min(8 * W, 1 << 16))]
        cnt = Counter(vals[:W])
        best = max(best, len(cnt))
        for s in range(1, len(vals) - W + 1):
            old, new = vals[s - 1], vals[s + W - 1]
            cnt[old] -= 1
            if not cnt[old]:
                del cnt[old]
            cnt[new] += 1
            best = max(best, len(cnt))
    return best


bases = [0, 12345, 10 ** 12 + 7, 3 ** 40, 2 ** 70 - 5]
print(" n  j   h   max G found   2^n    G/F(n)   RHS(5)/2^n")
for n in range(2, 15):
    for j in (1, 2, 3, 6):
        h = j * n
        g = max_window(bases, n, h)
        print(f"{n:2d} {j:2d} {h:3d} {g:10d} {2**n:6d} {g / F(n):8.3f} {rhs5(n, j) / 2**n:12.3e}")
