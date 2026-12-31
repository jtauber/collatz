"""Independent constant checks for EffectiveBoundary.md and MomentTransfer.md.

Claude review, 31 December 2026. Standard library only; Decimal at 60 digits.
Every inequality the two notes state or use is recomputed here from the
definitions, with the margin printed.  Nothing is imported from the notes'
own audit scripts.
Run: python3 -B constants.py
"""
from decimal import Decimal as Dec, getcontext
from fractions import Fraction as Fr
import math
import time

getcontext().prec = 60
T0 = time.time()
ONE, TWO, THREE = Dec(1), Dec(2), Dec(3)
LN2, LN3 = TWO.ln(), THREE.ln()


def lg(x):
    return Dec(x).ln() / LN2


def arctan_inv(k):
    # arctan(1/k) by its Taylor series
    x = ONE / k
    x2, term, total, j = x * x, x, x, 1
    while True:
        term *= -x2
        j += 2
        nxt = total + term / j
        if nxt == total:
            return total
        total = nxt


PI = 4 * (4 * arctan_inv(5) - arctan_inv(239))   # Machin
p = LN2 / LN3
lam = 1 / p
theta = -(p * lg(p) + (1 - p) * lg(1 - p))
rho = (1 - p) / p
gamma = -p * lg(rho)
NCHK = 0
FAILS = []


def chk(name, lhs, rel, rhs):
    """Record lhs rel rhs with margin."""
    global NCHK
    NCHK += 1
    lhs, rhs = Dec(lhs), Dec(rhs)
    ok = {"<": lhs < rhs, "<=": lhs <= rhs, ">": lhs > rhs, ">=": lhs >= rhs}[rel]
    print(f"{'ok ' if ok else 'FAIL'} {name}: {lhs:.12g} {rel} {rhs:.12g}"
          f"  (margin {abs(rhs - lhs):.3g})")
    if not ok:
        FAILS.append(name)


print(f"p      = {p:.25f}")
print(f"lambda = {lam:.25f}")
print(f"theta  = {theta:.25f}")
print(f"rho    = {rho:.25f}")
print(f"gamma  = {gamma:.25f}  (= p log2(p/(1-p)): {p*lg(p/(1-p)):.25f})")
print(f"pi     = {PI:.25f}")
print()

# ------------------------------------------------------------------ shared
print("== shared analytic constants ==")
chk("p > 0.63", p, ">", Dec("0.63"))
chk("2 gamma < 1", 2 * gamma, "<", 1)
chk("MT4: 64(1+24 pi) < 2^13 (so 64(1+24 pi l) <= 2^13 l)", 64 * (1 + 24 * PI), "<", 2**13)
chk("Fejer: 2 pi^2 < 32", 2 * PI**2, "<", 32)
# Fejer kernel of order K on |z|<=1/(4K): exact minimum vs 4K/pi^2, several K
worst = min(
    (math.sin(math.pi * K * z) ** 2 / (K * math.sin(math.pi * z) ** 2)) / (4 * K / math.pi**2)
    for K in (1, 2, 4, 16, 256, 4096)
    for z in [j / (4 * K * 1000) for j in range(1, 1001)]
)
chk("Fejer F_K >= 4K/pi^2 on |z|<=1/(4K): worst ratio (expect >= 2 = 8/4)", worst, ">=", 1)
print()

# ------------------------------------------------------------------ MomentTransfer
print("== MomentTransfer ==")
chk("M1/M4: (13/12) log2(3/2) < 0.64", Dec(13) / 12 * lg(Dec("1.5")), "<", Dec("0.64"))
chk("M1: theta*13/12 - 1/12 - 0.7 > 0 (2^{0.7n} absorbed by 2^{theta t - s})",
    theta * 13 / 12 - Dec(1) / 12 - Dec("0.7"), ">", 0)
# Section 2, worst case s = n/12, delta = 0.004 n (coefficients of n)
c1 = p * (1 - Dec(11) / 12 - Dec("0.004")) - Dec("0.012")
c2 = p * (1 - Dec(10) / 12 - Dec("0.004")) - Dec(1) / 12 - Dec("0.011")
chk("MT2: coeff of n in k-12r at s=n/12", c1, ">", 0)
chk("MT2: coeff of n in k-11r-s at s=n/12", c2, ">", 0)
chk("MT2: k-12r decreasing in s (coefficient -11p)", -11 * p, "<", 0)
chk("MT2: k-11r-s decreasing in s (coefficient -(10p+1))", -(10 * p + 1), "<", 0)
# Section 3
chk("MT3: lambda/1000 >= 0.00158", lam / 1000, ">=", Dec("0.00158"))
chk("MT3: 1e6*0.00158*ln2 - ln12 > 1 (so log c* >= T since n >= 1e6 T)",
    Dec(10)**6 * Dec("0.00158") * LN2 - Dec(12).ln(), ">", 1)
