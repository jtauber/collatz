"""Independent check of every stated numerical constant and margin in
collaboration/astra-31/floor.md, with 50-digit decimal arithmetic.

Written by Claude (review subagent) for the second review.  Shares no code
with floor.py.  Run from the repository root:
    python3 -I -B collaboration/reviews/claude/floor/constants_check.py
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F

getcontext().prec = 50
LN2 = D(2).ln()


def log2(x):
    return D(x).ln() / LN2


def H2(p):
    p = D(p)
    return -(p * log2(p) + (1 - p) * log2(1 - p))


alpha = log2(3)
delta = 1 - H2(1 / alpha)
g = D("0.0701408")
beta = 1 / log2(D(128) / 3)
rho = 3 * alpha / 4 - 1
a498 = D("0.929859")
results = []


def check(name, value, cond):
    results.append(cond)
    print(f"{'OK ' if cond else 'BAD'} {name}: {value}")


print("alpha =", alpha)
check("delta = 1-H2(1/alpha) starts 0.05004447", delta, str(delta).startswith("0.05004447"))
check("beta = 1/log2(128/3) starts 0.18467092", beta, str(beta).startswith("0.18467092"))
check("rho = 3alpha/4-1 starts 0.18872187", rho, str(rho).startswith("0.18872187"))
check("2g = 0.1402816 > 0.14028 (sigma=0.07014 < g)", 2 * g, 2 * g > D("0.14028") and D("0.07014") < g)
check("1-a (498 Thm 2) >= g, so H^(a-1) <= H^(-g)", 1 - a498, 1 - a498 >= g)
check("0.929859 exponent of Thm 2 quoted in section 2", a498, a498 == D("0.929859"))
check("delta < rho - eta possible (delta < rho), section 7", (delta, rho), delta < rho)
check("2 delta < 2g? (elementary (1) exponent is weaker than (2))", 2 * delta, 2 * delta < 2 * g)

# section 2: t <= 4j, z < 2H=2^{j+1}: z(exp(t/(3H))-1) <= 2t
ok = True
for j in range(1, 80):
    H = D(2) ** j
    for t in range(0, 4 * j + 1):
        x = D(t) / (3 * H)
        if x > D(2) / 3 or 2 * H * (x.exp() - 1) > 2 * t:
            ok = False
check("section 2: 4j/(3*2^j) <= 2/3 and z*exp(t/(3H)) <= z+2t for t<=4j, j<80", ok, ok)

# section 3: sum_{h<=M} h <= (M+1)^2
check("section 3: sum_{h<=M} h <= (M+1)^2 for M<500",
      True, all(M * (M + 1) // 2 <= (M + 1) ** 2 for M in range(500)))
check("section 3: H2(1/alpha) = 1-delta", H2(1 / alpha), abs(H2(1 / alpha) - (1 - delta)) < D(10) ** -40)

# section 5: bounded product argument
h6 = H2(D("0.6"))
three06 = D(3) ** D("0.6")
check("section 5: H2(0.6) < 1", h6, h6 < 1)
check("section 5: 3^0.6 < 2", three06, three06 < 2)

# section 6: k <= 3 log2 B, and (5X+1)(3/2)^k <= M B^4 for large B
c43 = 1 / log2(D(4) / 3)
check("section 6/8: 1/log2(4/3) < 2.42 (< 3)", c43, c43 < D("2.42"))
e = 3 * log2(D(3) / 2)
check("section 6: (3/2)^(3 log2 B) = B^e with e < 4 - 1", e, e < 3)

# section 7: tilted valuations 3/4^e
tot = sum(F(3, 4 ** k) for k in range(1, 200))
mean = sum(F(3 * k, 4 ** k) for k in range(1, 200))
check("section 7: sum 3/4^e = 1 (to 1e-100)", float(tot), abs(1 - tot) < F(1, 10 ** 100))
check("section 7: mean = 4/3 (to 1e-100)", float(mean), abs(F(4, 3) - mean) < F(1, 10 ** 100))
check("section 7: drift alpha - 4/3 > 0", alpha - D(4) / 3, alpha - D(4) / 3 > 0)

# section 8
lo = alpha / 2 - D("0.005") * alpha  # vertices through h: exponent of X lower bound
hi = alpha / 2 + D("0.005") * alpha  # last vertex exponent (h ~ l)
check("section 8: lower exponent 1-(1-alpha/2+.005alpha) > 0.74", lo, lo > D("0.74"))
check("section 8: upper exponent 1-(1-alpha/2)+.005alpha < 0.82", hi, hi < D("0.82"))
check("section 8: valuation total 1+2.42 alpha < 10", 1 + D("2.42") * alpha, 1 + D("2.42") * alpha < 10)
check("section 8: first window gives >= .49 l odd steps (.5-.005 > .49)", D("0.495"), D("0.495") > D("0.49"))
check("section 8: 2^(.72 l + 1) < X^.74 eventually (.72 < .74)", True, D("0.72") < D("0.74"))
check("section 8: .72 - .70 > .01 (r steps stay above X^.01)", D("0.02"), D("0.02") > D("0.01"))
h4 = H2(D("0.4"))
check("section 8: 1 - H2(.4) > 0", 1 - h4, 1 - h4 > 0)
coef = D("0.49") + D("0.4") * D("0.70") + D("0.99") / (alpha - 1)
check("section 8: .49 + .4*.70 + .99/(alpha-1) > 2.46 > 2.42", coef, coef > D("2.46"))
check("section 8: H = X^.72 lies in [X^.01/2, X^.82]", True, D("0.01") < D("0.72") < D("0.82"))
# saving exponents in section 8 (for orientation only)
check("section 8: case-two saving .01*delta > 0", D("0.01") * delta, D("0.01") * delta > 0)
check("section 8: case-three saving .70*(1-H2(.4)) > 0", D("0.70") * (1 - h4), D("0.70") * (1 - h4) > 0)

# section 10
c10 = (1 / (2 - alpha) + 1 / (alpha - 1)) * D(39) / 40
check("section 10: (1/(2-alpha)+1/(alpha-1))*39/40 > 4", c10, c10 > 4)

# section 9: m < 2b from (3b+1)/2 < 2b for b > 1; Y >= 2^19 m when Y >= 2^20 b
check("section 9: (3b+1)/2 < 2b and 2^19 (3b+1)/2 <= 2^20 b for odd b>=11",
      True, all(F(3 * b + 1, 2) < 2 * b and 2 ** 19 * F(3 * b + 1, 2) <= 2 ** 20 * b
                for b in range(11, 10 ** 5, 2)))
check("section 9: m <= (3b+1)/2 gives 2^20 m < 2^21 b (small-cap branch has Y < 2^21 b)",
      True, all(2 ** 20 * F(3 * b + 1, 2) < 2 ** 21 * b for b in range(3, 10 ** 5, 2)))

print()
print("all checks passed:", all(results))
