"""Check the numbers added by cutoff-paper/claude-revision.patch, independently of Astra's finite.py.

Shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd); starts 4N/5 < x <= N = 2^m; nu_t is the histogram at date t.
  m = 16, t = 80 and 160: starts off {1,2}; extra unmatched on the cycle (a-b)_+ + (b-a-w)_+; overlap J off the cycle;
      D from the two histograms directly; the identity D = 1-a-b+(a-b)_+ +(b-a-w)_+ - J; the contrast of (9).
  m = 18, t = 87: mass on {1,2}, 1 - Gaussian tail G_m, and the inverse Gaussian model with h = m + (4 ln(5/4) - 1)/ln 2.
  The Gaussian tails quoted for t = 5m and 10m.
Run: python3 -I -B patch_check.py
"""
import math
from collections import Counter
AL = math.log2(3); MU = 2 - AL; C = 2 / MU; S = AL * math.sqrt(2 / MU ** 3)
Phi = lambda u: 0.5 * math.erfc(-u / math.sqrt(2))

def hist(m, t):
    N = 2 ** m
    h = Counter(range(4 * N // 5 + 1, N + 1))
    for _ in range(t):
        nx = Counter()
        for y, c in h.items():
            nx[y // 2 if y % 2 == 0 else (3 * y + 1) // 2] += c
        h = nx
    nx = Counter()
    for y, c in h.items():
        nx[y // 2 if y % 2 == 0 else (3 * y + 1) // 2] += c
    return N, h, nx

def inB(y, t, N):  # 4 N 3^j < 5 2^t y <= 6 N 3^j for some integer j, in exact integers
    j0 = round((t + math.log2(y) - math.log2(N)) / AL)
    for j in (j0 - 1, j0, j0 + 1):
        lhs, rhs = 5 * 2 ** t * y, N
        if j >= 0: rhs *= 3 ** j
        else: lhs *= 3 ** (-j)
        if 4 * rhs < lhs <= 6 * rhs: return True
    return False

for t in (80, 160):
    N, h, nx = hist(16, t)
    n = sum(h.values()); a, b, w = h[1], h[2], h[4]
    assert nx[1] == b and nx[2] == a + w
    off = n - a - b
    extra = max(a - b, 0) + max(b - a - w, 0)
    J = sum(min(c, nx[y]) for y, c in h.items() if y not in (1, 2))
    Dcount = n - sum(min(c, nx[y]) for y, c in h.items())
    assert Dcount == off + extra - J
    two = sum(c for y, c in h.items() if inB(y, t, N)) - sum(c for y, c in nx.items() if inB(y, t, N))
    print(f"m=16 t={t}: starts {n}, off cycle {off}, extra on cycle {extra}, J {J}, unmatched {Dcount}, contrast (9) {two}")

N, h, _ = hist(18, 87)
n = sum(h.values()); per = (h[1] + h[2]) / n
hh = 18 + (4 * math.log(5 / 4) - 1) / math.log(2)
def IG(t, h0):
    x = t / (C * h0); r = 2 * h0 / (AL * math.sqrt(t))
    return Phi(r * (x - 1)) + math.exp(2 * r * r * x + math.log(Phi(-r * (x + 1))))
print(f"m=18 t=87: mass on the cycle {per:.3f}, Gaussian {Phi((87 - C * 18) / (S * math.sqrt(18))):.3f}, "
      f"inverse Gaussian at h={hh:.3f}: {IG(87, hh):.3f}; median shift s^2/(2c) = {S * S / (2 * C):.2f}")
for m, k in ((100, 5), (1000, 5), (10000, 5), (20, 10)):
    print(f"Gaussian tail at t={k}m, m={m}: {1 - Phi((k - C) * math.sqrt(m) / S):.4f}")
