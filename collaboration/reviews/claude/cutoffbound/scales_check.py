"""Independent checks for CutoffBound/scales.md (body 582cef90e244): exact histograms at N = 3^11.

T(x) = x/2 or (3x+1)/2. V(S, t) is the law of T^t X for X uniform on 1..S. With K = 3^10 and N = 3K the
starts 1..9K are followed in five groups so that V(K), V(2K), V(3K), V(4K) and V(9K) are all available.
Printed, at each date t:
  res4  = || 2 V(2N/3, t+1) - V(N/3, t) - V(N, t) ||_1        identity (4)
  res5  = || (V(4N/3, t+2) - V(N, t)) - (V(3N, t) - 2 V(N, t) + V(N/3, t)) / 4 ||_1   identity (5)
  s1    = sqrt(L) d_TV(V(N/3, t), V(N, t))    against  2 phi(min(b, 0))      (all starts here are bounded)
  s2    = L d_TV(V(4N/3, t+2), V(N, t))       against  J_2(b) / 2
  cyc1  = sqrt(L) (V(N/3, t) - V(N, t))({1, 2})           against  a_1 B_1(b) = 2 phi(b)      signed
  cyc2  = L (V(4N/3, t+2) - V(N, t))({1, 2})              against  a_2 B_2(b) = b phi(b)      signed
with L = min(t, c m), b = gamma (c m - t) / sqrt(L). Every start below 4 * 3^11 reaches the cycle {1, 2}.
The last lines give res4 at three sizes, to see how far it depends on the size at a fixed early date.
"""
from collections import Counter
from math import comb, exp, log2, pi, sqrt

K = 3 ** 10
N = 3 * K
ALPHA = log2(3); MU = 2 - ALPHA; C = 2 / MU; GAMMA = MU / ALPHA
m = log2(N)
phi = lambda z: exp(-z * z / 2) / sqrt(2 * pi)
def J2(b):
    if b <= -1: return 2 * abs(b) * phi(b)
    if b <= 0: return 2 * phi(1)
    if b <= 1: return 2 * phi(1) + 2 * b * phi(b)
    return 4 * phi(1)

bounds = [0, K, 2 * K, 3 * K, 4 * K, 9 * K]
groups = [Counter(range(a + 1, b + 1)) for a, b in zip(bounds, bounds[1:])]
def step(h):
    g = Counter()
    for x, c in h.items():
        g[x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1] += c
    return g
DATES = [10, 20, 30, 40, 50, 60, 70, 84, 100, 120, 174]
need = sorted({d + e for d in DATES for e in (0, 1, 2)})
snap = {}
t = 0
while t <= need[-1]:
    if t in need:
        snap[t] = [Counter(g) for g in groups]
    groups = [step(g) for g in groups]
    t += 1

def V(size_index, t):          # law of T^t on 1..bounds[size_index], as a dict of probabilities
    tot = Counter()
    for g in snap[t][:size_index]:
        tot.update(g)
    s = bounds[size_index]
    return {x: c / s for x, c in tot.items()}
def comb_norm(terms):          # || sum coeff * law ||_1
    acc = {}
    for coeff, law in terms:
        for x, p in law.items():
            acc[x] = acc.get(x, 0.0) + coeff * p
    return sum(abs(v) for v in acc.values())

print(f"N = 3^11 = {N}, m = {m:.3f}, c m = {C * m:.1f}; 2 phi(0) = {2 * phi(0):.4f}, 2 phi(1) = {2 * phi(1):.4f}")
print("   t      b     res4      res5      s1   2phi(min(b,0))     s2    J2(b)/2    cyc1  2phi(b)    cyc2  b phi(b)")
cyc = lambda law: law.get(1, 0.0) + law.get(2, 0.0)
for t in DATES:
    L = min(t, C * m); b = GAMMA * (C * m - t) / sqrt(L)
    vK, vN, v9 = V(1, t), V(3, t), V(5, t)
    res4 = comb_norm([(2, V(2, t + 1)), (-1, vK), (-1, vN)])
    d2 = [(1, V(4, t + 2)), (-1, vN)]
    res5 = comb_norm(d2 + [(-0.25, v9), (0.5, vN), (-0.25, vK)])
    s1 = sqrt(L) * comb_norm([(1, vK), (-1, vN)]) / 2
    s2 = L * comb_norm(d2) / 2
    c1 = sqrt(L) * (cyc(vK) - cyc(vN)); c2 = L * (cyc(V(4, t + 2)) - cyc(vN))
    print(f"{t:4d} {b:6.2f}  {res4:.2e}  {res5:.2e}  {s1:.4f}     {2 * phi(min(b, 0)):.4f}      {s2:.4f}   {J2(b) / 2:.4f}   {c1:7.4f}  {2 * phi(b):.4f}  {c2:7.4f}  {b * phi(b):7.4f}")

k = 1000
p = [comb(k, j) / 2 ** k for j in range(k + 1)]
P = lambda j: p[j] if 0 <= j <= k else 0.0
d1 = sum(abs(P(j + 1) - P(j)) for j in range(-1, k + 1))
dd = sum(abs(P(j + 1) - 2 * P(j) + P(j - 1)) for j in range(-1, k + 2))
print(f"binomial model at k = {k}: sqrt(k) * first difference / 2 = {sqrt(k) * d1 / 2:.7f}; k * second difference / 8 = {k * dd / 8:.7f}")

def res4_at(K, dates):
    g = [Counter(range(a + 1, b + 1)) for a, b in ((0, K), (K, 2 * K), (2 * K, 3 * K))]
    out, t = {}, 0
    prev = None
    while t <= max(dates) + 1:
        if t in dates:
            prev = (t, Counter(g[0]), Counter(g[0]) + Counter(g[1]) + Counter(g[2]))
        if prev and t == prev[0] + 1:
            two = Counter(g[0]) + Counter(g[1])
            acc = {}
            for coeff, law, s in ((2, two, 2 * K), (-1, prev[1], K), (-1, prev[2], 3 * K)):
                for x, c in law.items():
                    acc[x] = acc.get(x, 0.0) + coeff * c / s
            out[prev[0]] = sum(abs(v) for v in acc.values())
        g = [step(h) for h in g]
        t += 1
    return out
D = [10, 20, 30, 40]
print("res4 at dates", D, "by size:")
for e in (8, 9, 10, 11):
    r = res4_at(3 ** (e - 1), D)
    print(f"  N = 3^{e}: " + "  ".join(f"{r[d]:.3f}" for d in D))
