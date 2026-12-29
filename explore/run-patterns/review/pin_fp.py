"""Float pin of dfs.py (logmu accumulated as k*A15 - l, mu = 2**logmu, pin += (1-u)/mu) against
the exact sum of x_j * s_1 over the first J runs of real trajectories at 2^70..2^82, and the
exact Y_j against dfs's upper bound logmu + log2(s_1 + 1)."""
import sys, random, math
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import dfs
from fractions import Fraction as F
def T(n): return n >> 1 if n & 1 == 0 else (3 * n + 1) >> 1
random.seed(11)
worst_pin = worst_y = 0.0
worst_mu = 0.0
for trial in range(20000):
    s1 = random.getrandbits(random.randint(70, 82)) | 1
    s = s1; logmu = 0.0; pin = 0.0; exact = F(0)
    J = random.randint(1, 6)
    for j in range(J):
        # run j+1 starts at s
        if s < s1: break
        mu = 2.0 ** logmu
        # exact relation check: s_j + 1 >= mu_j (s_1 + 1) up to float in mu
        relmu = abs((s + 1) / (mu * (s1 + 1)) - 1)
        worst_mu = max(worst_mu, relmu)
        k = 0
        while s & 1: s = T(s); k += 1
        l = 0
        while s & 1 == 0: s = T(s); l += 1
        u = (2.0 / 3.0) ** k
        pin += (1 - u) / mu
        # exact x_j * s_1
        exact += (1 - F(2, 3) ** k) * F(s1) / F(s_start := 0) if False else 0
        logmu += k * dfs.A15 - l
    # recompute exact sum cleanly
    s = s1; ex = F(0); fl = 0.0; lm = 0.0
    for j in range(J):
        st = s
        k = 0
        while s & 1: s = T(s); k += 1
        l = 0
        while s & 1 == 0: s = T(s); l += 1
        ex += (1 - F(2, 3) ** k) / F(st)
        fl += (1 - (2.0 / 3.0) ** k) / 2.0 ** lm
        # Y bound check for next start: Y_{j+1} <= lm' + log2(s1+1)
        lm += k * dfs.A15 - l
        if s >= s1:
            Y = math.log2(s + 1); yb = lm + math.log2(s1 + 1)
            worst_y = max(worst_y, Y - yb)
    rel = abs(float(ex * s1) / fl - 1)
    worst_pin = max(worst_pin, rel)
print(f"worst |sum x_j s_1 / pin - 1| = {worst_pin:.3e}  (EPS = 1e-9)")
print(f"worst Y_j - (logmu + log2(s_1+1)) = {worst_y:.3e}  (margin lE + 1e-9 = {math.log2(1+1e-9)+1e-9:.3e})")
print(f"worst |(s_j+1)/(mu_j (s_1+1)) - 1| = {worst_mu:.3e}")
