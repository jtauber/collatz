"""Are the constants in Theorem 1's proof bounded? (Second review of SplitBarrier, Claude, 1 January 2027.)

check.py part 2 shows its three normalised quantities still rising at n = 800. Here the same exact dynamic
programme under P_q runs on a band of width 14 sqrt(k) (the mass dropped is below exp(-90)), to n = 51200.
A. The curved survival estimate used for the last portion: Pr{X_j < b + c log2(j+1) for all j <= n} sqrt(n+1)/(1+b).
B. For the rising boundary u_k: max_k Pr(sigma = k)(k+1)^1.5, the cover sum split at n/2, and the surviving
   weight E[2^-(v-q)(X_n - u_n); sigma = infinity](n+1)^1.5, with v = 2, all divided by (1+b).
   Also Pr{sigma = infinity, X_n - u_n < 3}(n+1)^1.5/(1+b), which the lattice phase moves less.
Run: python3 -I trend.py
"""
from math import log2, sqrt, floor
K = log2(3); lo, hi = K, 2.0
for _ in range(200):
    mid = (lo + hi) / 2
    if mid * log2(mid) - (mid - 1) * log2(mid - 1) < K: lo = mid
    else: hi = mid
a = (lo + hi) / 2; q = log2(a / (a - 1)); c = 3 / (2 * q)
rho, p1, v = 2 ** -q, (2 ** q - 1) * 2 ** -q, 2.0

print("A. curved survival, Pr{X_j < b + c log2(j+1), j <= n} sqrt(n+1)/(1+b):")
marks = [100 * 2 ** i for i in range(10)]
for b in (0, 3):
    off, prev, out = 0, [1.0], []
    for j in range(1, marks[-1] + 1):
        top = b + c * log2(j + 1)
        s_hi = floor(a * j + top)
        if s_hi - a * j >= top: s_hi -= 1          # strict inequality
        s_lo = max(off + 1, int(a * j - 14 * sqrt(j) - 60))
        new = []; acc = 0.0; plen = len(prev)
        for S in range(s_lo, s_hi + 1):
            pi = S - 1 - off
            acc = rho * acc + (p1 * prev[pi] if 0 <= pi < plen else 0.0)
            new.append(acc)
        off, prev = s_lo, new
        if j in marks: out.append(f"{sum(prev) * sqrt(j + 1) / (1 + b):.4f}")
    print(f"   b = {b}: n = 100 ... 51200 (doubling):", " ".join(out), flush=True)

print("B. rising boundary u_k = c log2((n+1)/(n-k+1)) - b:")
print("       n   b   max_k P(sigma=k)(k+1)^1.5  at k    cover k<=n/2   cover k>n/2   surviving weight   within 3 of u_n")
for b in (0, 3):
    for n in (1600, 3200, 6400, 12800, 25600, 51200):
        off, prev = 0, [1.0]
        best = (0.0, 0); cov = [0.0, 0.0]
        for k in range(1, n + 1):
            u = c * log2((n + 1) / (n - k + 1)) - b
            s_hi = int(a * k + 14 * sqrt(k) + 60)
            s_lo = off + 1
            new = []; acc = 0.0; plen = len(prev)
            for S in range(s_lo, s_hi + 1):
                pi = S - 1 - off
                acc = rho * acc + (p1 * prev[pi] if pi < plen else 0.0)
                new.append(acc)
            kill = floor(a * k + u)                 # S - a k <= u crosses
            cut = max(0, min(len(new), kill - s_lo + 1))
            if cut:
                cross = 0.0; w = 0.0
                for i in range(cut):
                    cross += new[i]; w += new[i] * 2 ** (q * (s_lo + i - a * k - u))
                cov[k > n // 2] += w * 2 ** (q * u) / ((1 + b) * 2 ** (-q * b))
                best = max(best, (cross * (k + 1) ** 1.5 / (1 + b), k))
                new = new[cut:]; s_lo += cut
            off, prev = s_lo, new
        un = c * log2(n + 1) - b
        good = sum(x * 2 ** (-(v - q) * (off + i - a * n - un)) for i, x in enumerate(prev)) * (n + 1) ** 1.5 / (1 + b)
        near = sum(x for i, x in enumerate(prev) if off + i - a * n - un < 3) * (n + 1) ** 1.5 / (1 + b)
        print(f"   {n:5d} {b:3d}   {best[0]:10.4f}   {best[1]:6d}   {cov[0]:10.4f}   {cov[1]:10.4f}   {good:14.4f}   {near:14.4f}", flush=True)