chk("MT3: height <= 2n: 13/12 + (lambda-1) < 2 (t+1+(lambda-1)u, u<n)",
    Dec(13) / 12 + lam - 1, "<", 2)
chk("MT3: 2/2048 < 0.001", Dec(2) / 2048, "<", Dec("0.001"))
chk("MT3: contradiction margin 0.00158 - 2/2048 > 0", Dec("0.00158") - Dec(2) / 2048, ">", 0)
# (M4) constant: 2^5 * 2^13 * shapes -> 2^18 <= 2^20
chk("MT4: 32 * 2^13 = 2^18 <= 2^20", 32 * 2**13, "<=", 2**20)
# Section 5
beta = Dec("0.945786")
e = [Dec("0.0045") * Dec("0.35")**i for i in range(8)]
chk("MT5: 1-(13/12)(1-theta) < beta", 1 - Dec(13) / 12 * (1 - theta), "<", beta)
chk("MT5: base theta + 0.34^5/16 < 0.95025", theta + Dec("0.34")**5 / 16, "<", Dec("0.95025"))
chk("MT5: 0.95025 + 0.000003 <= beta + e_0", Dec("0.95025") + Dec("0.000003"), "<=", beta + e[0])
n40 = Dec(2)**40
chk("MT5: log2(5*2^19*(1+n))/n < 0.000003 at n=2^40",
    lg(5 * 2**19 * (n40 + 1)) / n40, "<", Dec("0.000003"))
chk("MT5: delta = 0.7 e_0 n <= 0.00315 n <= 0.004 n", Dec("0.7") * e[0], "<=", Dec("0.00315"))
chk("MT5: 1 - 0.00315 >= 1/1.01 (l >= n/1.01)", 1 - Dec("0.00315"), ">=", 1 / Dec("1.01"))
chk("MT5: delta >= 2 at n=2^40 for i<=5 (l <= n)", Dec("0.7") * e[5] * n40, ">=", 2)
chk("MT5: 0.7 gamma < 0.3423", Dec("0.7") * gamma, "<", Dec("0.3423"))
chk("MT5: 1 - 0.7 beta < 0.338", 1 - Dec("0.7") * beta, "<", Dec("0.338"))
chk("MT5: 2n * 2^{2(beta+e_0)} <= 8n", 2 * TWO ** (2 * (beta + e[0])), "<=", 8)
chk("MT5: (13/12)log2(3/2) < 1 - 0.00315 ((3/2)^t+2 <= 2^{n-delta})",
    Dec(13) / 12 * lg(Dec("1.5")), "<", 1 - Dec("0.00315"))
chk("MT5: #low counts p t + 1 <= 2n (coefficient)", p * 13 / 12, "<", 2)
t40 = n40 * 13 / 12
chk("MT5: log2(2^21(t+1)^38 + 8n) < 0.007 e_5 n at n=2^40",
    lg(TWO**21 * (t40 + 1)**38 + 8 * n40), "<", Dec("0.007") * e[5] * n40)
chk("MT5: (0.35 - 0.3423) >= 0.007", Dec("0.35") - Dec("0.3423"), ">=", Dec("0.007"))
chk("MT5: beta + e_6 < 0.9458", beta + e[6], "<", Dec("0.9458"))
chk("MT5: 1.01^6 < 2", Dec("1.01")**6, "<", 2)
chk("MT5: 5 + 6*(13/12) <= 11.5 < 12", 5 + 6 * Dec(13) / 12, "<=", Dec("11.5"))
print(f"   limit exponent at tau=1/12: 1-(13/12)(1-theta) = {1 - Dec(13)/12*(1-theta):.12f}")
print(f"   e_5 = {e[5]:.6e}, e_6 = {e[6]:.6e}, beta+e_0 = {beta+e[0]}")
print()

