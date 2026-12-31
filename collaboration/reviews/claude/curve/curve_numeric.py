"""Numerical illustration for curve.md (Claude's first review).  Independent of
the author's code.  Numerics only illustrate a limit; they prove nothing.

What it does
  1. Float DP for Q(j,a) = P(j,a) p^a q^(j-a) over all positive heights, j <= J.
     Cross-check against exact integer P(m,b) for m <= 3000.
  2. R(y) from its definition (sum of Q over 0 <= h < y), with the tail j > J
     estimated by the local law (7) averaged over phases:
        sum_{j>J} v_j(y) ~ (c/gamma) zeta(3/2, J+1) * int_0^y R(u) du,
     solved in closed form.  F(x) = beta R(x+gamma)/R(x).  Stability in J.
  3. Checks on the computed curve: qR(1)=1, (3), F = TF, (2), (4), monotonicity,
     jump at beta.
  4. Finite brackets r_s(x) <= F(x) <= U_s(x) by iterating T (Sec. 3).
  5. Tie ratios P(m,b+1)/P(m,b) against F({gamma b}): sign and size of the error.
  6. Empirical law of the tie ratios against the image of uniform measure on I.

Run:  uv run --offline --with numpy --with mpmath python -B curve_numeric.py
"""
import math
import os
import sys
import time
from fractions import Fraction

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
import mpmath as mp

mp.mp.dps = 40
GAM = mp.log(3) / mp.log(2)
BET = GAM - 1
g = float(GAM)
beta = float(BET)
p = float(1 / GAM)
q = float(1 - 1 / GAM)
c = float(1 / mp.sqrt(2 * mp.pi * (1 / GAM) * (1 - 1 / GAM)))
YMAX = 7.0
t0 = time.time()


def log(*a):
    print(*a)
    sys.stdout.flush()


# ------------------------------------------------------------------ 1. DP
def dp(J):
    """Return (heights, masses, tie data).  Low heights < YMAX only."""
    Q = np.zeros(J + 3)
    Q[0] = 1.0
    hs, ms = [0.0], [1.0]
    rows = {}  # m -> {a: Q(m,a)} for low heights (used for ties)
    for j in range(1, J + 1):
        new = q * Q
        new[1:] += p * Q[:-1]
        amin = math.floor(j / g) + 1          # h(j,a) > 0  iff  a > j/gamma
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
            d[a] = Q[a]
            a += 1
        rows[j] = d
    return np.array(hs), np.array(ms), rows


class Curve:
    def __init__(self, hs, ms, J):
        o = np.argsort(hs)
        self.h = hs[o]
        self.m = ms[o]
        self.kappa = c / g * float(mp.zeta(1.5, J + 1))
        self.cm = np.concatenate([[0.0], np.cumsum(self.m)])
        self.cw = np.concatenate([[0.0], np.cumsum(self.m * np.exp(-self.kappa * self.h))])

    def RJ(self, y):
        y = np.asarray(y, dtype=float)
        k = np.searchsorted(self.h, y, side="left")   # strict: h < y
        return np.where(y > 0, self.cm[k], 0.0)

    def R(self, y):
        """R_J(y) + sum_{h<y} Q_h (exp(kappa (y-h)) - 1)."""
        y = np.asarray(y, dtype=float)
        k = np.searchsorted(self.h, y, side="left")
        val = np.exp(self.kappa * y) * self.cw[k]
        return np.where(y > 0, val, 0.0)

    def Rplus(self, y):
        y = np.asarray(y, dtype=float)
        k = np.searchsorted(self.h, y, side="right")
        return np.exp(self.kappa * y) * self.cw[k]

    def F(self, x):
        return beta * self.R(np.asarray(x) + g) / self.R(x)

    def Fplus(self, x):
        return beta * self.Rplus(np.asarray(x) + g) / self.Rplus(x)


def exact_P_rows(M, wanted):
    """Exact P(m, b), P(m, b+1) at the rows in `wanted` (dict m -> b)."""
    out = {}
    row = {0: 1}
    for m in range(1, M + 1):
        new = {}
        # exact positivity cut: smallest b with 3^b > 2^m
        lo = math.floor(m / g) - 2
        lo = max(lo, 0)
        p2 = 2 ** m
        while 3 ** lo <= p2:
            lo += 1
        while lo > 0 and 3 ** (lo - 1) > p2:
            lo -= 1
        for b in range(lo, m + 1):
            new[b] = row.get(b, 0) + row.get(b - 1, 0)
        row = new
        if m in wanted:
            b = wanted[m]
            out[m] = (row.get(b, 0), row.get(b + 1, 0))
    return out


