"""SplitSpectrum (5) and the upper endpoint, numerically (Claude, 1 Jan 2027).
t_j = T^j 1 with (T g)(y) = sum_e (9/4^e) [2^e y = 1 mod 3] g((2^e y - 1)/3), exponents e <= 64 (floats).
Prints int t_j^{q/2} dm / lambda_q^j for several q (bounded by 1 for q <= 2 by subadditivity; bounded for q > 2 by (5)),
and max_j log2 t_j / j, which should approach 2(kappa - 1) = 1.169925 (attained at -1)."""
import math
from array import array
R = 13; E = 64; kappa = math.log2(3)
lam = lambda q: 3**(q - 1) / (2**q - 1)
qs = (1.5, 2.0, 3.0, 4.0, 6.0)
t_prev = array('d', [1.0])
for r in range(1, R + 1):
    N = 3**r; Np = 3**(r - 1)
    pw = [pow(2, e, N) for e in range(E + 1)]; wt = [9.0 / 4.0**e for e in range(E + 1)]
    odd = [(pw[e], wt[e]) for e in range(1, E + 1, 2)]; even = [(pw[e], wt[e]) for e in range(2, E + 1, 2)]
    t = array('d', bytes(8 * N))
    for y in range(N):
        m3 = y % 3
        if m3 == 0: continue
        s = 0.0
        for p, b in (odd if m3 == 2 else even):
            s += b * t_prev[((p * y % N) - 1) // 3 % Np]
        t[y] = s
    mom = [sum(x**(q / 2) for x in t) / N / lam(q)**r for q in qs]
    mx = max(t); at = t.index(mx)
    print("j=%2d  " % r + "  ".join("q=%.1f: %.4f" % (q, m) for q, m in zip(qs, mom)) +
          "  | max log2 t_j/j = %.5f at y=%d (= -1 mod 3^j: %s)" % (math.log2(mx) / r, at, at == N - 1), flush=True)
    t_prev = t
print("2(kappa-1) =", 2 * (kappa - 1))
