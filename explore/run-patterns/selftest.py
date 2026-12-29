"""Check the residue formula and the pin by planting a minimum and finding it again."""
import random, sys
def T(n): return n // 2 if n % 2 == 0 else (3 * n + 1) // 2
def runs(s, count):
    out = []
    for _ in range(count):
        k = 0
        while s % 2: s = T(s); k += 1
        l = 0
        while s % 2 == 0: s = T(s); l += 1
        out.append((k, l))
    return out
random.seed(1)
# 1. residue formula: a1 = (s1+1)/2^k1 is = A mod 2^(l1+k2+1)
for _ in range(20000):
    s = random.getrandbits(90) | 1
    (k1, l1), (k2, l2) = runs(s, 2)
    t = l1 + k2 + 1; mod = 1 << t
    A = pow(3, -k1, mod) * (1 - (1 << l1) + (1 << (l1 + k2))) % mod
    assert ((s + 1) >> k1) % mod == A, (s, k1, l1, k2)
    # and conversely the class forces these runs
    a = ((s + 1) >> k1) % mod + mod * random.getrandbits(40)
    s2 = (a << k1) - 1
    (kk1, ll1), (kk2, _) = runs(s2, 2)
    assert (kk1, ll1, kk2) == (k1, l1, k2)
print("residue formula OK")

# 2. the pin: for a planted s1 and Lam = ln(1+x1) + ln(1+x2) + e (0 <= e <= E),
#    s1 lies in C(1 +- 2^-40), C = ((1-u1) + (1-u2)/c)/Lam
from decimal import Decimal as D, getcontext
getcontext().prec = 150
rho = D(2) ** -40
worst = D(0)
for _ in range(3000):
    s1 = random.randrange(2 ** 71, 2 ** 74) | 1
    (k1, l1), (k2, l2) = runs(s1, 2)
    s2 = ((3 ** k1) * ((s1 + 1) >> k1) - 1) >> l1
    u1, u2 = (D(2) / 3) ** k1, (D(2) / 3) ** k2
    x1, x2 = (1 - u1) / s1, (1 - u2) / s2
    for e in (D(0), x1 * D(2) ** D("-47.2")):
        lam = (1 + x1).ln() + (1 + x2).ln() + e
        c = (D(3) / 2) ** k1 / D(2) ** l1
        C = ((1 - u1) + (1 - u2) / c) / lam
        r = abs(D(s1) / C - 1)
        worst = max(worst, r)
        assert r < rho, (s1, k1, l1, k2, r)
print(f"pin OK; worst relative offset 2^{float(worst.ln() / D(2).ln()):.2f} (allowed 2^-40)")