def ties_upto(M):
    """b with {gamma b} in I and m = floor(gamma b) <= M.  High precision."""
    res = []
    b = 1
    lo, hi = 1 - BET, 2 - 2 * BET
    while True:
        y = GAM * b
        m = int(mp.floor(y))
        if m > M:
            break
        x = y - m
        if lo < x < hi:
            res.append((m, b, g * b - m))   # same float formula as the stored atoms
        b += 1
    return res


# ------------------------------------------------------------------ run
Js = [5000, 10000, 20000, 40000]
curves = {}
rows_big = None
for J in Js:
    hs, ms, rows = dp(J)
    curves[J] = Curve(hs, ms, J)
    if J == Js[-1]:
        rows_big = rows
    log(f"DP to J={J}: {len(hs)} low-height atoms, kappa={curves[J].kappa:.3e}, "
        f"elapsed {time.time() - t0:.1f}s")
C = curves[Js[-1]]

log("\n== 2. stability of R and F in J (tail-corrected), and qR(1) = 1")
xs = np.array([0.1, 0.3, 0.5, beta, 0.7, 0.8, 1.0, 1.5, 2.0])
log("J        qR(1)-1        qR_J(1)-1 (no tail)   F(0.3)              F(0.7)")
for J in Js:
    Cj = curves[J]
    log(f"{J:6d}  {q * float(Cj.R(1.0)) - 1: .3e}     {q * float(Cj.RJ(1.0)) - 1: .3e}"
        f"          {float(Cj.F(0.3)):.12f}  {float(Cj.F(0.7)):.12f}")
grid = np.linspace(0.02, 3.0, 3000)
for J in Js[:-1]:
    dF = np.max(np.abs(curves[J].F(grid) - C.F(grid)))
    log(f"  max |F_J - F_{Js[-1]}| on (0.02, 3]: J={J}: {dF:.2e}")

log("\n== 3. checks on the computed curve (J = %d)" % Js[-1])
rng = np.random.default_rng(31)
xr = rng.uniform(0.01, 3.0, 20000)
res3 = C.R(xr) - p * C.R(xr - beta) - q * C.R(xr + 1)
log(f"(3)  max |R(x) - pR(x-beta) - qR(x+1)| / R(x) over 20000 random x: "
    f"{np.max(np.abs(res3) / C.R(xr)):.2e}")
Fl = np.where(xr - beta > 0, C.F(np.maximum(xr - beta, 1e-300)), np.inf)
with np.errstate(divide="ignore"):
    TF = (1 + C.F(xr + 1)) / (1 + 1 / Fl)
log(f"F = TF  max |F - TF| over the same x: {np.max(np.abs(C.F(xr) - TF)):.2e}")
xg = np.linspace(0.001, 6.9, 200000)   # atoms stored below YMAX = 7
Rg = C.R(xg - 1e-12)
lo_mu = np.max(xg / Rg)
hi_mu = np.min((xg + beta) / Rg)
log(f"(2)  max x/R(x) = {lo_mu:.6f} <= min (x+beta)/R(x) = {hi_mu:.6f}: {lo_mu <= hi_mu}")
Fg = C.F(xg[xg < 5.3])
Ustar = beta + beta * (g + beta) / xg[xg < 5.3]
log(f"(4)  min F - beta = {np.min(Fg - beta):.4e};  max F - U_* = {np.max(Fg - Ustar):.4e}")
log(f"     F nonincreasing on a {int((xg < 5.3).sum())}-point grid of (0, 5.3): {bool(np.all(np.diff(Fg) <= 1e-12))}")
EPS = 1e-11  # far below the atom spacing (about 1e-5 for j <= 40000), above float error
Fb = float(C.F(beta - EPS))
Fb1 = float(C.F(beta + 1 - EPS))
Fbp = float(C.F(beta + EPS))
log(f"F(beta) = {Fb:.10f}, 1 + F(beta+1) = {1 + Fb1:.10f}, F(beta+) = {Fbp:.10f}")
F0p = float(C.F(EPS))
Fb1p = float(C.F(beta + 1 + EPS))
log(f"F(0+) = {F0p:.10f};  (1 + F((beta+1)+))/(1 + 1/F(0+)) = {(1 + Fb1p) / (1 + 1 / F0p):.10f}")
log(f"F(1-beta) = {float(C.F(1 - beta - EPS)):.10f}, F(2-2beta) = {float(C.F(2 - 2 * beta - EPS)):.10f}")
log(f"population.md constants for comparison: ratio > 2.002 for x < beta, < 1.495 for x > beta")

