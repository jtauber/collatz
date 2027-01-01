"""SplitWindows: independent checks (Claude, 1 Jan 2027). Exact rationals for (4).
1. Deterministic bounds (4) against exhaustive window optimisation on random vectors.
2. c_k = E min(1, A_k) exactly from the negative binomial law of the exponent sum; c_k sqrt(k) / rho^k should settle.
"""
import random, math
from fractions import Fraction as F

def D(v, d, h):  # exact mass outside the best union of <= h windows of total size <= d
    n = len(v); best = F(0)
    def rec(start, left, windows, covered):
        nonlocal best
        best = max(best, covered)
        if windows == h: return
        for a in range(start, n):
            s = F(0)
            for b in range(a, min(n, a + left)):
                s += v[b]
                rec(b + 2, left - (b - a + 1), windows + 1, covered + s)
    rec(0, d, 0, F(0))
    return sum(v) - best

def bounds(v, d):
    n = len(v) - 1
    C = lambda i, j: min(v[i], v[j])
    low1 = sum((C(i, i + d) for i in range(n - d + 1)), F(0))
    up1 = sum((C(i, j) for i in range(n + 1) for j in range(i + d, n + 1)), F(0))
    up2 = F(0)
    for i in range(n + 1):
        for j in range(i + d, n + 1):
            r = j - i + 1 - d
            run = min(sum(v[s:s + r], F(0)) for s in range(i, j - r + 2))
            up2 += min(C(i, j), run)
    return low1, up1, up2

random.seed(20270101); bad = 0; cases = 0
for trial in range(3000):
    n = random.randint(1, 9); v = [F(random.randint(1, 10**6), random.randint(1, 10**4)) for _ in range(n + 1)]  # exact rationals
    for d in range(1, n + 1):
        low1, up1, up2 = bounds(v, d); d1 = D(v, d, 1); d2 = D(v, d, 2); cases += 1
        if not (low1 <= d1 <= up1 and d2 <= up2 and d2 <= d1): bad += 1
print("(4) on %d random (vector, budget) cases: %d violations" % (cases, bad))

kappa = math.log2(3); q0 = math.log2(kappa / (kappa - 1)); rho = 3**(q0 - 1) / (2**q0 - 1)
print("rho =", rho)
for k in (10, 20, 40, 80, 160, 320, 640, 1280, 2560, 5120):
    # P(sum of k letters = s) = C(s-1,k-1) 2^-s ; A_k = 3^k 2^-s ; c_k = sum P * min(1, 3^k 2^-s)
    ck = 0.0; logc = 0.0
    for s in range(k, 8 * k):
        lp = math.lgamma(s) - math.lgamma(k) - math.lgamma(s - k + 1) - s * math.log(2)
        ck += math.exp(lp + min(0.0, k * math.log(3) - s * math.log(2)) - k * math.log(rho))
    print("k=%4d  c_k sqrt(k)/rho^k = %.6f" % (k, ck * math.sqrt(k)))
