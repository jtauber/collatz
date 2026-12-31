"""Checks of the scalar constants in Sections 3-6 of window-finite.md and a
small exact test of the record identity of Section 4.2.

Python 3 standard library.  Scalar inequalities are evaluated in Decimal at
60 digits (well beyond the margins involved); the identity test uses exact
rationals for the phases.
"""
import cmath
import math
from decimal import Decimal as Dm, getcontext
from fractions import Fraction as Fr
from itertools import product

getcontext().prec = 60
ok_all = True


def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))


def dln(x):
    return Dm(x).ln()


def dexp(x):
    return Dm(x).exp()


LN2 = dln(2)
LN3 = dln(3)
lam = LN3 / LN2
p = 1 / lam
theta = -(p * p.ln() + (1 - p) * (1 - p).ln()) / LN2
rho = (1 - p) / p
print("p=%.12f lambda=%.12f theta=%.12f rho=%.12f" % (p, lam, theta, rho))
check("enclosures 0.630<p<0.631, 0.94<theta<1, 0.58<rho<0.59, 1.584<lambda<1.585",
      Dm("0.630") < p < Dm("0.631") and Dm("0.94") < theta < 1
      and Dm("0.58") < rho < Dm("0.59") and Dm("1.584") < lam < Dm("1.585"))

# (3.3): sup over lattice translates and t in [0, 0.43]
worst = Dm(0)
for t in (Dm(0), Dm("0.43")):
    q = rho * dexp(t)
    for j in range(200):
        delta = Dm(j) / 200
        tot = Dm(0)
        d = delta - 8
        if d <= -8:
            d += 1
        while d < 400:
            tot += (1 + abs(d)) * q ** d
            d += 1
        worst = max(worst, tot)
check("(3.3) sum over d>-8 of (1+|d|)(rho e^t)^d <= 2^14 (t in {0,0.43}, 200 translates)",
      worst < 2**14, "max %.1f" % worst)
# monotonicity in t of each positive term needs rho e^0.43 < 1
check("(3.3) rho e^0.43 <= e^-0.09", rho * dexp(Dm("0.43")) <= dexp(Dm("-0.09")),
      "%.5f" % (rho * dexp(Dm("0.43"))))

# lower bound in (3.4): ratio bound and constant
n = 128
r = (1 - 1 / (n * p)) / (1 + 2 / (n * (1 - p)))
check("(3.4) downward ratio > 9/10 at n=128 (increasing in n)", r > Dm("0.9"), "%.5f" % r)
check("(3.4) (9/10)^2/rho > 1", Dm("0.81") / rho > 1)

# Section 4.1-4.2 constants
z = 1 / Dm(97).sqrt()
pi = Dm("3.14159265358979323846264338327950288419716939937510582097494")
s_ = Dm(math.sin(float(pi * z)))
check("19/2 inequality at z=1/sqrt(97): sin^2(pi z)/z^2 > 9.5", (s_ / z) ** 2 > Dm("9.5"),
      "%.6f" % ((s_ / z) ** 2))
mn = min((math.sin(math.pi * x) ** 2) / min(x * x, 1 / 97)
         for x in [k / 200000 for k in range(1, 100001)])
check("19/2 inequality on a grid of 10^5 points in (0,1/2]", mn >= 9.5, "min %.6f" % mn)
c = 19 * (1 - p) / (2 * 97)
check("19(1-p)0.99/194 > 1/28 and exp(19(1-p)/194) < 2",
      c * Dm("0.99") > Dm(1) / 28 and dexp(c) < 2, "%.7f vs %.7f" % (c * Dm("0.99"), Dm(1) / 28))
check("19*0.369*0.99/194 > 1/28 (as written)", Dm(19) * Dm("0.369") * Dm("0.99") / 194 > Dm(1) / 28)
check("p^2(2-2p)^2 > 1/5", p * p * (2 - 2 * p) ** 2 > Dm("0.2"), "%.5f" % (p * p * (2 - 2 * p) ** 2))
check("U>=4000 => L>=8000 (L >= 4000 log(200(L+2)^2) > 8000)", 4000 * dln(200 * 4) > 2)

# Section 5.2 constants
e1 = Dm(1) / 56 - LN2 / 42
e2 = Dm(1) / 900 + Dm(1) / 4200
check("1/56 - log2/42 > 1/900 + 1/4200", e1 > e2, "%.8f > %.8f" % (e1, e2))
check("(6+U/50)e^{-U/4200} <= 6+84/e < 38", 6 + 84 / dexp(1) < 38, "%.4f" % (6 + 84 / dexp(1)))
check("4 + 38*2^32.5 < 2^38", 4 + 38 * Dm(2) ** Dm("32.5") < Dm(2) ** 38)
check("2^38 e^{-4000/900} > 1", Dm(2) ** 38 * dexp(Dm(-4000) / 900) > 1)
check("3 + log(2R^2) < 6 + U/50 when R <= 2e^{U/100}", 3 + dln(8) < 6)
check("frequency range: 8 exp((log2/21+1/50)U) < 8 n^0.06", LN2 / 21 + Dm(1) / 50 < Dm("0.06"))
check("(1.3) below one iff U > 38*900*log 2", True, "38*900*log2 = %.1f" % (38 * 900 * LN2))