log("\n== 4. finite brackets r_s(x) <= F(x) <= U_s(x) by iterating T")


def iterate(x, s, init):
    i = np.arange(s + 1)
    z = x + (s - i) - i * beta
    if init == "r":
        prev = np.where(z < 0, np.inf, 0.0)
    else:
        with np.errstate(divide="ignore"):
            prev = np.where(z <= 0, np.inf, beta + beta * (g + beta) / np.where(z > 0, z, 1))
    with np.errstate(divide="ignore", invalid="ignore"):
        for lev in range(1, s + 1):
            n = s - lev + 1
            i = np.arange(n)
            z = x + (s - lev - i) - i * beta
            left, right = prev[1:n + 1], prev[0:n]
            val = (1 + right) / (1 + 1 / left)
            prev = np.where(z <= 0, np.inf, val)
    return float(prev[0])


log("x        s      r_s(x)         F(x)           U_s(x)        sqrt(s)(U-r)  s(F-r)/log(s)  squeeze ok")
for x in [0.2, 0.5, 0.7, 1.3]:
    Fx = float(C.F(x))
    for s in [250, 1000, 4000]:
        r = iterate(x, s, "r")
        U = iterate(x, s, "U")
        b = math.floor((x + s) / g)
        sq = r >= (s - b) / (b + 1)
        log(f"{x:<7}{s:6d}  {r:.10f}  {Fx:.10f}  {U:.10f}   {math.sqrt(s) * (U - r):.4f}       "
            f"{s * (Fx - r) / math.log(s):.4f}        {sq and r <= Fx <= U}")

log("\n== 5. tie ratios against F(x), x = {gamma b}")
ties = ties_upto(Js[-1])
ties = [t for t in ties if t[0] >= 4]      # dates n >= 5; the tie at n = 2 has P(1,2) = 0
log(f"{len(ties)} ties with 4 <= m <= {Js[-1]} (dates 5 to {Js[-1] + 1})")
wanted = {m: b for (m, b, x) in ties if m <= 3000}
ex = exact_P_rows(3000, wanted)
worst = 0.0
for (m, b, x) in ties:
    if m in ex:
        P0, P1 = ex[m]
        rat_exact = Fraction(P1, P0)
        rr = rows_big[m]
        rat_dp = beta * rr.get(b + 1, 0.0) / rr[b]
        worst = max(worst, abs(rat_dp / float(rat_exact) - 1))
log(f"float DP ratio vs exact integer ratio, {len(wanted)} ties with m <= 3000: max rel diff {worst:.2e}")
log("exact ratios at the first ties (m, b, x, P(m,b+1)/P(m,b), F(x)):")
for (m, b, x) in ties[:8]:
    P0, P1 = ex[m]
    log(f"   {m:4d} {b:4d} {x:.6f}  {P1}/{P0} = {P1 / P0:.8f}   F(x) = {float(C.F(x - EPS)):.8f}")

M_arr = np.array([t[0] for t in ties], dtype=float)
B_arr = np.array([t[1] for t in ties])
X_arr = np.array([t[2] for t in ties])
RAT = np.array([beta * rows_big[t[0]][t[1] + 1] / rows_big[t[0]][t[1]] for t in ties])
FX = C.F(X_arr - EPS)       # left-continuous value F(x)
FXp = C.F(X_arr + EPS)      # right limit F(x+)
ERR = FX - RAT
log(f"min (F(x) - ratio) over all ties: {ERR.min():.3e}   (all positive: {bool(np.all(ERR > 0))})")
log(f"min (F(x+) - ratio) over all ties: {(FXp - RAT).min():.3e}")
log("err = F(x) - ratio.")
log("m-range          #ties   max err      max sqrt(m) err   max m err/log(2m)   max m err   mean m err")
edges = [10, 100, 300, 1000, 3000, 10000, 20000, 40001]
for lo_, hi_ in zip(edges[:-1], edges[1:]):
    sel = (M_arr >= lo_) & (M_arr < hi_)
    if not sel.any():
        continue
    e, mm = ERR[sel], M_arr[sel]
    log(f"[{lo_:5d},{hi_:5d})  {sel.sum():6d}   {e.max():.3e}    {np.max(np.sqrt(mm) * e):.4f}"
        f"            {np.max(mm * e / np.log(2 * mm)):.4f}             {np.max(mm * e):.4f}     {np.mean(mm * e):.4f}")

