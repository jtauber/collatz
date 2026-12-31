"""Independent constant and identity checks for radius.md (Claude review).

Run:  uv run --offline --with mpmath python -B radius_constants.py
Nothing here is shared with Astra's code.
"""
import random
from mpmath import mp, mpf, sqrt, exp, sinh, pi, quad, inf, log, diff, gammainc

mp.dps = 40
kappa = log(3) / log(2)
beta = kappa - 1
sigma2 = kappa * beta
c_beta = 2 * kappa / (beta * sqrt(2 * pi * beta))


def chi3(x):
    """Density of chi-square with 3 degrees of freedom."""
    return sqrt(x) * exp(-x / 2) / sqrt(2 * pi)


print("1. The limiting constant")
closed = 3 * sqrt(3) / sqrt(2 * pi) * exp(mpf(-3) / 2)
mean_abs = quad(lambda x: abs(x - 3) * chi3(x), [0, 3, inf]) / 4
pos_part = quad(lambda x: (3 - x) * chi3(x), [0, 3]) / 2
print("   (3 sqrt3 / sqrt(2 pi)) e^{-3/2}       =", mp.nstr(closed, 30))
print("   (1/4) E|chi2_3 - 3|                     =", mp.nstr(mean_abs, 30))
print("   (1/2) E(3 - chi2_3)^+ (signed event)    =", mp.nstr(pos_part, 30))
assert abs(closed - mean_abs) < mpf(10) ** -30 and abs(closed - pos_part) < mpf(10) ** -30

print("2. m2 and d for terminal weights w(x) on x >= 0 (density proportional to w(x) x e^{-x^2/2})")


def m2(w, a=0, b=inf):
    num = quad(lambda x: w(x) * x**3 * exp(-x * x / 2), [a, b])
    den = quad(lambda x: w(x) * x * exp(-x * x / 2), [a, b])
    return num / den


cases = [
    ("free survival, w=1", m2(lambda x: 1), mpf(1) / 3),
    ("band w=1[x<=1]", m2(lambda x: 1, 0, 1), None),
    ("tail w=1[x>=1]", m2(lambda x: 1, 1, inf), mpf(0)),
    ("tail w=1[x>=2]", m2(lambda x: 1, 2, inf), mpf(-1)),
    ("pinned Z=0 (lowest)", mpf(0), mpf(1)),
    ("pinned Z^2=3", mpf(3), mpf(0)),
    ("pinned Z^2=6", mpf(6), mpf(-1)),
    ("half Z=0, half Z^2=6", (mpf(0) + 6) / 2, mpf(0)),
]
for name, mm, want in cases:
    d = 1 - mm / 3
    print(f"   {name:24s} m2 = {mp.nstr(mm, 15):>18s}   d = {mp.nstr(d, 15)}")
    if want is not None:
        assert abs(d - want) < mpf(10) ** -25
band = 1 - m2(lambda x: 1, 0, 1) / 3
band_closed = 1 - 2 * (1 - mpf(3) / 2 * exp(-mpf(1) / 2)) / (1 - exp(-mpf(1) / 2)) / 3
assert abs(band - band_closed) < mpf(10) ** -25
DBAND = band

print("3. f_B(h) = e^{-h/2} sinh(B sqrt h)/(B sqrt h)")


def f(B, h):
    if h == 0:
        return mpf(1)
    if B == 0:
        return exp(-h / 2)
    s = B * sqrt(h)
    return exp(-h / 2) * sinh(s) / s


def fseries(B, h, terms=60):
    # power series of sinh(v)/v in v^2 = B^2 h, times e^{-h/2}
    tot, t = mpf(0), mpf(1)
    for k in range(terms):
        tot += t
        t *= B * B * h / ((2 * k + 2) * (2 * k + 3))
    return exp(-h / 2) * tot


worst = 0
for B in [mpf(0), mpf("0.5"), mpf(1), mpf(3).sqrt(), mpf(2), mpf(6).sqrt(), mpf(3)]:
    d0 = diff(lambda h: fseries(B, h), 0)
    want = -(1 - B * B / 3) / 2
    worst = max(worst, abs(d0 - want))
