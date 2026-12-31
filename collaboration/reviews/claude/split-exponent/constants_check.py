"""Constants and identities in SplitExponent.md, at 50 digits (mpmath).

Run: uv run --offline --with mpmath python -B constants_check.py
Independent of split_exponent.py.
"""
from fractions import Fraction
from mpmath import mp, mpf, log, exp, log2 as lg2, diff, findroot, nsum, inf, binomial, sqrt

mp.dps = 50
ok = True


def report(name, cond, val=None):
    global ok
    ok = ok and bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("" if val is None else ":  " + str(val)))


def H(a):
    return a * log(a) - (a - 1) * log(a - 1)


kappa = log(3) / log(2)
a = mpf(113) / 67
b = 3 * mpf(2) ** (-a)
B = b * b * exp(H(a)) / 3
R = exp(H(kappa)) / 3
print("a =", a)
print("b =", b)
print("B =", B)
print("R =", R)
report("b < 233/250", b < mpf(233) / 250, b - mpf(233) / 250)
report("B > 0.905", B > mpf("0.905"), B - mpf("0.905"))
report("B > 181/200 (same as 0.905)", B > mpf(181) / 200)
report("B digits 0.90508965", str(B).startswith("0.90508965"))
report("R digits 0.9465045768", str(R).startswith("0.9465045768"))

# Exact integer forms of the two comparisons (written from the definitions).
u, v = 113, 67
lhs, rhs = 750 ** v, 233 ** v * 2 ** u
report("750^67 < 233^67 2^113", lhs < rhs, "ratio %s" % mpf(Fraction(lhs, rhs)))
lhs = 3 ** v * u ** u * 200 ** v
rhs = 181 ** v * 2 ** (2 * u) * v ** v * (u - v) ** (u - v)
report("3^v u^u 200^v > 181^v 2^2u v^v (u-v)^(u-v)", lhs > rhs, "ratio %s" % mpf(Fraction(lhs, rhs)))
# B^v as a closed form equals the integer expression divided by 200^v-normalised terms
Bv = mpf(3) ** v * mpf(u) ** u / (mpf(2) ** (2 * u) * mpf(v) ** v * mpf(u - v) ** (u - v))
report("B^67 closed form", abs(Bv - B ** v) < mpf(10) ** -40 * B ** v)

# Per-bit cost and the delta needed to pass from B to 0.905
print("log 2/(-log B) =", log(2) / (-log(B)))
report("about 6.95 guesses per bit", abs(log(2) / (-log(B)) - mpf("6.95")) < mpf("0.005"))
print("largest delta with B^(1+delta) > 0.905:", log(mpf("0.905")) / log(B) - 1)

# Best a for the constant 233/250, and the optimum of B(a) without constraint
a_star = lg2(3 / (mpf(233) / 250))
print("a with b = 233/250 exactly:", a_star, " 113/67 - that:", a - a_star)
Bf = lambda t: 9 * mpf(2) ** (-2 * t) * exp(H(t)) / 3
print("B at that a:", Bf(a_star), " dB/da there:", diff(Bf, a_star))
report("B(a) decreasing for a > 4/3", diff(Bf, mpf(4) / 3 + mpf("0.01")) < 0 and diff(Bf, a) < 0)
report("B(4/3) = 1", abs(Bf(mpf(4) / 3) - 1) < mpf(10) ** -40)
report("B(kappa) = R", abs(Bf(kappa) - R) < mpf(10) ** -40)

# lambda_q, q0, R
lam = lambda q: mpf(3) ** (q - 1) / (2 ** q - 1)
q0 = lg2(kappa / (kappa - 1))
print("q0 =", q0)
report("lambda'(q0) = 0", abs(diff(lambda q: log(lam(q)), q0)) < mpf(10) ** -40)
report("lambda(q0) = R", abs(lam(q0) - R) < mpf(10) ** -40)
report("lambda(1) = lambda(2) = 1", lam(1) == 1 and abs(lam(2) - 1) < mpf(10) ** -45)
H2 = lambda x: -x * lg2(x) - (1 - x) * lg2(1 - x)
report("-log R = (1 - H2(1/kappa)) log 3", abs(-log(R) - (1 - H2(1 / kappa)) * log(3)) < mpf(10) ** -40)
mu = log(3) - mpf(4) / 3 * log(2)
uq = lambda q: log(3) - log(2) / (1 - mpf(2) ** (-q))
report("u(q) = (log lambda)'(q)", abs(uq(mpf("1.7")) - diff(lambda q: log(lam(q)), mpf("1.7"))) < mpf(10) ** -40)
report("u(q0) = 0, u(2) = mu", abs(uq(q0)) < mpf(10) ** -40 and abs(uq(2) - mu) < mpf(10) ** -40)
print("mu =", mu, " s range (0, (2-q0)/2] = (0,", (2 - q0) / 2, "]")
report("(2-q0)/2 < 1/2", (2 - q0) / 2 < mpf(1) / 2)

