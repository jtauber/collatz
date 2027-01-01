"""Survivor paper Part VI, one band (b = 1, d = 2): independent numerical check (Claude, 1 Jan 2027).
F(a) = (c/2) * integral |P_2 + a P_1| d(chi^2_3), c = 1/20, P_1 = x - 3, P_2 = x^2 - 10x + 15,
computed by direct Gauss-Legendre quadrature in x = s^2 (no closed-form antiderivatives), split at the roots.
Then the table of Part VI §6 (solve F(rho a) = F(a)), the constants in (3), (4), (6), (7),
and (6), (7) tested directly from M at small rho and small 1 - rho."""
import math
c = 0.05
def gl(n):  # Gauss-Legendre nodes and weights on [-1, 1] by Newton's method
    xs, ws = [], []
    for i in range(1, n + 1):
        x = math.cos(math.pi * (i - 0.25) / (n + 0.5))
        for _ in range(100):
            p0, p1 = 1.0, x
            for k in range(2, n + 1): p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1); dx = p1 / dp; x -= dx
            if abs(dx) < 1e-16: break
        xs.append(x); ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws
NX, NW = gl(60)
def integ(f, lo, hi, pieces=8):   # integral over s in [lo, hi]
    tot = 0.0; h = (hi - lo) / pieces
    for p in range(pieces):
        a = lo + p * h
        tot += sum(w * f(a + h * (x + 1) / 2) for x, w in zip(NX, NW)) * h / 2
    return tot
dens = lambda x: math.sqrt(x / (2 * math.pi)) * math.exp(-x / 2)      # chi^2_3 density
def roots(a):
    s = math.sqrt((a - 4)**2 + 24); return (10 - a - s) / 2, (10 - a + s) / 2
def F(a):
    x, y = roots(a); R = lambda t: t * t - 10 * t + 15 + a * (t - 3)
    g = lambda s: abs(R(s * s)) * dens(s * s) * 2 * s                  # dx = 2 s ds
    S = 12.0                                                            # x up to 144; tail below 1e-28
    cuts = [0.0] + [math.sqrt(z) for z in (x, y) if z > 0] + [S]
    return c / 2 * sum(integ(g, cuts[i], cuts[i + 1]) for i in range(len(cuts) - 1))
def golden(f, lo, hi):
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        if f(m1) < f(m2): hi = m2
        else: lo = m1
    return (lo + hi) / 2
def bisect(f, lo, hi):
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0): lo, flo = mid, f(mid)
        else: hi = mid
    return (lo + hi) / 2
F0 = F(0.0); ast = golden(F, 0.0, 10.0); Fast = F(ast)
a0 = bisect(lambda a: F(a) - F0, ast, 20.0)
print("F(0) = %.10f   a_* = %.8f   F(a_*) = %.10f   a_0 = %.8f" % (F0, ast, Fast, a0))
def opt(rho):  # the one-band optimiser: F(rho a) = F(a), a_* < a < a_*/rho
    a = bisect(lambda a: F(rho * a) - F(a), ast, min(ast / rho, 50.0)); return a, F(a)
print(" m/j     coef at m     coef at j    worst scaled TV")
for rho in (0.001, 0.1, 0.25, 0.5, 0.75, 0.9, 0.999):
    a, v = opt(rho); print(" %.3f  %.8f  %.8f  %.8f" % (rho, a, rho * a, v))
h = 1e-4
d1 = lambda a: (F(a + h) - F(a - h)) / (2 * h); d2 = lambda a: (F(a + h) - 2 * F(a) + F(a - h)) / h**2
A = -d1(0.0) * a0; lam = -d1(0.0) / d1(a0); qs = 0.5 * d2(0.0) * a0**2; B = ast**2 * d2(ast) / 8
print("A = %.8f (paper 0.11432753)   B = %.8f (paper 0.01094569)   lambda A + q_* = %.8f (paper 0.15269772)" % (A, B, lam * A + qs))
print("(6) directly: (M(rho) - F0 + A rho)/rho^2")
for rho in (0.04, 0.02, 0.01, 0.005):
    print("   rho = %.3f  %.6f" % (rho, (opt(rho)[1] - F0 + A * rho) / rho**2))
print("(7) directly: (M(1-e) - F(a_*))/e^2 - B, divided by e  (should tend to B)")
for e in (0.04, 0.02, 0.01, 0.005):
    print("   e = %.3f  %.6f" % (e, ((opt(1 - e)[1] - Fast) / e**2 - B) / e))