# ------------------------------------------------------------------ EffectiveBoundary
print("== EffectiveBoundary ==")
chk("EB2: (12/11) log2(3/2) < 0.64", Dec(12) / 11 * lg(Dec("1.5")), "<", Dec("0.64"))
chk("EB1: h >= 0: 1 - 0.04 - 40/2048 > 0", 1 - Dec("0.04") - Dec(40) / 2048, ">", 0)
chk("EB1: 40p - 22 > 0", 40 * p - 22, ">", 0)
chk("EB1: 40p - 24 > 0", 40 * p - 24, ">", 0)
chk("EB1: (40p-22)*100 > 11 (n/Q >= 100 T_Q >= 100)", (40 * p - 22) * 100, ">", 11)
chk("EB1: (40p-24)*100 > 12", (40 * p - 24) * 100, ">", 12)
chk("EB1: 2 lambda >= 3.16", 2 * lam, ">=", Dec("3.16"))
chk("EB1: 316 ln2 - ln12 > 1 (log c* >= T_Q)", 316 * LN2 - Dec(12).ln(), ">", 1)
chk("EB1: 116 > log2 12 (contradiction with 2^{-2n/Q})", 116, ">", lg(12))
chk("EB1: height: 12/11 + lambda - 1 + 1/2^40 < 2", Dec(12) / 11 + lam - 1 + 1 / n40, "<", 2)
chk("EB2: theta t - h > 0.94 n: theta - (1-theta)/11 > 0.94", theta - (1 - theta) / 11, ">", Dec("0.94"))
chk("EB2: also > 0.7 (small inputs absorbed)", theta - (1 - theta) / 11, ">", Dec("0.7"))
# (B2) floor claim s-h <= 40n/(11Q)+2 at s=floor(n/11), delta=2, exact over ranges
worst_gap = None
for Q in (2048, 65536):
    for n in list(range(1000, 200000, 997)) + [2**40 + j for j in range(0, 50)]:
        s = n // 11
        h = min(s, math.floor(Fr(n - 2) / 11 - Fr(40 * n, 11 * Q)))
        gap = Fr(40 * n, 11 * Q) + 2 - (s - h)
        worst_gap = gap if worst_gap is None else min(worst_gap, gap)
chk("EB2: min over tested n of 40n/(11Q)+2-(s-h) >= 0", Dec(worst_gap.numerator) / worst_gap.denominator, ">=", 0)
Q = 65536
betaB = Dec("0.945409")
eB = [Dec("0.055") * Dec("0.35")**i for i in range(12)]
slope = theta - (1 - theta) * (1 - Dec(40) / Q) / 11
chk("EB3: theta-(1-theta)(1-40/Q)/11 < beta", slope, "<", betaB)
chk("EB3: (gamma + (1-theta)/11)*0.695 < 0.344", (gamma + (1 - theta) / 11) * Dec("0.695"), "<", Dec("0.344"))
chk("EB3: delta = 0.695 e_0 n < 0.04 n", Dec("0.695") * eB[0], "<", Dec("0.04"))
chk("EB3: 1 - 0.695 e_0 >= 1/1.05 (l >= n/1.05)", 1 - Dec("0.695") * eB[0], ">=", 1 / Dec("1.05"))
chk("EB3: delta >= 2 at n=2^40 for i<=10 (l <= n)", Dec("0.695") * eB[10] * n40, ">=", 2)
chk("EB3: base trivial: beta + e_0 >= 1", betaB + eB[0], ">=", 1)
chk("EB3: 1 - 0.695 beta < 0.344", 1 - Dec("0.695") * betaB, "<", Dec("0.344"))
chk("EB3: 3 * 2^{2(beta+e_0)} < 16", 3 * TWO ** (2 * (betaB + eB[0])), "<", 16)
chk("EB3: groups: p + 12p/11 (+2/n) <= 3", p + 12 * p / 11 + 2 / n40, "<=", 3)
chk("EB3: (12/11)log2(3/2) < 1 - 0.695 e_0 ((3/2)^j+2 <= 2^{n-delta})",
    Dec(12) / 11 * lg(Dec("1.5")), "<", 1 - Dec("0.695") * eB[0])
chk("EB3: 16n <= 2^21 (t+1)^38 at n=2^40 (so log2(sum) <= 22+38log2(t+1))",
    16 * n40, "<=", TWO**21 * (n40 * 12 / 11 + 1)**38)
chk("EB3: 22 + 38 log2(2n) < 0.006 e_10 n at n=2^40",
    22 + 38 * lg(2 * n40), "<", Dec("0.006") * eB[10] * n40)
chk("EB3: 0.35 - 0.344 >= 0.006", Dec("0.35") - Dec("0.344"), ">=", Dec("0.006"))
chk("EB3: 1.05^11 < 2", Dec("1.05")**11, "<", 2)
chk("EB3: beta + e_11 < 0.94541", betaB + eB[11], "<", Dec("0.94541"))
chk("EB3: 0.94541 < 0.9458 (improves M2)", Dec("0.94541"), "<", Dec("0.9458"))
print(f"   limit exponent at tau=1/11: 1-(12/11)(1-theta) = {1 - Dec(12)/11*(1-theta):.12f}")
print(f"   base slope with Q=65536: {slope:.12f}; margin to beta {betaB - slope:.3e}")
print(f"   e_10 = {eB[10]:.6e}, e_11 = {eB[11]:.6e}, beta+e_11 = {betaB+eB[11]:.10f}")
print(f"   (gamma+(1-theta)/11)*0.695 = {(gamma+(1-theta)/11)*Dec('0.695'):.8f}; 1-0.695beta = {1-Dec('0.695')*betaB:.8f}")
print()
print(f"{NCHK} checks, {len(FAILS)} failures {FAILS}; {time.time()-T0:.2f} s")
