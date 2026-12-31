"""Independent high-precision check of the constants in TightBarrier.md.

Claude review subagent, 31 Dec 2026. Standard library only (decimal at 60
digits; Decimal.ln/exp are correctly rounded). Run: python3 -B constants.py
Each line prints the quantity and PASS/FAIL against the note's claim.
"""
from decimal import Decimal as D, getcontext
from math import comb, lgamma, log, exp, sqrt, ceil, floor

getcontext().prec = 60
LN2, LN3 = D(2).ln(), D(3).ln()
p = LN2 / LN3
lam = 1 / p
rho = (1 - p) / p
theta = -(p * p.ln() + (1 - p) * (1 - p).ln()) / LN2
gamma0 = -p * rho.ln() / LN2
fails = 0


def claim(name, ok, detail=""):
    global fails
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


def log2(x):
    return D(x).ln() / LN2


print(f"p={p:.15f} lambda={lam:.15f} rho={rho:.15f}")
print(f"theta={theta:.15f} gamma0={gamma0:.15f}")
claim("0.9499<theta<0.95", D("0.9499") < theta < D("0.95"))
claim("gamma0<0.4881", gamma0 < D("0.4881"), f"{gamma0:.8f}")
claim("v=2theta>1.899", 2 * theta > D("1.899"))

# Leading clock coefficient
c = LN2 / (D(50) / D(17)).ln()
claim("clock coefficient 0.64251...", D("0.64251") < c < D("0.64252"), f"{c:.10f}")

# Threshold: 2^22 F(n) < 2^n  <=>  (1-theta) n + 1.5 log2(1+n) > 22
def excess(n):
    return (1 - theta) * n + D(3) / 2 * log2(1 + n) - 22
first = next(n for n in range(1, 1000) if excess(n) > 0)
claim("2^22 F(n) < 2^n first at n=209", first == 209 and all(excess(n) > 0 for n in range(209, 5000)),
      f"excess(208)={excess(208):.5f} excess(209)={excess(209):.5f}")