print("   max |f_B'(0) + (1 - B^2/3)/2| over 7 values of B:", mp.nstr(worst, 5))
assert worst < mpf(10) ** -25

# sup over h >= 0 and B <= D of |f_B''(h)|, which bounds |f_B'(h) - f_B'(0)| / h
for D in (1, 2, 3):
    sup2 = 0
    for i in range(0, 13):
        B = mpf(D) * i / 12
        for jh in range(0, 161):
            h = mpf(jh) / 4
            sup2 = max(sup2, abs(diff(lambda t: fseries(B, t), h, 2)))
    print(f"   D={D}: max |f_B''(h)| on 0<=B<=D, 0<=h<=40 (grid) = {mp.nstr(sup2, 8)}")
# Beyond h = 40 Gaussian decay dominates: check |f_B'(h)| is tiny there for B <= 3.
tail = max(abs(diff(lambda t: fseries(mpf(3), t), mpf(h))) for h in (40, 60, 100, 200))
print("   max |f_3'(h)| for h in {40,60,100,200}:", mp.nstr(tail, 5))

print("4. The moving-endpoint main term equals the method-of-images kernel")
worst = 0
random.seed(1)
for _ in range(200):
    N = mpf(random.randint(100, 10**6))
    z = mpf(random.random() * 3) * sqrt(beta * N)
    x = mpf(random.random() * 4) * sqrt(beta * N)
    if z == 0 or x == 0:
        continue
    B = z / sqrt(beta * N)
    lhs = c_beta * z * N ** mpf(-1.5) * exp(-B * B / 2) * x * f(B, x * x / (beta * N))
    rhs = kappa / sqrt(2 * pi * beta * N) * (exp(-(x - z) ** 2 / (2 * beta * N)) - exp(-(x + z) ** 2 / (2 * beta * N)))
    worst = max(worst, abs(lhs / rhs - 1))
print("   max relative difference over 200 random (N,x,z):", mp.nstr(worst, 5))
assert worst < mpf(10) ** -30

print("5. Determinant expansion: xy(f(x^2/bN)-f(y^2/bN)) vs (1-B^2/3)F/(2 beta N), error / (F y^2/N^2)")
for D in (1, 2, 3):
    worst = 0
    random.seed(D)
    for _ in range(400):
        N = mpf(10**4)
        B = mpf(random.random() * D)
        y = mpf(random.random() * 8) * sqrt(beta * N)
        x = y * mpf(random.random())
        if x == 0 or y == 0 or x == y:
            continue
        F = x * y * (y * y - x * x)
        main = (1 - B * B / 3) * F / (2 * beta * N)
        exact = x * y * (f(B, x * x / (beta * N)) - f(B, y * y / (beta * N)))
        worst = max(worst, abs(exact - main) / (F * y * y / N**2))
    print(f"   D={D}: max ratio = {mp.nstr(worst, 6)} (bounded, as claimed)")

print("6. Endpoint second moment: Z^2 = z^2/(sigma^2 r) and z^2/(2 beta m) with m = kappa r agree")
r = mpf(10**6)
z = mpf(3).sqrt() * sqrt(sigma2 * r)
print("   z^2/(2 beta kappa r) =", mp.nstr(z * z / (2 * beta * kappa * r), 20), " Z^2/2 =", mp.nstr(z * z / (sigma2 * r) / 2, 20))

print("7. Dyadic split weights: sum_k (1-2^{-1/4}) 2^{-k/4} =",
      mp.nstr(sum((1 - mpf(2) ** mpf(-0.25)) * mpf(2) ** (-mpf(k) / 4) for k in range(2000)), 20))
print("   kappa =", mp.nstr(kappa, 20), " beta =", mp.nstr(beta, 20), " sigma^2 =", mp.nstr(sigma2, 20))
print("   d for band 1[Z<=1] =", mp.nstr(DBAND, 20))
print("PASS")
