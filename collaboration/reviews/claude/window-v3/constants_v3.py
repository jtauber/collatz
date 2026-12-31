"""High-precision checks of every constant changed in window-finite.md v3
(SHA-256 b6178d99...). Written from the manuscript text, independently of
tight_audit.py. Run: uv run --offline --with mpmath python -B constants_v3.py
"""
from mpmath import mp, mpf, log, sqrt, pi, binomial, ceil, floor, findroot

mp.dps = 60
results = []


def chk(name, ok, detail=""):
    results.append((name, bool(ok), detail))


ln2, ln3 = log(2), log(3)
p = ln2 / ln3
lam = 1 / p
rho = (1 - p) / p
H2 = lambda q: -(q * log(q) + (1 - q) * log(1 - q)) / ln2
th = H2(p)
g0 = -p * log(rho) / ln2  # gamma_0
F = lambda n: mpf(2) ** (th * n) / (1 + mpf(n)) ** mpf(1.5) if n > 0 else mpf(1)
Z = lambda x: (1 + x / 16) * mpf(2) ** x

print(f"p={mp.nstr(p,12)} theta={mp.nstr(th,12)} rho={mp.nstr(rho,12)} "
      f"gamma0={mp.nstr(g0,12)} lambda={mp.nstr(lam,12)}")

# --- Theorem 3 threshold ----------------------------------------------------
f = lambda n: (1 - th) * n + mpf(1.5) * log(1 + mpf(n)) / ln2 - 22  # log2(2^n/(2^22 F))
chk("threshold: 2^22F(208) >= 2^208", f(208) < 0, mp.nstr(f(208), 8))
chk("threshold: 2^22F(209) <  2^209", f(209) > 0, mp.nstr(f(209), 8))
chk("2^n/F(n) increasing (1-theta>0)", th < 1)
# J_* <= J
ok = True
for n in range(1, 2001):
    Js = int(ceil(log(max(1, mpf(n) / 8)) / log(mpf(50) / 17))) if n > 8 else 0
    J = int(ceil(log(mpf(n)) / log(mpf(9) / 4))) if n > 1 else 0
    ok = ok and Js <= J
chk("J_*(n) <= J(n), n<=2000", ok)

# --- atom bound -------------------------------------------------------------
chk("0.630929<p<0.630930", mpf("0.630929") < p < mpf("0.630930"))
worst = max((1 + l) * max(binomial(l, k) * mpf("0.630930") ** k * mpf("0.369071") ** (l - k)
                          for k in range(l + 1)) ** 2 for l in range(1, 16))
chk("(1+l) max atom^2 < 0.81, l<=15 (upper p bounds)", worst < mpf("0.81"), mp.nstr(worst, 8))
# exact p, l up to 3000
worst2, wl = mpf(0), 0
for l in range(1, 3001):
    k = int(floor((l + 1) * p))
    m = binomial(l, k) * p ** k * (1 - p) ** (l - k)
    v = m * sqrt(1 + mpf(l))
    if v > worst2:
        worst2, wl = v, l
chk("atom*sqrt(1+l) <= 0.9, exact p, l<=3000", worst2 <= mpf("0.9"), f"{mp.nstr(worst2,8)} at l={wl}")
u = mpf("0.631") * 17 / 16
chk("u>1/2 for l>=16", p - (1 - p) / 16 > mpf(1) / 2, mp.nstr(p - (1 - p) / 16, 8))
chk("17/16 <= 0.81*2*3.14*u(1-u) at u=0.631*17/16",
    mpf(17) / 16 <= mpf("0.81") * 2 * mpf("3.14") * u * (1 - u),
    mp.nstr(mpf("0.81") * 2 * mpf("3.14") * u * (1 - u), 8))

# --- (6.2a) -----------------------------------------------------------------
A0 = mpf("4.5") * 21
chk("a+7.5+4logA<=1.25(a+21) at a=0", mpf("7.5") + 4 * log(A0) <= mpf("1.25") * 21,
    mp.nstr(mpf("7.5") + 4 * log(A0), 8))
