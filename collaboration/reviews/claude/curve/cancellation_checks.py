"""Checks of the Sec. 7 machinery of curve.md (Claude's first review).
Independent of the author's code.  Numerics illustrate; they prove nothing.

  (a) the integral identity and its primitive (mpmath);
  (b) m * sum_j K_m(j) stays bounded (the "constant component");
  (c) the floor/ceiling formula for f*_y and identity (11), exactly for the
      truncated objects (R_J, v_j for j <= J, lambda_J), where (11) is again an
      identity because sum_j C_j = 0 by construction;
  (d) centred sums of B_x along t0 + l p, divided by sqrt(J);
  (e) (10) at tie heights: [m^1.5 Q/c - R(x)] - c sum_j K_m(j) f*_x({pj}),
      scaled by m/log(2m), using the tail-corrected R of curve_numeric.py;
  (f) the cancelled sum sum_j K_m(j) B_x({pj}), scaled by m/log(2m).

Run:  uv run --offline --with numpy --with mpmath python -B cancellation_checks.py
"""
import math
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 30
GAM = mp.log(3) / mp.log(2)
g = float(GAM)
beta = g - 1
p = 1 / g
q = 1 - p
c = 1 / math.sqrt(2 * math.pi * p * q)
YMAX = 7.0


def log(*a):
    print(*a)
    sys.stdout.flush()


# (a) -------------------------------------------------------------------
I1 = mp.quad(lambda t: t ** (-1.5) * ((1 - t) ** (-0.5) - 1), [0, 0.5, 1])
I2 = mp.quad(lambda t: t ** (-1.5), [1, mp.inf])
prim = lambda t: 2 * (1 - mp.sqrt(1 - t)) / mp.sqrt(t)
dprim = max(abs(mp.diff(prim, t) - t ** (-1.5) * ((1 - t) ** (-0.5) - 1))
            for t in [mp.mpf("0.01"), mp.mpf("0.3"), mp.mpf("0.77"), mp.mpf("0.99")])
log(f"(a) int_0^1 t^-1.5((1-t)^-0.5 - 1) dt = {mp.nstr(I1, 20)};  int_1^inf t^-1.5 dt = {mp.nstr(I2, 20)}")
log(f"    primitive 2(1-sqrt(1-t))/sqrt(t): max |derivative - integrand| at 4 points = {mp.nstr(dprim, 3)}")


# (b) -------------------------------------------------------------------
def sumK(m):
    j = np.arange(1, m, dtype=float)
    s = np.sum(j ** -1.5 * ((1 - j / m) ** -0.5 - 1))
    return s - float(mp.zeta(1.5, m))


log("(b) m * sum_j K_m(j):")
for m in [10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7]:
    log(f"    m = {m:>9d}: {m * sumK(m): .6f}")


# DP ---------------------------------------------------------------------
def dp(J):
    Q = np.zeros(J + 3)
    Q[0] = 1.0
    hs, ms, js = [0.0], [1.0], [0]
    rows = {}
    for j in range(1, J + 1):
        new = q * Q
        new[1:] += p * Q[:-1]
        amin = math.floor(j / g) + 1
        new[:amin] = 0.0
        new[j + 1:] = 0.0
        Q = new
        d = {}
        a = amin
        while a <= j:
            h = g * a - j
            if h >= YMAX:
                break
            hs.append(h)
            ms.append(Q[a])
            js.append(j)
            d[a] = Q[a]
            a += 1
        rows[j] = d
    return np.array(hs), np.array(ms), np.array(js), rows


class Rfun:
    """R as a sum of atoms, optionally with the tail correction of curve_numeric.py."""

    def __init__(self, h, m, kappa=0.0):
        o = np.argsort(h)
        self.h, self.m = h[o], m[o]
        self.kappa = kappa
        self.cw = np.concatenate([[0.0], np.cumsum(self.m * np.exp(-kappa * self.h))])

    def __call__(self, y):
        y = np.asarray(y, dtype=float)
        k = np.searchsorted(self.h, y, side="left")
        return np.where(y > 0, np.exp(self.kappa * y) * self.cw[k], 0.0)


def fstar(R, y, t):
    """sum over integers i with 0 < gamma(i - t) < y of R(gamma(i - t)); t in [0,1)."""
    t = np.asarray(t, dtype=float)
    out = np.zeros_like(t)
    for i in range(0, int(y / g) + 3):
        u = g * (i - t)
        ok = (u > 0) & (u < y)
        out += np.where(ok, R(np.where(ok, u, 1.0)), 0.0)
    return out


