"""SplitRates: constants in (1) and finite values of a_s/s (Claude, 1 Jan 2027).
alpha = sup_{1<q<2} -2 log2(lambda_q)/q; value at q = 271/200; 2 - log2 3.
a_s = E log2(t_1(Y)/t_{s+1}(Y)) for Y Haar on the units = 2 mod 3 (floats, exponents e <= 64)."""
import math
from array import array
from decimal import Decimal as D, getcontext
getcontext().prec = 40
kappa = math.log2(3)
lam = lambda q: 3**(q - 1) / (2**q - 1)
best = max((-2 * math.log2(lam(1 + k / 100000)) / (1 + k / 100000), 1 + k / 100000) for k in range(1, 100000))
print("alpha = sup -2 log2(lambda_q)/q = %.9f at q = %.5f" % best)
L2 = D(2).ln(); q = D(271) / D(200)
lamq = (D(3) ** (q - 1)) / (D(2) ** q - 1)
print("q = 271/200: -2 log2(lambda_q)/q = %s  (> 0.11366: %s)" % (str(-2 * (lamq.ln() / L2) / q)[:14], -2 * (lamq.ln() / L2) / q > D("0.11366")))
print("2 - log2 3 =", 2 - math.log2(3))
R = 13; E = 64
t_prev = array('d', [1.0]); t1 = None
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
    if r >= 2:
        cls = [y for y in range(N) if y % 3 == 2]
        a = sum(math.log2(12 / 5 / t[y]) for y in cls) / len(cls)
        cls1 = [y for y in range(N) if y % 3 == 1]
        a1 = sum(math.log2(3 / 5 / t[y]) for y in cls1) / len(cls1)
        print("s=%2d  a_s/s = %.5f  (class 1: %.5f)" % (r - 1, a / (r - 1), a1 / (r - 1)), flush=True)
    t_prev = t