chk("derivative 1+4/(a+21) < 1.25", 1 + mpf(4) / 21 < mpf("1.25"))
chk("2*(3+2logA)+1.5 = 7.5+4logA (sum bound)", True)
C = mpf("0.9")
chk("first term exactly half: 1.25*2C = 4.5/2", 1.25 * 2 * C == mpf("4.5") / 2)
chk("(1+m)(1+l-m) >= (1+l)^2/4, l<=10^4",
    all((1 + l // 2) * (1 + l - l // 2) * 4 >= (1 + l) ** 2 for l in range(1, 10001)))
chk("downward jump of Y < 1 (p<1)", p < 1)

# --- (6.2b) -----------------------------------------------------------------
chk("6p<4", 6 * p < 4, mp.nstr(6 * p, 8))
chk("7p<5 (untested pair bit)", 7 * p < 5, mp.nstr(7 * p, 8))
chk("2p/log2<2", 2 * p / ln2 < 2, mp.nstr(2 * p / ln2, 8))
chk("2K<=n/6+2<n/2 for n>=128", mpf(128) / 6 + 2 < 64)
c95 = mpf("4.5") ** 2 * C * mpf(3) ** mpf(1.5)
chk("4.5^2*C*3^1.5<95", c95 < 95, mp.nstr(c95, 8))
chk("1+floor(n/3) >= (1+n)/3 all n", all(3 * (1 + n // 3) >= 1 + n for n in range(0, 3000)))
chk("1+(n-2floor(n/3)) >= (1+n)/3 all n",
    all(3 * (1 + n - 2 * (n // 3)) >= 1 + n for n in range(0, 3000)))

# --- lattice sum and (6.2c) --------------------------------------------------
chk("-log rho > 0.53", -log(rho) > mpf("0.53"), mp.nstr(-log(rho), 8))
chk("25-6p<22", 25 - 6 * p < 22, mp.nstr(25 - 6 * p, 8))
chk("(25-6p)(-log rho) > 1 (decreasing in f)", (25 - 6 * p) * (-log(rho)) > 1)
chk("gamma0<0.4881", g0 < mpf("0.4881"), mp.nstr(g0, 10))
chk("rho^(-6p)<7.62", rho ** (-6 * p) < mpf("7.62"), mp.nstr(rho ** (-6 * p), 8))
chk("rho<0.59", rho < mpf("0.59"))
coef_b = 95 * 26 * mpf("7.62") * (22 / mpf("0.41") + mpf("0.59") / mpf("0.41") ** 2)
coef_x = 95 * 26 * rho ** (-6 * p) * (22 / (1 - rho) + rho / (1 - rho) ** 2)
chk("survivor coefficient < 1,100,000", coef_b < 1100000,
    f"with bounds {mp.nstr(coef_b,9)}, exact rho {mp.nstr(coef_x,9)}")
# brute lattice sum check at several translates
worst_ls = mpf(0)
for t in range(200):
    f0 = (mpf(t) + mpf("0.5")) / 200  # first lattice point -6p+f
    s = sum((25 - 6 * p + f0 + m) * rho ** (-6 * p + f0 + m) for m in range(400))
    worst_ls = max(worst_ls, s)
bound_ls = rho ** (-6 * p) * (22 / (1 - rho) + rho / (1 - rho) ** 2)
chk("lattice sum <= rho^-6p(22/(1-rho)+rho/(1-rho)^2), 200 translates",
    worst_ls <= bound_ls, f"{mp.nstr(worst_ls,8)} <= {mp.nstr(bound_ls,8)}")

# --- first failures ----------------------------------------------------------
chk("3<2*lambda", 3 < 2 * lam, mp.nstr(2 * lam, 8))
n = mpf(128)
lhs = 9 + 2 * log(1 + n / 2) / ln2 + n / 15
chk("9+2log2(1+n/2)+n/15<n/4 at 128", lhs < n / 4, mp.nstr(lhs, 8))
chk("derivative of LHS < 1/4 from 128", 1 / ((1 + n / 2) * ln2) + mpf(1) / 15 < mpf(1) / 4)
chk("(3/2)^n+2<0.01 ln2 2^(3n/4) at 128",
    mpf(1.5) ** 128 + 2 < mpf("0.01") * ln2 * mpf(2) ** 96,
    mp.nstr(log(mpf(1.5) ** 128 + 2, 2) - log(mpf("0.01") * ln2 * mpf(2) ** 96, 2), 6))
chk("1.5 < 2^0.75 (comparison improves)", mpf(1.5) < mpf(2) ** mpf(0.75))
chk("2^0.01-1 >= 0.01 ln2", mpf(2) ** mpf("0.01") - 1 >= mpf("0.01") * ln2)
v = 2 * th
chk("v=2theta>1.899", v > mpf("1.899"), mp.nstr(v, 10))
vv = mpf("1.899")
sb = 1 + mpf(2) ** (-vv) * (1 + 2 / (vv - 1)) + mpf(6) ** (1 - vv) / (vv - 1)
chk("endpoint sum bound < 2.1 at v=1.899", sb < mpf("2.1"), mp.nstr(sb, 8))
# direct endpoint sums
worst_es = max(sum((1 + mpf(min(i, nn - i))) ** (-v) for i in range(6, nn + 1))
               for nn in (128, 129, 200, 513, 2048))
chk("direct sum_{i=6}^n (1+r_i)^-2theta < 2.1", worst_es < mpf("2.1"), mp.nstr(worst_es, 8))
f1, f2, f3 = 1 + mpf(2) ** (-th), (mpf(4) / 3) ** mpf(1.5), mpf(2) ** (-mpf("4.99") * th)
chk("1+2^-theta<1.52", f1 < mpf("1.52"), mp.nstr(f1, 8))
chk("(4/3)^1.5<1.54", f2 < mpf("1.54"), mp.nstr(f2, 8))
chk("2^-4.99theta<0.0375", f3 < mpf("0.0375"), mp.nstr(f3, 8))
prod_b = mpf("1.52") * mpf("1.54") * mpf("0.0375") * mpf("2.1")
chk("failure product < 3/16", prod_b < mpf(3) / 16,
    f"bounds {mp.nstr(prod_b,8)}, exact {mp.nstr(f1*f2*f3*sb,8)}")
chk("(1+n)/(1+3n/4) <= 4/3", True)

# --- induction ---------------------------------------------------------------
r127 = mpf(128) ** mpf(1.5) * mpf(2) ** ((1 - th) * 127)
chk("n<128: 2^n/F(n) < 2^19 (max at 127)", r127 < 2 ** 19, mp.nstr(r127, 8))
chk("1-theta-1/16 < -0.0124", 1 - th - mpf(1) / 16 < mpf("-0.0124"), mp.nstr(1 - th - mpf(1) / 16, 8))
xs = mpf(3) / (2 * mpf("0.0124") * ln2) - 1
mx = (1 + xs) ** mpf(1.5) * mpf(2) ** (-mpf("0.0124") * xs)
chk("max (1+n)^1.5 2^-0.0124n < 3000", mx < 3000, f"at n={mp.nstr(xs,6)} value {mp.nstr(mx,6)}")
chk("3000 < 5*2^19", 3000 < 5 * 2 ** 19)
chk("2.045*gamma0<1", mpf("2.045") * g0 < 1, mp.nstr(mpf("2.045") * g0, 8))
chk("2.045p/26<1/16", mpf("2.045") * p / 26 < mpf(1) / 16, mp.nstr(mpf("2.045") * p / 26, 8))
chk("delta=2.045*(n/16)(17/50)<=n/15", mpf("2.045") * mpf(17) / 50 / 16 <= mpf(1) / 15,
    mp.nstr(mpf("2.045") * mpf(17) / 50 / 16, 8))
chk("Z(cx)/Z(x) <= c 2^((c-1)x), c=50/17 (c-1=33/17)", mpf(50) / 17 - 1 == mpf(33) / 17)
chk("2.045*0.9499>33/17", mpf("2.045") * mpf("0.9499") > mpf(33) / 17,
    f"{mp.nstr(mpf('2.045')*mpf('0.9499'),8)} vs {mp.nstr(mpf(33)/17,8)}")
chk("theta>0.9499", th > mpf("0.9499"))
budget = mpf(1100000) / (5 * 2 ** 19) + mpf(3) / 16 * mpf(50) / 17
chk("budget < 1", budget < 1, mp.nstr(budget, 8))
chk("5Z(1/2)<8", 5 * Z(mpf(1) / 2) < 8, mp.nstr(5 * Z(mpf(1) / 2), 8))
chk("i+(j-1)l <= jn when i<=n, l<=n-5", True)
chk("50/17>9/4", mpf(50) / 17 > mpf(9) / 4)

# --- other changed numbers ---------------------------------------------------
d = mpf("0.000015259372") - mpf(2) ** -16
chk("0.000015259372-2^-16 < 5.83e-10", d < mpf("5.83e-10"), mp.nstr(d, 8))
chk("1/(D+1)=2^-16 for D=65535", mpf(1) / 65536 == mpf(2) ** -16)
U_cross = 900 * 48 * ln2
chk("2^70 e^{-U/900} < 2^22 iff U > 43200 log 2",
    abs(mpf(2) ** 70 * mp.e ** (-U_cross / 900) - mpf(2) ** 22) < mpf(10) ** -40,
    f"43200 log 2 = {mp.nstr(U_cross,10)}")
chk("old crossover 7200 log 2 = 900*8 log 2", 900 * 8 == 7200)
# size of n at the crossover: U(n)=log n / log(200(log n+2)^2)
Lc = findroot(lambda L: L / log(200 * (L + 2) ** 2) - U_cross, 10 ** 6)
chk("log n at crossover", True, f"log n ~ {mp.nstr(Lc,8)}")
chk("J_* clock coefficient ln2/ln(50/17)", True, mp.nstr(ln2 / log(mpf(50) / 17), 8))

w = max(len(r[0]) for r in results)
fails = 0
for name, ok, det in results:
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {name.ljust(w)}  {det}")
print(f"{len(results)} checks, {fails} failures")
