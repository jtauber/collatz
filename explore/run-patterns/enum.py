"""Enumerate (k1, l1, k2) and the minima s_1 they allow, at K = q43."""
import sys, time
sys.argv = sys.argv[:1] + sys.argv[1:]
exec(open(__file__.replace("enum.py", "pin.py")).read().split('print(f"m = {m}')[0])
from decimal import Decimal as D
# rerun the bootstrap quietly
s1max = D(m) / LAM
s1min = (D(1) / 3) / LAM * (1 - D(2) ** -60)
for it in range(12):
    y1max = log2(s1max + 1)
    g = {j: g_of(y1max, j) for j in range(2, m + 1)}
    def ratio(gj):
        if gj > 2000: return D(0)
        return min(D(1), s1max / (D(2) ** gj - 1)) if gj > 0 else D(1)
    tot = 1 + sum(ratio(g[j]) for j in range(2, m + 1))
    new = tot / LAM
    if new >= s1max * (1 - D(10) ** -30): break
    s1max = new
E = sum((D(2) ** -g[j] * 2 if g[j] < 2000 else D(0)) for j in range(3, m + 1))
print(f"m={m}: Y1 in [{log2(s1min+1):.4f}, {log2(s1max+1):.4f}], g2={g[2]:.3f}, g3={g[3]:.3f}, "
      f"E/Lam = 2^{log2(E/LAM):.2f}")
S1HI = int(s1max) + 1
rho = D(2) ** -40
PIN = '--nopin' not in sys.argv[2:]
import math
expected = 0.0
k1s = set()
t0 = time.time()
triples = cands = 0
found = []
for k1 in range(1, int(log2(S1HI + 1)) + 1):
    u1 = (D(2) / 3) ** k1
    l1 = 1
    while True:
        c = (D(3) / 2) ** k1 / D(2) ** l1
        s2max = c * (S1HI + 1)
        y2max = log2(s2max)                # s2 + 1 <= c (s1 + 1)
        if y2max < g[2]:
            break
        # k2 with log2(3^k2/2^k2 * (s2max) / 2 + 1/2) >= g3
        k2min = 1
        while k2min <= int(y2max) and log2((D(3) / 2) ** k2min * s2max / 2 + D(1) / 2) < g[3]:
            k2min += 1
        for k2 in range(k2min, int(y2max) + 1):
            triples += 1
            k1s.add(k1)
            expected += 2.0 ** (float(log2(S1HI - int(s1min))) - (k1 + l1 + k2 + 1) - 1)
            u2 = (D(2) / 3) ** k2
            C = ((1 - u1) + (1 - u2) / c) / LAM
            slo, shi = (int(C * (1 - rho)), int(C * (1 + rho)) + 1) if PIN else (int(s1min), S1HI)
            alo = -(-(slo + 1) // 2 ** k1)
            ahi = (shi + 1) // 2 ** k1
            t = l1 + k2 + 1
            mod = 1 << t
            A = pow(3, -k1, mod) * (1 - (1 << l1) + (1 << (l1 + k2))) % mod
            a = alo + ((A - alo) % mod)
            while a <= ahi:
                cands += 1
                found.append((k1, l1, k2, 2 ** k1 * a - 1))
                a += mod
        l1 += 1
print(f"k1 in [{min(k1s)}, {max(k1s)}]; expected count without the pin {expected:.3g}")
print(f"{triples} triples, {cands} candidate minima, {time.time() - t0:.1f} s")
for f in found[:20]:
    print(f)
