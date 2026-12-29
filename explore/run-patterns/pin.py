"""Explore: can a cycle with K = q43, p = p43 and m runs exist?

Facts used (runs indexed from the cycle's minimum s_1):
  Lam = p ln2 - K ln3 = sum_j ln(1 + (1-u_j)/s_j),  u_j = (2/3)^k_j      (exact)
  s_j + 1 = 2^k_j a_j, a_j odd  =>  k_j <= Y_j := log2(s_j + 1)           (Lemma 8)
  Y_{j+1} <= log2(3^Y_j / 2 + 1/2)                                          (growth)
  s_j >= s_1                                                                (minimum)
"""
import sys
from decimal import Decimal as D, getcontext
getcontext().prec = 150

K = 205632218873398596256
P = 325919355854421968365
m = int(sys.argv[1]) if len(sys.argv) > 1 else 92

LN2 = D(2).ln(); LN3 = D(3).ln()
LAM = P * LN2 - K * LN3
DELTA = LN3 / LN2
def log2(x): return D(x).ln() / LN2

def step(y):  # upper bound on the next height
    if y > 400:
        return DELTA * y - 1
    return log2(D(3) ** y / 2 + D(1) / 2)

def M(y, r):  # max total climbs of r runs from height y
    t = D(0)
    for _ in range(r):
        t += y
        y = step(y)
    return t

def g_of(y1max, j):  # least Y_j with M(y1max, j-1) + M(Y_j, m+1-j) >= K
    need = K - M(y1max, j - 1)
    if need <= 0:
        return D(0)
    lo, hi = D(0), D(10) ** 22
    for _ in range(200):
        mid = (lo + hi) / 2
        if M(mid, m + 1 - j) >= need:
            hi = mid
        else:
            lo = mid
    return lo  # a safe (slightly low) bound

print(f"m = {m}, Lam = {LAM:.6e} = 2^{log2(LAM):.4f}")
s1max = D(m) / LAM            # Lam <= sum 1/s_j <= m/s_1
s1min = (D(1) / 3) / LAM * (1 - D(2) ** -60)
for it in range(10):
    y1max = log2(s1max + 1)
    g = {j: g_of(y1max, j) for j in range(2, m + 1)}
    def ratio(gj):  # s1max / (2^gj - 1), capped at 1
        if gj > 2000:
            return D(0)
        return min(D(1), s1max / (D(2) ** gj - 1)) if gj > 0 else D(1)
    tot = 1 + sum(ratio(g[j]) for j in range(2, m + 1))
    new = tot / LAM
    print(f"iter {it}: Y1 <= {y1max:.4f}; g2 = {g[2]:.3f}, g3 = {g[3]:.3f}, "
          f"g_m = {float(g[m]):.4g}; sum = {float(tot):.6f}")
    if new >= s1max * (1 - D(10) ** -30):
        break
    s1max = new
print(f"Y1 in [{log2(s1min + 1):.4f}, {log2(s1max + 1):.4f}]")
small = [j for j in range(2, m + 1) if g[j] < 110]
print("runs (from the minimum) whose start may be below 2^110:", small)