# Legendre facts: I(u) = -log lam(q) - (2-q) u(q), I' = q - 2, (I+2u)' = q
I = lambda q: -log(lam(q)) - (2 - q) * uq(q)
for q in (q0, mpf("1.6"), mpf("1.8"), mpf("1.95")):
    dIdu = diff(I, q) / diff(uq, q)
    dJdu = diff(lambda t: I(t) + 2 * uq(t), q) / diff(uq, q)
    report("q=%s: I>0, dI/du = q-2, d(I+2u)/du = q" % mp.nstr(q, 6),
           I(q) > 0 and abs(dIdu - (q - 2)) < mpf(10) ** -30 and abs(dJdu - q) < mpf(10) ** -30,
           "I=%s u=%s" % (mp.nstr(I(q), 10), mp.nstr(uq(q), 10)))
report("I(u=0) = -log R", abs(I(q0) + log(R)) < mpf(10) ** -40)
report("I -> 0 as q -> 2", abs(I(mpf(2) - mpf(10) ** -20)) < mpf(10) ** -18)

# Exponent of (15) at the balancing u, for a few p
print("p, balancing u, exponent min(I, theta(I+2u)), theta*(-log R) at q0:")
for p in (mpf("1.05"), mpf("1.1"), mpf("1.3")):
    theta = 1 - 1 / p
    qb = findroot(lambda q: I(q) - 2 * (p - 1) * uq(q), mpf("1.9"))
    print("  p=%s u=%s exponent=%s  q0-rule %s" % (mp.nstr(p, 4), mp.nstr(uq(qb), 8),
          mp.nstr(min(I(qb), theta * (I(qb) + 2 * uq(qb))), 8), mp.nstr(theta * (-log(R)), 8)))

# Change of measure P_* / P_q = lambda_q A_e^(2-q), and A^q/3 = lambda_q P_q
for q in (q0, mpf("1.7")):
    for e in range(1, 8):
        Ps = 3 * mpf(4) ** (-e)
        Pq = (2 ** q - 1) * mpf(2) ** (-q * e)
        A = 3 / mpf(2) ** e
        if abs(Ps / Pq - lam(q) * A ** (2 - q)) > mpf(10) ** -40 or abs(A ** q / 3 - lam(q) * Pq) > mpf(10) ** -40:
            report("change of measure", False)
report("P_*/P_q = lambda_q A^(2-q) and A^q/3 = lambda_q P_q (e<=7, two q)", True)
report("E_* A^(-g) = lambda_(2-g) (g=0.3)",
       abs(nsum(lambda e: 3 * mpf(4) ** (-e) * (3 / mpf(2) ** e) ** (-mpf("0.3")), [1, inf]) - lam(2 - mpf("0.3"))) < mpf(10) ** -40)
report("Sum P_* = 1, sum A_e^2/3 = 1", abs(nsum(lambda e: 3 * mpf(4) ** (-e), [1, inf]) - 1) < mpf(10) ** -45)
# P_q0 centred: E log A = 0, variance
m1 = nsum(lambda e: (2 ** q0 - 1) * mpf(2) ** (-q0 * e) * log(3 / mpf(2) ** e), [1, inf])
m2 = nsum(lambda e: (2 ** q0 - 1) * mpf(2) ** (-q0 * e) * log(3 / mpf(2) ** e) ** 2, [1, inf])
report("E_q0 log A_e = 0", abs(m1) < mpf(10) ** -40, "variance %s" % mp.nstr(m2, 12))

# Stirling form of (8): log C(floor(a l)-1, l-1) - l H(a) + 0.5 log l stays bounded
print("l, [log binom(floor(al)-1,l-1) - lH(a) + 0.5 log l],  [log(b^l * #lower * 2^-S) - l log B + 1.5 log l]")
for l in (10, 100, 1000, 10000, 100000):
    S = (113 * l) // 67
    lb = log(binomial(S - 1, l - 1))
    t1 = lb - l * H(a) + log(l) / 2
    t2 = l * log(b) + lb - log(l) - S * log(2) - l * log(B) + mpf(3) / 2 * log(l)
    print("  %6d  %s  %s" % (l, mp.nstr(t1, 10), mp.nstr(t2, 10)))

# Uniformity: (1-eta) l - d >= delta d (3-delta)/4 with eta = delta/4, l >= (1+delta) d
for delta in (mpf("0.5"), mpf("0.1"), mpf("0.001")):
    val = (1 - delta / 4) * (1 + delta) - 1
    report("delta=%s: (1-delta/4)(1+delta)-1 = delta(3-delta)/4 > 0" % delta,
           abs(val - delta * (3 - delta) / 4) < mpf(10) ** -40 and val > 0)

# Negative binomial atoms are O(l^-1/2) under P_q: max_k P(sum = k) * sqrt(l)
print("max atom of the letter sum under P_q, times sqrt(l):")
for q in (q0, mpf("1.8")):
    p = 1 - mpf(2) ** (-q)
    row = []
    for l in (10, 100, 1000):
        mode = int(l / p)
        best = max(binomial(k - 1, l - 1) * p ** l * (1 - p) ** (k - l) for k in range(max(l, mode - 5), mode + 6))
        row.append(mp.nstr(best * sqrt(l), 8))
    print("  q=%s:" % mp.nstr(q, 6), row)

print("ALL PASS" if ok else "SOME FAIL")
