"""Independent high-precision checks of the constants in CrossingWindow.md.

Claude (review subagent), 31 December 2026. Shares no code with crossing_audit.py.
Run from this folder:  uv run --offline --with mpmath python -B numerics.py
All quantities that involve n = e^L are handled in log space at 80 digits.
"""
import time
from mpmath import mp, mpf, log, exp, sqrt, ceil, floor, cos, pi, inf

mp.dps = 80
T0 = time.time()
FAIL = []


def ok(cond, label):
    if not cond:
        FAIL.append(label)
        print("FAIL", label)


p = log(2) / log(3)
lam = 1 / p
rho = (1 - p) / p
theta = -(p * log(p) + (1 - p) * log(1 - p)) / log(2)
g0 = -p * log(rho) / log(2)
print("p      =", mp.nstr(p, 20))
print("rho    =", mp.nstr(rho, 20))
print("theta  =", mp.nstr(theta, 20))
print("gamma0 =", mp.nstr(g0, 20))

# ---------------------------------------------------------------- section 2.1
c72 = 72 / log(3) ** 2
print("72/(log 3)^2 =", mp.nstr(c72, 12))
ok(c72 + 1 < 100, "(1) constant")
# E-parameter: log(d/(m log3) + 1/log3) + loglog3 + 0.4 <= log(2n+1) + 0.4 <= L + 2
# since d <= 2n and m >= 1; also 10 log 3 <= L + 2.
for L in (mpf(10) ** 5, mpf(10) ** 6, mpf(10) ** 9):
    lhs = L + log(2 + exp(-L)) + mpf("0.4")
    ok(lhs <= L + 2 and 10 * log(3) <= L + 2, "(1) E bound")

# ---------------------------------------------------------------- section 1 and 3 scales


def scale(L):
    L = mpf(L)
    B = 2 * ceil(5000 * (L + 2) ** 2)
    W = L / log(B)
    K = min(2 * L / 5, W ** 2 / 1000)
    Ts = W * K / 275
    t = max(0, int(floor(Ts - 2 * L)))
    return B, W, K, Ts, t


def blocks(L, a, b):
    """Exact number of blocks R0 B^k with B R <= X^b, R0 = 2 ceil(X^a / 2).
    log R0 = aL/1000 + eps with 0 <= eps < 2 X^{-a}; check floor at both ends."""
    B, W, _, _, _ = scale(L)
    top = b * L / 1000
    lo = floor((top - a * L / 1000 - 2 * exp(-a * L / 1000)) / log(B))
    hi = floor((top - a * L / 1000) / log(B))
    assert lo == hi
    return int(hi), W