# (c) -------------------------------------------------------------------
J0 = 3000
h, m_, jj, rows = dp(J0)
RJ = Rfun(h, m_)
x = 0.6
lam = float(RJ(x + g) / RJ(x))
# v_j(y) for the truncated objects
vx = np.bincount(jj[(h >= 0) & (h < x)], weights=m_[(h >= 0) & (h < x)], minlength=J0 + 1)
vxg = np.bincount(jj[(h >= 0) & (h < x + g)], weights=m_[(h >= 0) & (h < x + g)], minlength=J0 + 1)
C = vxg - lam * vx
log(f"(c) J = {J0}, x = {x}: sum_j C_j = {C.sum():.2e} (zero by construction)")
rng = np.random.default_rng(7)
ts = rng.uniform(0, 1, 400)
# floor/ceiling formula for f*_y
for y in [x, x + g]:
    sel = (h >= 0) & (h < y)
    direct = fstar(RJ, y, ts)
    formula = np.array([np.sum(m_[sel] * (np.ceil(t + y / g) - 1 - np.floor(t + h[sel] / g))) for t in ts])
    log(f"    f*_y by definition vs floor/ceiling formula, y = {y:.4f}: max diff {np.max(np.abs(direct - formula)):.2e}")
B = fstar(RJ, x + g, ts) - lam * fstar(RJ, x, ts)
jv = np.arange(1, J0 + 1)
S = np.array([np.sum(C[1:] * (np.mod(t - p * jv, 1.0) - t)) for t in ts])
const = B - S
tt = (np.arange(200000) + 0.5) / 200000
meanB = float(np.mean(fstar(RJ, x + g, tt) - lam * fstar(RJ, x, tt)))
log(f"    B_x(t) - sum_j C_j({{t-pj}} - {{t}}) over 400 random t: spread {const.max() - const.min():.2e}, "
    f"value {const.mean():.8f}; int_0^1 B_x = {meanB:.8f} (grid of 2e5)")

# (d) ---------------------------------------------------------------------
log("(d) centred sums of B_x along t0 + l p (J terms), max over 200 starts, divided by sqrt(J):")
starts = rng.uniform(0, 1, 200)
for Jw in [10, 100, 1000, 10000]:
    worst = 0.0
    for t0 in starts:
        tl = np.mod(t0 + p * np.arange(Jw), 1.0)
        Bl = fstar(RJ, x + g, tl) - lam * fstar(RJ, x, tl)
        worst = max(worst, abs(np.sum(Bl - meanB)))
    bound = np.sum(np.abs(C[1:]) * np.minimum(jv, Jw))
    log(f"    J = {Jw:6d}: max |sum| / sqrt(J) = {worst / math.sqrt(Jw):.4f};  "
        f"note's bound sum |C_j| min(j,J) / sqrt(J) = {bound / math.sqrt(Jw):.4f}")

# (e), (f) -----------------------------------------------------------------
J1 = 40000
h, m_, jj, rows = dp(J1)
kappa = c / g * float(mp.zeta(1.5, J1 + 1))
Rt = Rfun(h, m_, kappa)


def Ksum(mm, fvals_fun, jmax_factor=40):
    """sum_{j>=1} K_m(j) * fvals({pj}); j up to jmax explicitly, mean beyond."""
    jmax = jmax_factor * mm
    total = 0.0
    step = 500000
    for lo in range(1, jmax + 1, step):
        j = np.arange(lo, min(lo + step, jmax + 1), dtype=float)
        K = np.where(j < mm, j ** -1.5 * ((1 - np.minimum(j, mm - 1) / mm) ** -0.5 - 1), -j ** -1.5)
        total += float(np.sum(K * fvals_fun(np.mod(p * j, 1.0))))
    return total


log("(e) identity (10) at tie heights; (f) the cancelled sum in Sec. 7")
log("    m       x        [m^1.5Q/c - R(x)]   c*sum K f*_x      diff*m/log(2m)   sum K B_x * m/log(2m)  sum K f*_x * m")
tt = (np.arange(400000) + 0.5) / 400000
picked = []
b = 1
targets = [500, 1000, 2000, 5000, 10000, 20000, 39000]
lo, hi = 1 - beta, 2 - 2 * beta
for T in targets:
    b = int(T / g)
    while True:
        mm = int(math.floor(g * b))
        xx = g * b - mm
        if lo < xx < hi:
            break
        b += 1
    picked.append((mm, b, xx))
for (mm, b, xx) in picked:
    xe = xx - 1e-11
    Rx = float(Rt(xe))
    lhs = mm ** 1.5 * rows[mm][b] / c - Rx
    fx = lambda t, y=xe: fstar(Rt, y, t)
    mean_fx = float(np.mean(fx(tt)))
    tail = -mean_fx * float(mp.zeta(1.5, 40 * mm + 1))
    ks_f = Ksum(mm, fx)
    rhs = c * (ks_f + tail)
    lamt = float(Rt(xe + g)) / Rx
    Bf = lambda t, y=xe, l=lamt: fstar(Rt, y + g, t) - l * fstar(Rt, y, t)
    meanBt = float(np.mean(Bf(tt)))
    sB = Ksum(mm, Bf) - meanBt * float(mp.zeta(1.5, 40 * mm + 1))
    log(f"  {mm:6d}  {xx:.5f}   {lhs: .6e}      {rhs: .6e}    {(lhs - rhs) * mm / math.log(2 * mm): .4f}"
        f"          {sB * mm / math.log(2 * mm): .4f}               {(ks_f + tail) * mm: .4f}")
log("note: R in (e)-(f) carries the tail estimate of curve_numeric.py, so (11) holds only approximately there.")
