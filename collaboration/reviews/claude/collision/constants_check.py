"""Check the closed forms and inequalities for the constants used in
collision/manuscript.md, by direct series summation (floats) and exact
rationals where possible."""
from fractions import Fraction as Q
import math

log = math.log
mu = log(3) - 4 / 3 * log(2)
sigma = 2 / 3 * log(2)


def series(f, emax=400):
    return sum(f(e) for e in range(1, emax))


# Tilted law P_*(e) = 3*4^-e: mass, mean and variance of log A_1 = log 3 - e log 2
assert sum(Q(3, 4 ** e) for e in range(1, 200)) > 1 - Q(1, 4 ** 198)
m1 = series(lambda e: 3 * 4.0 ** -e * (log(3) - e * log(2)))
m2 = series(lambda e: 3 * 4.0 ** -e * (log(3) - e * log(2)) ** 2)
print('P_* drift', m1, 'mu', mu, '| sd', math.sqrt(m2 - m1 ** 2), 'sigma', sigma)
assert abs(m1 - mu) < 1e-12 and abs(math.sqrt(m2 - m1 ** 2) - sigma) < 1e-12
# Original law: drift log(3/4)
d0 = series(lambda e: 2.0 ** -e * (log(3) - e * log(2)))
print('original drift', d0, 'log(3/4)', log(3 / 4))
assert abs(d0 - log(3 / 4)) < 1e-12

# Section 3.1: E A_1^a = 3^a/(2^{1+a}-1) < 1 on (0,1) under the original law
for a in [k / 100 for k in range(1, 100)]:
    s = series(lambda e: 2.0 ** -e * (3 * 2.0 ** -e) ** a)
    assert abs(s - 3 ** a / (2 ** (1 + a) - 1)) < 1e-12 and s < 1
print('E A^a = 3^a/(2^(1+a)-1) < 1 for a = 0.01..0.99')
# exponential moment at 4/3 and the constant 6(3/4)^8
assert sum(Q(1, 2 ** e) * Q(4, 3) ** e for e in range(1, 400)) < 2
print('E (4/3)^e = 2;  6 (3/4)^8 =', float(6 * Q(3, 4) ** 8))
assert 6 * Q(3, 4) ** 8 < 1

# Section 3.2: r(a) = E_* A^-a = 3^{1-a}/(2^{2-a}-1) < 1 on (0,1)
best = None
for a in [k / 100 for k in range(1, 100)]:
    s = series(lambda e: 3 * 4.0 ** -e * (3 * 2.0 ** -e) ** -a)
    assert abs(s - 3 ** (1 - a) / (2 ** (2 - a) - 1)) < 1e-10 and s < 1
    best = min(best or (2, 0), (s, a))
print('E_* A^-a < 1 on (0,1); minimum', best)

# Section 2: lambda_p, its derivative at 2, and a p for eps = 0.01
lam = lambda p: 3 ** (p - 1) / (2 ** p - 1)
h = 1e-6
dl = (log(lam(2 + h)) - log(lam(2 - h))) / (2 * h)
print('lambda_2 =', lam(2), ' (log lambda)\'(2) =', dl, ' mu =', mu)
assert abs(dl - mu) < 1e-8 and lam(2) == 1
eps = 0.01
p_ok = [p / 1000 for p in range(2001, 3000) if log(lam(p / 1000)) < (p / 1000 - 2) * (mu + eps)]
print('eps=0.01: log lambda_p < (p-2)(mu+eps) holds for p in (2, %.3f]' % max(p_ok))
# log lambda convex, zero at 1 and 2, so lambda_p > 1 for p > 2
assert lam(1) == 1 and all(lam(p / 100) > 1 for p in range(201, 600))

# Section 7: E_p A^{-(t-1)} = (2^p-1)/(3^{t-1}(2^{p-t+1}-1)); at t=p equals 1/lambda_p
for p in (2.25, 2.5, 3, 4):
    f = lambda t: (2 ** p - 1) / (3 ** (t - 1) * (2 ** (p - t + 1) - 1))
    s = series(lambda e: (2 ** p - 1) * 2.0 ** (-p * e) * (3 * 2.0 ** -e) ** (-(p + 0.1 - 1)), 200)
    assert abs(s - f(p + 0.1)) < 1e-10
    assert abs(f(p) - 1 / lam(p)) < 1e-12
    tmax = max(t / 1000 for t in range(int(p * 1000) + 1, int((p + 1) * 1000))
               if f(t / 1000) < 1)
    print(f'p={p}: E_p A^-(t-1) at t=p is 1/lambda_p = {1 / lam(p):.4f}; <1 for t up to {tmax:.3f}')
print('constants_check PASS')