grid = [mpf(10) ** 5 * (mpf(11) / 10) ** k for k in range(0, 200, 3)] + [mpf(10) ** e for e in (8, 10, 12, 16, 20)]
worst = {}
for L in grid:
    B, W, K, Ts, t = scale(L)
    lX = L / 1000                       # log X
    m = int(ceil(L))
    ok(W > 3000, "W > 3000")
    ok(K > 9000, "K* > 9000")
    ok(lX > log(100) + 7 * log(L), "X > 100 L^7")
    ok(log(B) < lX, "B < X")
    ok(950 * lX + log(1 + 2 * exp(-950 * lX)) < L - log(6), "X^950 + 2 < n/6")
    for (a, b, need) in ((600, 950, mpf("0.349")), (150, 270, mpf("0.119")), (5, 55, mpf("0.049"))):
        nb, _ = blocks(L, a, b)
        ok(nb >= (b - a) * W / 1000 - 2 and nb >= need * W and nb <= L, ("blocks", a, b))
        worst[(a, b)] = min(worst.get((a, b), inf), nb / W)
    # Fact 1: g/2 = floor(R/(2m)) >= R/(2m) - 1 >= X^580 (outer), X^130 (middle), and g >= L^4
    for (a, gain) in ((600, 580), (150, 130)):
        lhs = a * lX - log(2 * m)                     # log(R/(2m)) at the smallest R
        ok(lhs > gain * lX + log(2), ("Fact 1 gain", a))  # R/(2m) - 1 >= X^gain with room
        ok(lhs > 4 * log(L), ("Fact 1 g >= L^4", a))
    # Fact 2: (X^b/2 + 1) * 2 * 2/sqrt(1+X^a) <= 10 X^{b - a/2} for (a,b) = (130,60), (580,280)
    for (a, b) in ((130, 60), (580, 280)):
        lhs = log(exp(b * lX) / 2 + 1) + log(4) - (a * lX) / 2
        ok(lhs <= log(10) + (b - a / mpf(2)) * lX, ("Fact 2", a, b))
    # section 3.1: inner blocks fit in middle block; (B-1)/2 > 200(L+2)^2; offsets in [2X, D/10]
    ok((B - 1) / 2 > 200 * (L + 2) ** 2, "inner contradiction")
    ok(55 * lX < 150 * lX + log(B) - log(2), "inner blocks fit (X^55 <= B R'/2)")
    ok(log(2) + lX <= 5 * lX and 55 * lX - log(B) <= 60 * lX - log(10), "inner offsets")
    ok(mpf("0.049") > mpf("0.04"), "inner count")
    # section 3.2: crossing by BR/2 on regular paths: BR/4 - R/2 > 100(L+2)^2(2R+1), any R >= X^600
    ok(B / 4 - mpf(1) / 2 > 100 * (L + 2) ** 2 * (2 + exp(-600 * lX)), "outer crossing by BR/2")
    ok(270 * lX + log(2) < 600 * lX + log(B), "middle blocks fit before BR")
    ok(150 * lX >= lX + log(2) and log(2) + 270 * lX - log(B) <= 280 * lX - log(10), "middle offsets")
    ok(2 * K <= 4 * L / 5 and 4 * L / 5 < m, "2K* < m")
    ok(B / 4 > 400 * (L + 2) ** 2, "middle crossing by BR'/2")
    ok(mpf("0.119") * mpf("0.02") * W ** 2 > 2 * K, "middle count > 2K*")
    # (6): n^2 e^{-2L^2} + m(10 X^-10 + 10 L m X^-5) <= X^-4.5   (in log space, relative to X^-4.5)
    terms = [2 * L - 2 * L ** 2 + mpf("4.5") * lX,
             log(10 * m) - mpf("5.5") * lX,
             log(10 * L * m * m) - mpf("0.5") * lX]
    ok(sum(exp(v) for v in terms) <= 1, "(6)")
    # (7)
    r1 = exp(-mpf("4.5") * lX + K / 94)
    r2 = exp(-(K - 1) / 92 + K / 94)
    ok(r1 < mpf(1) / 2 and r2 < mpf(1) / 2, "(7)")
    worst["(7) r1"] = max(worst.get("(7) r1", 0), r1)
    worst["(7) r2"] = max(worst.get("(7) r2", 0), r2)
    # final step of (C): exp(-0.349 W K/94) <= e^{-T*};  L exp(-0.03 X^600) <= e^{-T*}
    ok(mpf("0.349") * W * K / 94 >= Ts, "(C) block product")
    ok(log(L) - mpf("0.03") * exp(600 * lX) <= -Ts and Ts < L ** 2, "(C) excluded prefixes")
    # section 4
    if t >= 1:
        s = 2 * t
        ok(log(8) + (2 * log(2) + 2) * Ts <= L ** 2, "degree <= e^{L^2}")
        ok(s <= L ** 2 and s <= 2 * Ts, "s range")
        # 2^{-k} <= 1/R for k >= n/2: (e^L/2) log 2 >= log(e^{T*} + 1)
        ok(exp(L) / 2 * log(2) > Ts + 1, "2^-k <= 1/R")
        R = ceil(exp(Ts))
        ok(3 + log(2 * R ** 2) <= 6 + 2 * Ts, "harmonic block sum")
        ok(4 + 4 * (6 + 2 * Ts) <= 100 * (1 + Ts), "(8) constant")
        ok(log(1600 * 2 ** 10 * (1 + Ts)) + mpf(3) / 2 * log(1 + exp(L)) <= 2 * L, "(A) prefactor")
        ok(-Ts + 2 * L + t * log(2) <= -mpf(t) / 4, "(A) exponent")
        # section 5
        ok(log(100 * (1 + Ts) * (s + 4)) + mpf(3) / 2 * log(1 + exp(L)) <= 2 * L, "5.1 prefactor")
        ok(Ts >= 2 * L + s / mpf(2), "T* >= 2L + s/2")
        ok(s < exp(L) / 100, "s < n/100")
        # low totals: lambda w - s > n - delta - 8 lambda - s > 0.9 n
        ok(s + s / mpf(32) + 8 * lam < exp(L) / 10, "0.9n")