# Lemma (1): a + 7.5 + 4 ln D <= 1.25(a+21), D=4.5(a+21)
g = lambda a: D(a) + D("7.5") + 4 * (D("4.5") * (D(a) + 21)).ln() - D("1.25") * (D(a) + 21)
claim("(1) moment inequality at a=0", g(0) < 0, f"slack {-g(0):.5f}")
claim("(1) derivative 1+4/(a+21) <= 1+4/21 < 1.25", 1 + D(4) / 21 < D("1.25"))
# Sum: sum_{j>=1} min(1, Dc/sqrt j)/j <= 3 + 2 ln Dc  (checked numerically at Dc=94.5)
Dc = 94.5
N = int(Dc * Dc)
s = sum(1.0 / j for j in range(1, N + 1)) + sum(Dc / j ** 1.5 for j in range(N + 1, 4 * 10 ** 6)) + 2 * Dc / sqrt(4 * 10 ** 6)
claim("sum min(1,D/sqrt j)/j <= 3+2 ln D at D=94.5", s <= 3 + 2 * log(Dc), f"{s:.4f} vs {3 + 2 * log(Dc):.4f}")
# Smoothing step: 1.25(a+21)/h = D/(2 sqrt(1+l)) with h = sqrt(1+l)/(2C)
claim("2*1.25*C = 4.5/2 with C=0.9", D("1.25") * 2 * D("0.9") == D("4.5") / 2)
ok = all((1 + l // 2) * (1 + l - l // 2) * 4 >= (1 + l) ** 2 for l in range(1, 10 ** 5))
claim("(1+m)(1+l-m) >= (1+l)^2/4, m=floor(l/2)", ok)

# Atom bound C=0.9 (HalfClock 2): (1+l) max_k pmf^2 < 0.81 for l>=1
pf = float(p)
worst = (0, 0.0)
for l in range(1, 20001):
    k = floor((l + 1) * pf)
    lp = lgamma(l + 1) - lgamma(k + 1) - lgamma(l - k + 1) + k * log(pf) + (l - k) * log(1 - pf)
    # confirm mode by neighbours
    for kk in (k - 1, k + 1):
        if 0 <= kk <= l:
            lq = lgamma(l + 1) - lgamma(kk + 1) - lgamma(l - kk + 1) + kk * log(pf) + (l - kk) * log(1 - pf)
            assert lq <= lp + 1e-12
    val = (1 + l) * exp(2 * lp)
    if val > worst[1]:
        worst = (l, val)
claim("(1+l) atom^2 < 0.81 for 1<=l<=20000", worst[1] < 0.81, f"max {worst[1]:.5f} at l={worst[0]}")
# Large-l analytic step: u in (1/2, 0.631*17/16], need 2*pi*0.81*u(1-u) >= 17/16
u = D("0.631") * 17 / 16
claim("HalfClock large-l: 2*3.14*0.81*u(1-u) > 17/16", 2 * D("3.14") * D("0.81") * u * (1 - u) > D(17) / 16)
claim("HalfClock large-l: u>1/2", p - (1 - p) / 16 > D("0.5"))

# (2) constant: 4.5^2 * C * 3^{3/2} < 95
k2 = D("4.5") ** 2 * D("0.9") * D(27).sqrt()
claim("4.5^2 C 3^1.5 < 95", k2 < 95, f"{k2:.4f}")
claim("6p<4, 7p<5, 2p/ln2<2", 6 * p < 4 and 7 * p < 5 and 2 * p / LN2 < 2,
      f"6p={6*p:.4f} 2p/ln2={2*p/LN2:.5f}")
# lattice sum
r6 = (-6 * p * rho.ln()).exp()
claim("rho^{-6p} < 7.62", r6 < D("7.62"), f"{r6:.6f}")
claim("-ln rho > 0.53", -rho.ln() > D("0.53"))
claim("(25-6p)*0.53 > 1 (so (c+f)rho^f decreasing)", (25 - 6 * p) * D("0.53") > 1)
claim("25-6p < 22", 25 - 6 * p < 22, f"{25-6*p:.5f}")
lat = 95 * 26 * D("7.62") * (22 / D("0.41") + D("0.59") / D("0.41") ** 2)
claim("95*26*7.62*(22/0.41+0.59/0.41^2) < 1,100,000", lat < 1100000, f"{lat:.1f}")
exact_lat = 95 * 26 * r6 * (22 / (1 - rho) + rho / (1 - rho) ** 2)
print(f"      (with exact rho: {exact_lat:.1f})")

# Section 2
claim("3 < 2 lambda", 3 < 2 * lam)
n = 128
Dmax = 9 + 2 * log2(1 + D(n) / 2) + D(n) / 15
claim("9+2log2(1+n/2)+n/15 < n/4 at n=128", Dmax < D(n) / 4, f"{Dmax:.4f} vs 32")
ok = all(9 + 2 * log(1 + m / 2, 2) + m / 15 < m / 4 for m in range(128, 200000))
claim("... and for 128<=n<200000", ok)
claim("(3/2)^128+2 < 0.01 ln2 2^96", D(3) ** 128 / D(2) ** 128 + 2 < D("0.01") * LN2 * D(2) ** 96)
claim("2^0.01 - 1 > 0.01 ln 2", D(2) ** D("0.01") - 1 > D("0.01") * LN2)
v = D("1.899")
S = 1 + D(2) ** (-v) * (1 + 2 / (v - 1)) + D(6) ** (1 - v) / (v - 1)
claim("1+2^-v(1+2/(v-1))+6^(1-v)/(v-1) < 2.1 at v=1.899", S < D("2.1"), f"{S:.5f}")
# exact sum over i for many n, with the true v
vt = float(2 * theta)
worstS = max(sum((1 + min(i, m - i)) ** -vt for i in range(6, m + 1)) for m in range(128, 3000, 7))
claim("exact sum_{i=6}^n (1+r_i)^{-2theta} < 2.1 (n<3000 sample)", worstS < 2.1, f"max {worstS:.5f}")
f1 = 1 + D(2) ** (-theta)
f2 = (D(4) / 3) ** D("1.5")
f3 = D(2) ** (-D("4.99") * theta)
claim("1+2^-theta < 1.52", f1 < D("1.52"), f"{f1:.5f}")
claim("(4/3)^1.5 < 1.54", f2 < D("1.54"), f"{f2:.5f}")
claim("2^-4.99theta < 0.0375", f3 < D("0.0375"), f"{f3:.6f}")
prod4 = D("1.52") * D("1.54") * D("0.0375") * D("2.1")
claim("1.52*1.54*0.0375*2.1 < 3/16", prod4 < D(3) / 16, f"{prod4:.5f} vs 0.1875")

# Section 3
claim("2.045 gamma0 < 1", D("2.045") * gamma0 < 1, f"{D('2.045')*gamma0:.6f}")
claim("2.045 p/26 < 1/16", D("2.045") * p / 26 < D(1) / 16)
claim("2.045 theta > 33/17", D("2.045") * theta > D(33) / 17, f"{D('2.045')*theta:.6f} vs {D(33)/17:.6f}")
claim("2.045*(17/50)/16 <= 1/15 (delta <= n/15 at j>=1)", D("2.045") * D(17) / 50 / 16 <= D(1) / 15)
bud = D(1100000) / (5 * 2 ** 19) + D(3) / 16 * D(50) / 17
claim("1.1e6/(5*2^19) + (3/16)(50/17) < 1", bud < 1, f"{bud:.6f}")
z = 5 * (1 + D(1) / 32) * D(2).sqrt()
claim("5 Z(1/2) < 8", z < 8, f"{z:.5f}")
# base cases
mx = max((1 + m) ** 1.5 * 2 ** ((1 - float(theta) - 1 / 16) * m) / (1 + m / 256) for m in range(0, 100000))
claim("j=0: 2^n <= 5*2^19 F(n) Z(n/16) for n<1e5", mx <= 5 * 2 ** 19, f"max ratio {mx:.2f}")
mx2 = max((1 + m) ** 1.5 * 2 ** ((1 - float(theta)) * m) for m in range(128))
claim("n<128: 2^n <= 2^19 F(n)", mx2 <= 2 ** 19, f"max 2^n/F(n) = 2^{log(mx2, 2):.3f}")
# J_* gives P <= 1/2
ok = True
for m in range(0, 10 ** 6, 37):
    J = ceil((D(max(1, m)) / 8).ln() / (D(50) / 17).ln()) if m > 8 else 0
    if D(m) / 16 * (D(17) / 50) ** J > D("0.5"):
        ok = False
claim("P_{J*(n)}(n) <= 1/2 (sampled n<1e6)", ok)
# CarrySpectrum's use at j=6
claim("0.34^6/16 < 0.000097", D("0.34") ** 6 / 16 < D("0.000097"), f"{D('0.34')**6/16:.8f}")

# Section 4 arithmetic (conditional part)
claim("26/0.41+0.59/0.41^2 < 68", 26 / D("0.41") + D("0.59") / D("0.41") ** 2 < 68)
claim("95*26*68 < 2^18", 95 * 26 * 68 < 2 ** 18)
claim("2^33+1+(3/16+24)2^22 < 2^34", 2 ** 33 + 1 + (D(3) / 16 + 24) * 2 ** 22 < 2 ** 34)
claim("theta/32 > 1/36", theta / 32 > D(1) / 36)
claim("1/20-1/64-1/36 > 1/160 and 1-theta>1/20", D(1)/20 - D(1)/64 - D(1)/36 > D(1)/160 and 1 - theta > D(1)/20)
claim("gamma0/32 < 1/64", gamma0 / 32 < D(1) / 64)
print("FAILURES:", fails)
