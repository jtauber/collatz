"""High-precision checks of every numerical constant in ShortClock.md and HalfClock.md.

Independent of crossing_audit.py. Run:
  uv run --offline --with mpmath python -B constants.py
Each check prints the computed value(s) and PASS/FAIL. Exit status 1 on any FAIL.
"""
import sys
from mpmath import mp, mpf, log, sqrt, pi, binomial, ceil, floor, quad, inf, gamma, e

mp.dps = 60
FAILS = []


def chk(name, ok, *vals):
    s = "PASS" if ok else "FAIL"
    if not ok:
        FAILS.append(name)
    print(f"[{s}] {name}: " + ", ".join(mp.nstr(v, 12) if not isinstance(v, (int, str)) else str(v) for v in vals))


p = log(2) / log(3)
lam = 1 / p
rho = (1 - p) / p
theta = -(p * log(p) + (1 - p) * log(1 - p)) / log(2)
gamma0 = -p * log(rho) / log(2)
F = lambda n: mpf(2) ** (theta * n) / (1 + mpf(n)) ** mpf(1.5)
log2 = lambda x: log(x) / log(2)

print("p, lambda, rho, theta, gamma0 =", *(mp.nstr(v, 15) for v in (p, lam, rho, theta, gamma0)))

print("\n=== ShortClock.md ===")
chk("theta in (0.9499,0.95)", 0.9499 < theta < 0.95, theta)
chk("gamma0 < 0.4881", gamma0 < mpf("0.4881"), gamma0)
chk("clock coeff log2/log(50/17)=0.64251..", int(floor(log(2) / log(mpf(50) / 17) * 10**5)) == 64251, log(2) / log(mpf(50) / 17))
chk("old coeff log2/log(9/4)=0.85475..", int(floor(log(2) / log(mpf(9) / 4) * 10**5)) == 85475, log(2) / log(mpf(9) / 4))


def first_beat(c):
    # smallest n with 2^c F(n) < 2^n; g(n) = (1-theta)n + 1.5log2(1+n) - c increasing
    n = 0
    while not (c + theta * n - mpf(1.5) * log2(1 + n) < n):
        n += 1
    return n


chk("2^29 F(n) < 2^n first at n=329", first_beat(29) == 329, first_beat(29))
Jstar = lambda n: int(ceil(log(max(1, mpf(n) / 8)) / log(mpf(50) / 17)))
chk("J_*(512)=4 so clock 2048", Jstar(512) == 4 and 512 * Jstar(512) == 2048, Jstar(512))
# (1) atom
chk("2(1-p) > 36/49", 2 * (1 - p) > mpf(36) / 49, 2 * (1 - p))
chk("1/sqrt(2(1-p)) < 7/6", 1 / sqrt(2 * (1 - p)) < mpf(7) / 6, 1 / sqrt(2 * (1 - p)))
# stopped first moment: sum_{j>=1} j^-1 min(1,D/sqrt j) <= 3 + 2 log D, D=180
D = mpf(180)
J2 = int(D * D)
s_exact = sum(mpf(1) / j for j in range(1, J2 + 1)) + D * (mp.zeta(1.5) - sum(mpf(j) ** -1.5 for j in range(1, J2 + 1)))
chk("sum j^-1 min(1,D/sqrt j) <= 3+2logD at D=180", s_exact <= 3 + 2 * log(D), s_exact, 3 + 2 * log(D))
chk("a=0: 7+4 log 180 <= 36", 7 + 4 * log(D) <= 36, 7 + 4 * log(D))
chk("derivative 1+4/30 < 6/5", 1 + mpf(4) / 30 < mpf(6) / 5, 1 + mpf(4) / 30)
chk("1/2 + (7/3)(1/180+1/5) < 1", mpf(1) / 2 + mpf(7) / 3 * (mpf(1) / 180 + mpf(1) / 5) < 1,
    mpf(1) / 2 + mpf(7) / 3 * (mpf(1) / 180 + mpf(1) / 5))
# barrier conversion
chk("12p < 8 (d'>-8)", 12 * p < 8, 12 * p)
chk("13p < 9 (untested positions)", 13 * p < 9, 13 * p)
chk("2p/ln2 < 2", 2 * p / log(2) < 2, 2 * p / log(2))
chk("6^2 (7/6) 3^{3/2} < 219", 36 * mpf(7) / 6 * mpf(3) ** 1.5 < 219, 36 * mpf(7) / 6 * mpf(3) ** 1.5)
lat = sum((38 + j) * (mpf(100) / 58) ** j for j in range(1, 9)) + 39 / mpf("0.41") + mpf("0.59") / mpf("0.41") ** 2
chk("lattice sum bound < 8400", lat < 8400, lat)
# exact worst case over lattice offset f in (0,1]: points d' = -8+f+m, m>=0
worst = mpf(0)
for i in range(1, 1001):
    f = mpf(i) / 1000
    tot = mpf(0)
    for m in range(0, 400):
        x = -8 + f + m
        if x <= -8:
            continue
        tot += (38 + abs(x)) * rho ** x
    worst = max(worst, tot)