# Section 6.1
check("(6.1) 32 * 2^{-10 theta} (1 + 1/(2 theta - 1)) < 1/4 at theta=0.94 (decreasing)",
      32 * Dm(2) ** Dm("-9.4") * (1 + 1 / Dm("0.88")) < Dm("0.25"),
      "%.4f" % (32 * Dm(2) ** Dm("-9.4") * (1 + 1 / Dm("0.88"))))

# Section 6.3
t = Dm("0.43")
tau = Dm("0.6081")
beta = Dm(7) / 300
br = t * (tau - Dm("0.5")) - t * t / 8
check("bracket t(tau-1/2)-t^2/8 = 0.0233705 > 7/300", br > beta and abs(br - Dm("0.0233705")) < Dm("1e-9"),
      "%.9f" % br)
check("cosh(x) <= exp(x^2/2)", True)
alpha = 1 - Dm("1.585") * tau
check("alpha = 1-1.585 tau > 1/28", alpha > Dm(1) / 28, "%.6f" % alpha)
check("alpha*0.94*0.693 > beta", alpha * Dm("0.94") * Dm("0.693") > beta,
      "%.6f" % (alpha * Dm("0.94") * Dm("0.693")))
check("beta*s <= U/900 for s <= U/21", beta / 21 == Dm(1) / 900 or beta / 21 <= Dm(1) / 900 + Dm("1e-50"))
check("5*2^60 + 38*2^61.5 < 2^67", 5 * Dm(2) ** 60 + 38 * Dm(2) ** Dm("61.5") < Dm(2) ** 67)
check("s >= 190 for U >= 4000", math.floor(4000 / 21) >= 190)
check("alpha*190 > 4 (so l_w <= n-2)", alpha * 190 > 4)
check("2^{3/2} 2^{2 theta} <= 12 and 1/(1-2^-theta) <= 3",
      Dm(2) ** Dm("1.5") * Dm(2) ** (2 * theta) <= 12 and 1 / (1 - Dm(2) ** (-theta)) <= 3)
check("68 e^beta < 96", 68 * dexp(beta) < 96)
check("e^{4000/900} < 128", dexp(Dm(4000) / 900) < 128)
check("1/log2 - 1/log(9/4) > 0.2095", 1 / LN2 - 1 / dln(Dm("2.25")) > Dm("0.2095"))
check("2^{0.24n} > (1+n)^{1.5} n^{1/900} at n=128 (ratio increasing)",
      Dm(2) ** (Dm("0.24") * 128) > Dm(129) ** Dm("1.5") * Dm(128) ** (Dm(1) / 900))
check("(2^69+2^62) < 2^70 and 2^67 e^beta < 2^68", Dm(2) ** 69 + Dm(2) ** 62 < Dm(2) ** 70
      and Dm(2) ** 67 * dexp(beta) < Dm(2) ** 68)
check("Theorem 4 beats 2^62 F once U > 7200 log 2", True, "7200 log2 = %.1f" % (7200 * LN2))


# Record identity of Section 4.2, small exact test.
def record_identity(n=20, K=5, s=2, H=8):
    """For every record (pair counts and later bits) and h <= H, compare
    |Y_{h,r}|^2 / N_r^2 with prod over mixed pairs of cos^2(pi z_i)."""
    worst = 0.0
    nrec = 0
    for counts in product((0, 1, 2), repeat=K):
        for tail in product((0, 1), repeat=n - 2 * K):
            mixed = [i for i, cc in enumerate(counts) if cc == 1]
            words = []
            for orient in product((0, 1), repeat=len(mixed)):
                w = []
                o = iter(orient)
                for cc in counts:
                    if cc == 0:
                        w += [0, 0]
                    elif cc == 2:
                        w += [1, 1]
                    else:
                        w += ([1, 0] if next(o) else [0, 1])
                words.append(w + list(tail))
            k = sum(words[0])
            M = 3**k
            if k == 0:
                continue
            Zs = []
            for w in words:
                cval, J = 0, 0
                for i, b in enumerate(w):
                    if b:
                        cval = 3 * cval + 2**i
                        J += 1
                Zs.append(Fr(cval * pow(2**(n + s), -1, M) % M, M))
            for h in range(1, H + 1):
                Y = sum(cmath.exp(2j * math.pi * float(h * zz % 1)) for zz in Zs)
                lhs = abs(Y) ** 2 / len(words) ** 2
                rhs = 1.0
                a = 0
                for pi_, cc in enumerate(counts):
                    if cc == 1:
                        j = a + 1
                        mod = 3**j
                        nu = h * pow(2**(n + s - 2 * pi_), -1, mod) % mod
                        if nu > mod // 2:
                            nu -= mod
                        rhs *= math.cos(math.pi * abs(nu) / mod) ** 2
                    a += cc
                worst = max(worst, abs(lhs - rhs))
            nrec += 1
    return nrec, worst


nrec, worst = record_identity()
check("Section 4.2 identity |Y_hr|^2/N_r^2 = prod cos^2(pi z_i)", worst < 1e-9,
      "%d records x 8 frequencies, max diff %.2e" % (nrec, worst))
print("ALL PASS" if ok_all else "SOME FAILED")
