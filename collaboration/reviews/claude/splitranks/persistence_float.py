"""SplitRanks (6)/(8): growth of P(s_j < kappa j, j <= d) * d^1.5 / rho^d in double precision (Claude, 1 Jan 2027).
The asymptotic for a negative-drift walk is C d^-3/2 rho^d with a correction of relative order d^-1/2, so the ratio
should level off slowly; the last column extrapolates C from consecutive values assuming ratio = C - a/sqrt(d)."""
from math import log, exp, sqrt
k = log(3) / log(2); rho = exp(k * log(k) - (k - 1) * log(k - 1)) / 3
D = 640
lim = [0] * (D + 1)
for j in range(1, D + 1):
    s = 0
    while (s + 1) < k * j:   # largest s with s < kappa j (no equality possible)
        s += 1
    lim[j] = s
dist = {0: 1.0}
prev = None
for j in range(1, D + 1):
    new = {}
    for s, p in dist.items():
        for t in range(s + 1, lim[j] + 1):
            new[t] = new.get(t, 0.0) + p * 2.0 ** (s - t)
    dist = new
    if j in (20, 40, 80, 160, 320, 640):
        r = sum(dist.values()) * j ** 1.5 / rho ** j
        ext = "" if prev is None else f"  extrapolated C ~ {(r * sqrt(j) - prev[1] * sqrt(prev[0])) / (sqrt(j) - sqrt(prev[0])):.3f}"
        print(f"d={j:4d} ratio {r:.4f}{ext}")
        prev = (j, r)