# local mass (7) at the ties
Q0 = np.array([rows_big[t[0]][t[1]] for t in ties])
loc = M_arr ** 1.5 * Q0 / (c * C.R(X_arr - EPS)) - 1
log("(7) at ties: m-range, max |m^1.5 Q/(c R) - 1|, max sqrt(m)*|.|")
for lo_, hi_ in zip(edges[:-1], edges[1:]):
    sel = (M_arr >= lo_) & (M_arr < hi_)
    if sel.any():
        log(f"   [{lo_:5d},{hi_:5d})  {np.max(np.abs(loc[sel])):.3e}   "
            f"{np.max(np.sqrt(M_arr[sel]) * np.abs(loc[sel])):.4f}")

# jumps from (6)
A = Q0
JUMP = A / (C.R(X_arr - EPS) + A) * ERR
JUMP_direct = FX - FXp
log(f"jump identity (6): max |(F(x)-F(x+)) - A/(R+A)(F(x)-ratio)| / jump = "
    f"{np.max(np.abs(JUMP_direct - JUMP) / JUMP):.2e}")
log("jump at tie phases from (6): m-range, max m^2 jump, max m^2.5 jump/log(2m)")
for lo_, hi_ in zip(edges[:-1], edges[1:]):
    sel = (M_arr >= lo_) & (M_arr < hi_)
    if sel.any():
        mm = M_arr[sel]
        log(f"   [{lo_:5d},{hi_:5d})  {np.max(mm ** 2 * JUMP[sel]):.4e}   "
            f"{np.max(mm ** 2.5 * JUMP[sel] / np.log(2 * mm)):.4e}")

log("\n== 6. empirical law of the tie ratios against F_*(uniform on I)")
xI = np.linspace(1 - beta, 2 - 2 * beta, 400001)[1:-1]
FI = np.sort(C.F(xI))


def G(y):
    return np.searchsorted(FI, y, side="right") / len(FI)


log("KS = sup distance of distribution functions; W1 = Wasserstein-1 distance.")
log("N ties (m <= M)        KS(ratios, law)  KS(F(phases), law)   W1(ratios, law)  W1(F(phases), law)")
QI = FI  # sorted values of F on a uniform grid of I = quantile function of the law


def w1(v):
    v = np.sort(v)
    N = len(v)
    u = (np.arange(N) + 0.5) / N
    qv = QI[np.minimum((u * len(QI)).astype(int), len(QI) - 1)]
    return float(np.mean(np.abs(v - qv)))


for Mmax in [300, 1000, 4000, 16000, 40000]:
    sel = M_arr <= Mmax
    for name, vals in [("ratios", RAT[sel]), ("phases", FX[sel])]:
        v = np.sort(vals)
        N = len(v)
        Gv = G(v)
        emp_hi = np.arange(1, N + 1) / N
        emp_lo = np.arange(0, N) / N
        ks = max(np.max(np.abs(emp_hi - Gv)), np.max(np.abs(emp_lo - Gv)))
        if name == "ratios":
            ks_r, w_r = ks, w1(vals)
        else:
            ks_p, w_p = ks, w1(vals)
    log(f"{int(sel.sum()):6d} (M={Mmax:5d})        {ks_r:.4f}           {ks_p:.4f}               {w_r:.2e}         {w_p:.2e}")
frac_hi = np.mean(X_arr < beta)
log(f"fraction of ties with x < beta: {frac_hi:.4f} (limit (2beta-1)/(1-beta) = 0.4094)")
log(f"ratios at ties with x < beta lie in [{RAT[X_arr < beta].min():.6f}, {RAT[X_arr < beta].max():.6f}]")
log(f"ratios at ties with x > beta lie in [{RAT[X_arr > beta].min():.6f}, {RAT[X_arr > beta].max():.6f}]")
log(f"elapsed {time.time() - t0:.1f}s")