chk("exact-rho lattice sum (max over offset grid) < 8400", worst < 8400, worst)
chk("219*39*8400 < 2^27", 219 * 39 * 8400 < 2 ** 27, 219 * 39 * 8400, 2 ** 27)
# (4) base cases
chk("1-theta-1/16 < -0.012", 1 - theta - mpf(1) / 16 < -mpf("0.012"), 1 - theta - mpf(1) / 16)
nn = mpf(1.5) / (mpf("0.012") * log(2)) - 1
mx = (1 + nn) ** 1.5 * mpf(2) ** (-mpf("0.012") * nn)
chk("max (1+n)^1.5 2^-0.012n < 2^14", mx < 2 ** 14, mx)
mx2 = max(mpf(2) ** n / F(n) for n in range(0, 128))
chk("max_{n<128} 2^n/F(n) < 2^19", mx2 < 2 ** 19, log2(mx2))
c = mpf("2.045")
chk("delta=2.045 P_1(n) <= n/15", c * mpf(17) / 50 / 16 <= mpf(1) / 15, c * mpf(17) / 50 / 16)
chk("2.045 gamma0 < 1", c * gamma0 < 1, c * gamma0)
chk("2.045 p/39 < 1/16", c * p / 39 < mpf(1) / 16, c * p / 39)
chk("2.045 theta > 33/17", c * theta > mpf(33) / 17, c * theta, mpf(33) / 17)
coef = 32 * mpf(2) ** (-10 * theta) * (1 + 1 / (2 * theta - 1))
chk("32 2^{-10theta}(1+1/(2theta-1)) < 1/8", coef < mpf(1) / 8, coef)
chk("(6.1) for W=F really needs only 16 2^{-10theta}(...)", 16 * mpf(2) ** (-10 * theta) * (1 + 1 / (2 * theta - 1)) < mpf(1) / 16,
    16 * mpf(2) ** (-10 * theta) * (1 + 1 / (2 * theta - 1)))
chk("sum_{m>=1} m^{-2theta} <= 1+1/(2theta-1)", mp.zeta(2 * theta) <= 1 + 1 / (2 * theta - 1), mp.zeta(2 * theta))
chk("1/2 + 50/136 < 1", mpf(1) / 2 + mpf(50) / 136 < 1, mpf(1) / 2 + mpf(50) / 136)
Z = lambda P: (1 + P / 16) * mpf(2) ** P
chk("Z(1/2) < 2", Z(mpf(1) / 2) < 2, Z(mpf(1) / 2))
# Z ratio: Z(cP)/Z(P) <= c 2^{(c-1)P}, c=50/17, over a grid
cc = mpf(50) / 17
okz = all(Z(cc * P) / Z(P) <= cc * mpf(2) ** ((cc - 1) * P) for P in [mpf(i) / 7 for i in range(0, 2000)])
chk("Z(cP)/Z(P) <= c 2^{33P/17} (grid P<=285)", okz)
chk("limiting ratio gamma0/(theta+gamma0)=0.3394..", int(floor(gamma0 / (theta + gamma0) * 10**4)) == 3394, gamma0 / (theta + gamma0))
# J_* gives P <= 1/2
okJ = all(mpf(n) / 16 * (mpf(17) / 50) ** Jstar(n) <= mpf(1) / 2 for n in range(0, 5000))
chk("P_{J_*(n)}(n) <= 1/2 for n < 5000", okJ)
# Section 4 (conditional)
chk("39/0.41 + 0.59/0.41^2 < 128", 39 / mpf("0.41") + mpf("0.59") / mpf("0.41") ** 2 < 128, 39 / mpf("0.41") + mpf("0.59") / mpf("0.41") ** 2)
chk("219*39*128 < 2^21", 219 * 39 * 128 < 2 ** 21, 219 * 39 * 128)
chk("1/20-1/64-1/36 > 1/160", mpf(1) / 20 - mpf(1) / 64 - mpf(1) / 36 > mpf(1) / 160)
smax = 320 / (e * log(2)) - 1
chk("max (1+s)^2 2^{-s/160} < 2^15", (1 + smax) ** 2 * mpf(2) ** (-smax / 160) < 2 ** 15, (1 + smax) ** 2 * mpf(2) ** (-smax / 160))
chk("theta/32 > 1/36", theta / 32 > mpf(1) / 36, theta / 32)
chk("2^36 + 1 + (24+1/8) 2^29 <= 2^38", 2 ** 36 + 1 + (24 + mpf(1) / 8) * 2 ** 29 <= 2 ** 38,
    log2(2 ** 36 + 1 + (24 + mpf(1) / 8) * 2 ** 29))
chk("t<32: 2^29 and 2^27+1 below 2^38 2^{-31/18}", 2 ** 29 < 2 ** 38 * mpf(2) ** (-mpf(31) / 18), 38 - mpf(31) / 18)
chk("2^{0.7n} < F(n) for n>=128 (n=128)", mpf(2) ** (0.7 * 128) < F(128), log2(F(128)) - 0.7 * 128)

