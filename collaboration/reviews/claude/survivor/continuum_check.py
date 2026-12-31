"""Continuum (r -> infinity first) check of survivor.md (1) for b = 1, 2.

In the diffusive limit a pin with label y is the Bessel-3 bridge on [0,1]
ending at radius sqrt(y), the Doob law is Bessel-3 from 0, and the scaled
prefix variable is Z = R_t^2 / t ~ chi^2_3.  The likelihood of the time-t
marginal of the pin relative to the free law is exactly

    L_y(Z) = (1-t)^{-3/2} exp(-t(y+Z)/(2(1-t))) sinh(u)/u,
    u = sqrt(t Z y)/(1-t).

For a mixture of atoms the TV distance is (1/2) E_gamma |sum w_i L_{y_i} - 1|.
We minimise over b atoms (positions and weights) and compare TV/t^{2b} with
the constants of the note, and the Gauss-rule mixture with the
"simultaneous" constant (c/2) int |P_d| dgamma.  Standard library only.
"""
from math import exp, expm1, log, log1p, sqrt, pi, sinh
import time

T0 = time.time()


def log_sinhc(u):
    if u < 0.5:
        u2 = u * u
        return log1p(u2 / 6 * (1 + u2 / 20 * (1 + u2 / 42 * (1 + u2 / 72 * (1 + u2 / 110)))))
    return log(sinh(u) / u)


def Lm1(y, Z, t):
    """L_y(Z) - 1 with full relative precision."""
    u = sqrt(t * Z * y) / (1 - t)
    lg = -1.5 * log1p(-t) - t * (y + Z) / (2 * (1 - t)) + log_sinhc(u)
    return expm1(lg)


# Gauss-Legendre-free composite Simpson on v = sqrt(Z), Z up to 100.
NPTS = 24000
VMAX = 10.0
H = VMAX / NPTS
NODES = []
for i in range(NPTS + 1):
    v = i * H
    wsimp = 1 if i in (0, NPTS) else (4 if i % 2 else 2)
    # dgamma = sqrt(2/pi) v^2 e^{-v^2/2} dv
    NODES.append((v * v, wsimp * H / 3 * sqrt(2 / pi) * v * v * exp(-v * v / 2)))


def tv(atoms, t):
    """atoms: list of (y, w) with sum w = 1."""
    s = 0.0
    for Z, wt in NODES:
        if wt == 0.0:
            continue
        e = 0.0
        for y, w in atoms:
            e += w * Lm1(y, Z, t)
        s += wt * abs(e)
    return s / 2


def mean_check(t):
    # E_gamma[L_y - 1] should vanish for every y
    return max(abs(sum(wt * Lm1(y, Z, t) for Z, wt in NODES)) for y in (0.5, 3.0, 9.0))


def golden(f, lo, hi, iters=60):
    g = (sqrt(5) - 1) / 2
    x1, x2 = hi - g * (hi - lo), lo + g * (hi - lo)
    f1, f2 = f(x1), f(x2)
    for _ in range(iters):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - g * (hi - lo)
            f1 = f(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + g * (hi - lo)
            f2 = f(x2)
    x = (lo + hi) / 2
    return x, f(x)


def nelder_mead(f, x0, steps, iters=400, tol=1e-15):
    n = len(x0)
    pts = [x0[:]] + [[x0[k] + (steps[k] if k == i else 0) for k in range(n)] for i in range(n)]
    vals = [f(p) for p in pts]
    for _ in range(iters):
        order = sorted(range(n + 1), key=lambda i: vals[i])
        pts = [pts[i] for i in order]
        vals = [vals[i] for i in order]
        if abs(vals[-1] - vals[0]) <= tol * max(abs(vals[0]), 1e-300):
            break
        cen = [sum(p[k] for p in pts[:-1]) / n for k in range(n)]
        xr = [cen[k] + (cen[k] - pts[-1][k]) for k in range(n)]
        fr = f(xr)
        if fr < vals[0]:
            xe = [cen[k] + 2 * (cen[k] - pts[-1][k]) for k in range(n)]
            fe = f(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            pts[-1], vals[-1] = xr, fr
        else:
            xc = [cen[k] + 0.5 * (pts[-1][k] - cen[k]) for k in range(n)]
            fc = f(xc)
            if fc < vals[-1]:
                pts[-1], vals[-1] = xc, fc
            else:
                for i in range(1, n + 1):
                    pts[i] = [pts[0][k] + 0.5 * (pts[i][k] - pts[0][k]) for k in range(n)]
                    vals[i] = f(pts[i])
    i = min(range(n + 1), key=lambda i: vals[i])
    return pts[i], vals[i]


print("quadrature check: max |E_gamma[L_y - 1]| at t=0.02:", f"{mean_check(0.02):.2e}")

print("\nb = 1 (one atom).  Expected limits: optimal 0.1400451838, at y=3 0.1750764498")
for t in (0.04, 0.02, 0.01, 0.005):
    y, val = golden(lambda y: tv([(y, 1.0)], t), 2.0, 4.5)
    at3 = tv([(3.0, 1.0)], t)
    print(f"  t={t:<6} optimal TV/t^2={val/t**2:.7f} at y={y:.5f} (y-3)/t={(y-3)/t:.4f};"
          f"  y=3: TV/t^2={at3/t**2:.7f}")

print("\nb = 2 (two atoms).  Expected limits: optimal 0.0168115675, Gauss rule 0.0535473847")
r10 = sqrt(10)
yg = (5 - r10, 5 + r10)
# Gauss weights: w_- = (y_+ - 3)/(y_+ - y_-)
wg = ((yg[1] - 3) / (yg[1] - yg[0]), (3 - yg[0]) / (yg[1] - yg[0]))
prev = None
for t in (0.08, 0.04, 0.02):
    gauss = tv([(yg[0], wg[0]), (yg[1], wg[1])], t)

    def obj(x):
        y1, y2, w = x
        if not (0 < y1 < y2 and 0 < w < 1):
            return 1.0
        return tv([(y1, w), (y2, 1 - w)], t)

    start = prev if prev else [yg[0], yg[1], wg[0]]
    x, val = nelder_mead(obj, start, [0.05, 0.1, 0.01], iters=300)
    x, val = nelder_mead(obj, x, [0.005, 0.01, 0.001], iters=300)
    prev = x
    print(f"  t={t:<5} optimal TV/t^4={val/t**4:.7f} at y=({x[0]:.4f},{x[1]:.4f}) w={x[2]:.4f};"
          f"  Gauss rule TV/t^4={gauss/t**4:.7f}")

print(f"\ntotal time {time.time()-T0:.0f}s")
