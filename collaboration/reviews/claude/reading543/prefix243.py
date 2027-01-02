"""Exact check of the counting step in the stronger bound for rStation post 243: sort every start
below l^N by (u, h, k, b) and compare each group's size at one output with the stated limit."""
from collections import Counter
from fractions import Fraction
from math import comb

def check(l, q, N):
    worst = Fraction(0); groups = Counter(); weights = {}
    for X in range(1, l ** N):
        x, K, W, Wh = X, 0, Fraction(0), []
        for i in range(1, N + 1):
            if x % l:
                K += 1; d = (-q * x) % l; x = (q * x + d) // l
                W += Fraction(d * l ** (i - 1), q ** K)
            else:
                x //= l
            Wh.append((K, W))
        assert x * l ** N == q ** K * (X + W)                      # B = q^K (X + W) / l^N
        u = next(u for u in range(N) if l ** (N - u - 1) <= X)
        h = next(h for h in range(N) if max(1, W) < l ** (h + 1))
        k, wh = Wh[h - 1] if h else (0, Fraction(0))
        assert wh * q <= l ** h - 1                                # W_h <= (l^h - 1)/q
        if h: assert (W - wh) / (Fraction(l ** h, q ** k)) >= (1 - Fraction(1, q)) * q ** k   # the later correction exceeds (1 - 1/q) q^k
        groups[(u, h, k, x)] += 1; weights.setdefault((u, h, k, x), set()).add(K)
    for (u, h, k, b), g in groups.items():
        C = comb(h, k) * (l - 1) ** k
        assert g <= len(weights[(u, h, k, b)]) * (l + 1) * C, (u, h, k, b, g)
        worst = max(worst, Fraction(g, (l + 1) * C * len(weights[(u, h, k, b)])))
    most = max(len(w) for w in weights.values())
    print(f"radix {l}, multiplier {q}, N = {N}: {len(groups)} groups; largest share of the limit (l+1)·C per weight {float(worst):.3f}; most weights at one output in a group {most}")

for l, q, N in ((2, 5, 13), (2, 7, 13), (3, 7, 8)):
    check(l, q, N)