print("\n=== HalfClock.md ===")
chk("512 F(n) < 2^n first at n=31", first_beat(9) == 31, first_beat(9))
chk("theta - 0.65 > 0.2999", theta - mpf("0.65") > mpf("0.2999"), theta - mpf("0.65"))
okss = all((1 + mpf(n)) ** 1.5 * mpf(2) ** (-mpf("0.2999") * n) < 1 for n in range(31, 3000))
chk("(1+n)^1.5 2^{-0.2999n} < 1 for 31<=n<3000 (decreasing beyond)", okss, (1 + mpf(31)) ** 1.5 * mpf(2) ** (-mpf("0.2999") * 31))
chk("3^{-0.64} < 0.496", mpf(3) ** (-mpf("0.64")) < mpf("0.496"), mpf(3) ** (-mpf("0.64")))
chk("(1-p)-0.65 < -0.28", (1 - p) - mpf("0.65") < -mpf("0.28"), (1 - p) - mpf("0.65"))
chk("2^{-0.28*31} < 0.004", mpf(2) ** (-mpf("0.28") * 31) < mpf("0.004"), mpf(2) ** (-mpf("0.28") * 31))
# atom, l <= 15, both with the decimals printed and exact p
pa, qa = mpf("0.630930"), mpf("0.369071")
chk("decimals enclose p", p < pa and 1 - p < qa)
w1 = max((1 + l) * max(binomial(l, k) * pa ** k * qa ** (l - k) for k in range(l + 1)) ** 2 for l in range(1, 16))
chk("max_{1<=l<=15} (1+l) atom^2 (decimals) < 0.81", w1 < mpf("0.81"), w1)
u_hi = mpf("0.631") * 17 / 16
u_lo = p - (1 - p) / 16
chk("u range: lower > 1/2", u_lo > mpf(1) / 2, u_lo, u_hi)
chk("p(17/16) <= 0.631(17/16)", p * 17 / 16 <= u_hi)
chk("2*3.14*0.81*u(1-u) >= 17/16 at u=0.631*17/16", 2 * mpf("3.14") * mpf("0.81") * u_hi * (1 - u_hi) >= mpf(17) / 16,
    2 * mpf("3.14") * mpf("0.81") * u_hi * (1 - u_hi))
r = lambda m: gamma(m + 1) * e ** m / mpf(m) ** (m + mpf(1) / 2)
okr = all(r(m) > r(m + 1) for m in range(1, 400)) and r(400) > sqrt(2 * pi)
chk("Stirling ratios r_m decreasing (m<400) and > sqrt(2pi)", okr, r(1), r(400), sqrt(2 * pi))
okl = all(log(1 + mpf(1) / m) > mpf(2) / (2 * m + 1) for m in range(1, 1000))
chk("log(1+1/m) > 2/(2m+1) (m<1000)", okl)
C = mpf("0.9")
chk("base case 4C*1/2 >= 1", 4 * C * mpf(1) / 2 >= 1, 4 * C / 2)
chk("0.64+p < 1.271, 1-p < 1/2", mpf("0.64") + p < mpf("1.271") and 1 - p < mpf(1) / 2, mpf("0.64") + p)
chk("0.584 < rho < 0.585", mpf("0.584") < rho < mpf("0.585"), rho)
chk("-log rho > 0.53", -log(rho) > mpf("0.53"), -log(rho))
chk("0.53(0.5+0.584/0.416) > 1", mpf("0.53") * (mpf("0.5") + mpf("0.584") / mpf("0.416")) > 1, mpf("0.53") * (mpf("0.5") + mpf("0.584") / mpf("0.416")))
chk("rho^{-0.64} < 1.42", rho ** (-mpf("0.64")) < mpf("1.42"), rho ** (-mpf("0.64")))
coefH = (4 * C) ** 2 * C * mpf(3) ** 1.5 * mpf("1.271") * mpf("1.42") * (mpf("0.5") / mpf("0.415") + mpf("0.585") / mpf("0.415") ** 2)
chk("flat coefficient < 504", coefH < 504, coefH)
coefX = (4 * C) ** 2 * C * mpf(3) ** 1.5 * (mpf("0.64") + p) * rho ** (-mpf("0.64")) * (mpf("0.5") / (1 - rho) + rho / (1 - rho) ** 2)
chk("same coefficient with exact p, rho", coefX < 504, coefX)
# exact lattice sum, worst over offset f in (0,1]
worstH = mpf(0)
for i in range(1, 2001):
    f = mpf(i) / 2000
    tot = sum((mpf("1.14") - mpf("0.64") + f + m + mpf("0.0")) * rho ** (-mpf("0.64") + f + m) for m in range(0, 300))
    worstH = max(worstH, tot)
bnd = rho ** (-mpf("0.64")) / (1 - rho) * (mpf("0.5") + rho / (1 - rho))
chk("sum_{d>-0.64}(1.14+d)rho^d <= f->0 limit", worstH <= bnd, worstH, bnd)
mxs = max(mpf(2) ** n / F(n) for n in range(0, 31))
chk("max_{n<=30} 2^n/F(n) <= 512", mxs <= 512, mxs)
chk("504+1 <= 512", 505 <= 512)

print("\nFAILS:", FAILS if FAILS else "none")
sys.exit(1 if FAILS else 0)