print("min blocks / W:", {k: mp.nstr(v, 6) for k, v in worst.items() if isinstance(k, tuple)})
print("max (7) ratios:", mp.nstr(worst["(7) r1"], 6), mp.nstr(worst["(7) r2"], 6))

# --------------------------------------------------------------- t at sample L, compare with audit
audit = {100000: 0, 125000: 0, 150000: 40047, 200000: 365362, 500000: 9198635, 1000000: 37481312}
for L, tA in audit.items():
    B, W, K, Ts, t = scale(L)
    which = "W^2/1000" if W ** 2 / 1000 < 2 * L / 5 else "2L/5"
    print(f"L={L:>8}: W={mp.nstr(W, 8)}, K*={which}={mp.nstr(K, 8)}, T*={mp.nstr(Ts, 10)}, t={t} (audit {tA})")
    ok(t == tA, ("t", L))


def first_L(pred, lo, hi):
    lo, hi = mpf(lo), mpf(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        if pred(mid):
            hi = mid
        else:
            lo = mid
    return hi


L1 = first_L(lambda L: scale(L)[3] - 2 * L >= 1, 1e5, 2e5)
L32 = first_L(lambda L: scale(L)[3] - 2 * L >= 32, 1e5, 2e5)
L180 = first_L(lambda L: scale(L)[3] - 2 * L >= 181, 1e5, 2e5)
print("t >= 1 from log n ~", mp.nstr(L1, 10), "; t >= 32 from", mp.nstr(L32, 10),
      "; t > 180 (B beats 2^62 F(n)) from", mp.nstr(L180, 10))
Lx = first_L(lambda L: scale(L)[1] ** 2 / 1000 >= 2 * L / 5, 1e5, 1e7)
print("K* switches from W^2/1000 to 2L/5 at log n ~", mp.nstr(Lx, 10))
for L in (mpf(10) ** 6, mpf(10) ** 9, mpf(10) ** 15):
    _, _, _, Ts, t = scale(L)
    print(f"L=1e{int(log(L, 10))}: t/(L^2/(1375 log L)) = {mp.nstr(t / (L ** 2 / (1375 * log(L))), 8)}")

# ---------------------------------------------------------------- section 3.3 constants
ok(8 * p * (1 - p) / 169 > mpf(1) / 92, "8p(1-p)/169 > 1/92")
print("8p(1-p)/169 =", mp.nstr(8 * p * (1 - p) / 169, 10), " 1/92 =", mp.nstr(mpf(1) / 92, 10))
ok(mpf("0.349") / 94 > mpf(1) / 275, "0.349/94 > 1/275")
ok(2 * (p - mpf(1) / 2) ** 2 > mpf("0.03"), "Hoeffding 0.03")
# 1 - cos(pi z) >= 4 z^2 on [0, 1/2]: f(0)=f(1/2)=0, f'' = pi^2 cos(pi z) - 8 changes sign once
# (convex then concave), f'(0)=0, so f >= 0. Also check on a grid.
zs = [mpf(i) / 20000 for i in range(10001)]
mn = min(1 - cos(pi * z) - 4 * z * z for z in zs)
ok(mn >= -mpf(10) ** -60, "1 - cos(pi z) >= 4z^2")
print("min over grid of 1 - cos(pi z) - 4z^2 on [0,1/2] =", mp.nstr(mn, 5))
# carry inequality: (4z + 9z')^2 <= 13 (4 z^2 + 9 z'^2) (Cauchy-Schwarz, weights 4 and 9)

# ---------------------------------------------------------------- section 2.2 overshoot constants
for L in (mpf(10) ** 5, mpf(10) ** 7):
    ok((L + 1) * (2 * L ** 4 + 2) * exp(5) <= L ** 6, "overshoot iteration")
    ok((1 + 4 / L) ** (L + 1) < exp(5), "(1+4/L)^(L+1) < e^5")
    ok(L ** 4 + 2 * L ** 3 + 4 / L + 2 + 8 / L <= 2 * L ** 4 + 2, "per-step slack")
    ok(log(L ** 6 + 2) < L / 1000, "L^6 + 2 < X")
    ok(lam < 2, "lambda < 2 (x grows by at most 2l/L on long regular intervals)")
# (4): for q >= 2X: 3^{q+2}/2 + 2^{q+X} < 3^{2q}; 3^{2q} < 2^D when q <= D/10
ok(2 * log(3) / log(2) < 10, "3^{2q} < 2^D")
for q_over_X in (2, 3, 10):
    X = exp(mpf(100))
    q = q_over_X * X
    ok(log(mpf(9) / 2) + q * log(3) < 2 * q * log(3) - 1 and (q + X) * log(2) < 2 * q * log(3) - 1, "w bound")

# ---------------------------------------------------------------- section 4 and 5 constants
# sum of rho^d over a unit lattice with d > -8 is at most rho^-8 / (1 - rho)
ok(rho ** -8 / (1 - rho) < 2 ** 10, "sum rho^d over d > -8")
print("rho^-8/(1-rho) =", mp.nstr(rho ** -8 / (1 - rho), 8), "< 1024")
ok(theta < mpf("0.95") and g0 < mpf(1) / 2, "theta, gamma0")
ok(mpf(1) / 20 - mpf(1) / 64 - mpf(1) / 36 > mpf(1) / 160, "main exponent")
s_star = 320 / log(2) - 1
sup = (1 + s_star) ** 2 * 2 ** (-s_star / 160)
print("sup_s (1+s)^2 2^(-s/160) =", mp.nstr(sup, 10), " 2^15 =", 2 ** 15)
ok(sup < 2 ** 15, "polynomial cost")
ok(2 / (1 - rho) + rho / (1 - rho) ** 2 <= 16 and 1 / (1 - rho) <= 16, "lattice sum 16(1+s)")
for s in (1, 64, 1000, mpf(10) ** 9):
    dl = s / mpf(32)
    lhs = rho ** (p * (s - dl)) * ((1 + 1 / rho) / 2) ** s
    rhs = 2 ** (-(1 - theta) * s + g0 * dl)
    ok(abs(lhs / rhs - 1) < mpf(10) ** -60, "tilt identity")
e38 = p * mpf(31) / 32 * log(rho) + log(1 + rho ** -2) / 2
print("p(31/32)log rho + log(1+rho^-2)/2 =", mp.nstr(e38, 10), "< 0.38")
ok(e38 < mpf("0.38") and 1 / (1 - rho) < 3, "0.38 exponent and geometric 3")
ok(mpf("0.12") >= log(2) / 36, "e^-0.12s <= 2^-s/36")
ok(theta / 32 > mpf(1) / 36, "theta delta > s/36")
ok((1 / mpf("0.9")) ** mpf("1.5") <= 2 and 2 ** (2 * theta) <= 4 and 1 / (1 - 2 ** -theta) < 3, "24")
ok(2 ** 66 + 2 ** 60 + 24 * 2 ** 62 < 2 ** 72, "(B) constant")
print("(B) total constant = 2^", mp.nstr(log(2 ** 66 + 2 ** 60 + 24 * 2 ** 62, 2), 6))
ok(2 ** 62 <= 2 ** 72 * 2 ** (-mpf(31) / 18), "t < 32 compression")
ok(2 ** 60 + 1 <= 2 ** 72 * 2 ** (-mpf(31) / 18), "t < 32 halving")
ok(max((1 + n) ** mpf(1.5) * 2 ** ((1 - theta) * n) for n in range(128)) < 2 ** 72, "n < 128 trivial")
# halving, t >= 32 (n huge): 2^{-12} + (3/2)^n / 2^{0.7n} < 1/2 and 2^{-delta} + (3/2)^{n+s}/2^{0.7 n} < 1/2
ok(log(3 / mpf(2), 2) * mpf("1.01") < mpf("0.7"), "small-start margin")
print("elapsed", round(time.time() - T0, 2), "s")
print("ALL NUMERIC CHECKS PASSED" if not FAIL else f"{len(FAIL)} FAILURES: {FAIL}")
