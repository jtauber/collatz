"""SplitChi Theorem 1 (2): is lambda*(1) = a_1 = -(1/3) log2(52480/753571)?  Exact T at depth 1, optimised over
the one free ratio x = h(2)/h(1) (h is positive on the two units mod 3; (2) is homogeneous in h)."""
from fractions import Fraction as Fr
import math
def Th(y, h):  # y mod 9, a unit; h: dict on {1, 2}; the admissible e repeat with period 6 (ord of 2 mod 9)
    s = sum(Fr(9, 4**e) * h[((pow(2, e, 9) * y % 9) - 1) // 3 % 3] for e in range(1, 7) if pow(2, e, 3) * y % 3 == 1
            and ((pow(2, e, 9) * y % 9) - 1) // 3 % 3 != 0)
    return s / (1 - Fr(1, 4**6))
def c_of(x):
    h = {1: Fr(1), 2: x}
    return min(math.prod(Th(z + 3 * a, h) for a in range(3)) / h[z]**3 for z in (1, 2))
# golden-section search on log x, then report the best c
lo, hi = -6.0, 6.0
f = lambda t: float(c_of(Fr(math.exp(t)).limit_denominator(10**9)))
for _ in range(200):
    m1, m2 = lo + (hi - lo) * 0.382, lo + (hi - lo) * 0.618
    if f(m1) < f(m2): lo = m1
    else: hi = m2
best = f((lo + hi) / 2)
print(f"best x = h(2)/h(1) = {math.exp((lo + hi) / 2):.9f}, c = {best:.12f}, lambda*(1) = {-math.log2(best) / 3:.10f}")
print(f"a_1 = -(1/3) log2(52480/753571) = {-math.log2(52480 / 753571) / 3:.10f}")
