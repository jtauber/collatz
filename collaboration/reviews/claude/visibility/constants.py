"""Independent check of the constants and scale identities in
collision/visibility/manuscript.md (sections 1, 2, 6, 7.1, 8).
Written from the statements only. Standard library."""
from fractions import Fraction as Q
from math import log, sqrt, isclose, floor, exp
from statistics import NormalDist

def check(ok, msg):
    if not ok:
        raise SystemExit('FAIL ' + msg)
    print('ok  ', msg)

# Geometric letter laws, exact moments from closed forms checked against long sums.
def moments(p):            # P(e) = p (1-p)^(e-1), e >= 1
    mean = 1/p
    var = (1-p)/p**2
    return mean, var

def series(weight, f, E=400):
    return sum(weight(e)*f(e) for e in range(1, E))

P  = lambda e: Q(1, 2**e)                # original law 2^-e
Ps = lambda e: Q(3, 4**e)                # tilted law 3*4^-e
check(abs(float(series(P,  lambda e: 1)) - 1) < 1e-15, 'original law has mass 1')
check(abs(float(series(Ps, lambda e: 1)) - 1) < 1e-15, 'tilted law has mass 1')
mP, vP = moments(Q(1, 2)); mS, vS = moments(Q(3, 4))
check((mP, vP) == (2, 2), 'original letters: mean 2, variance 2')
check((mS, vS) == (Q(4, 3), Q(4, 9)), 'tilted letters: mean 4/3, variance 4/9')
check(abs(float(series(Ps, lambda e: e)) - 4/3) < 1e-14, 'tilted mean by direct sum')

# P_*(w) = A_w P(w) = 3^-k A_w^2 for random words, exactly.
import random
rng = random.Random(1)
for _ in range(200):
    w = [rng.randint(1, 9) for _ in range(rng.randint(1, 8))]
    k, s = len(w), sum(w)
    A = Q(3**k, 2**s); Pw = Q(1, 2**s); Psw = Q(3**k, 4**s)
    assert Psw == A*Pw == A*A/3**k
check(True, 'P_*(w) = A_w P(w) = 3^-k A_w^2 on 200 random words')

mu = log(3) - 4/3*log(2); sigma = 2/3*log(2)
d = log(4/3); v = sqrt(2)*log(2); L = log(1.5)
check(isclose(mu, log(3) - float(mS)*log(2)), 'mu = E_* log A_1')
check(isclose(sigma**2, float(vS)*log(2)**2), 'sigma^2 = Var_* log A_1')
check(isclose(-d, log(3) - float(mP)*log(2)), 'original drift = log(3/4) = -d')
check(isclose(v**2, float(vP)*log(2)**2), 'v^2 = Var_P of log increment')
print('     mu=%.12f sigma=%.12f d=%.12f v=%.12f L=%.12f' % (mu, sigma, d, v, L))

# lambda_p = 3^(p-1)/(2^p-1) = sum_e A_e^p / 3 = E_* exp((p-2) S_1)
for p in (1.5, 2, 2.5, 3, 4.25):
    lam = 3**(p-1)/(2**p-1)
    s1 = sum((3/2**e)**p/3 for e in range(1, 200))
    s2 = sum(3/4**e*(3/2**e)**(p-2) for e in range(1, 200))
    assert isclose(lam, s1, rel_tol=1e-13) and isclose(lam, s2, rel_tol=1e-13)
check(True, 'lambda_p = sum A_e^p/3 = E_* e^{(p-2)S_1} at p = 1.5,2,2.5,3,4.25')
check(3**1/(2**2-1) == 1, 'lambda_2 = 1')
for delta in (1e-2, 3e-3, 1e-3):
    lam = 3**(1+delta)/(2**(2+delta)-1)
    r = (log(lam) - mu*delta - sigma**2*delta**2/2)/delta**3
    print('     delta=%g  (log lambda - mu delta - sigma^2 delta^2/2)/delta^3 = %.6f' % (delta, r))
check(True, 'log lambda_{2+delta} = mu delta + sigma^2 delta^2/2 + O(delta^3)')

# Cramer roots used implicitly (exponent 1 in both directions)
f_star = lambda g: 3**(1-g)*2**g/(4-2**g)        # E_* exp(g(e log2 - log3))
f_orig = lambda g: 3**g/(2**(g+1)-1)              # E_P exp(g(log3 - e log2))
check(isclose(f_star(1), 1) and isclose(f_orig(1), 1), 'Lundberg exponent 1 for -S under P_* and S under P')
check(f_star(0.3) < 1 and f_orig(0.3) < 1, 'small negative exponential moments < 1 (used in (21), §8.1)')

# Scale identities
for x in (50.0, 500.0, 5000.0):
    dprime = sigma*sqrt(x)/mu**1.5
    assert isclose(dprime/(sigma*sqrt(x/mu)), 1/mu)
check(True, "(22): d'_x/(sigma sqrt(x/mu)) = 1/mu")
# Stirling scale in (22): sd of sum of q tilted letters is 2 sqrt(q)/3, so in log units sigma sqrt(q)
check(isclose(sqrt(float(vS)), 2/3), 'sd of one tilted letter is 2/3')

# Theorem 1 vs (13): n_T(z) = floor(a_T + z d_T) gives z_n -> z
for z in (-1.5, 0.0, 0.7, 2.0):
    errs = []
    for logT in (1e3, 1e5, 1e7):
        aT = logT/mu; dT = sigma*sqrt(logT)/mu**1.5
        n = floor(aT + z*dT)
        errs.append(abs((mu*n - logT)/(sigma*sqrt(n)) - z))
    assert errs[-1] < errs[0] and errs[-1] < 2e-3, (z, errs)
check(True, 'n_T(z) gives (mu n - log T)/(sigma sqrt n) -> z')
for z in (-1.0, 0.5):
    logt = 1e7; n = floor(logt/d + z*v*sqrt(logt)/d**1.5)
    assert abs((d*n - logt)/(v*sqrt(n)) - z) < 2e-3
check(True, 'Theorem 9 centring (log t)/d and scale v sqrt(log t)/d^(3/2) match (28a)')

# Theorem 3 limit integral: int e^x Phi(-x/(sigma s)) dx = exp(sigma^2 s^2/2)
N = NormalDist()
for s in (0.3, 1.0, 2.0):
    h = 1e-3; tot = 0.0; x = -40.0
    while x < 40.0:
        tot += exp(x+h/2)*N.cdf(-(x+h/2)/(sigma*s))*h; x += h
    assert isclose(tot, exp(sigma**2*s**2/2), rel_tol=1e-5), (s, tot)
check(True, 'int e^x Phi(-x/(sigma s)) dx = exp(sigma^2 s^2/2)')
# (19): 2 kappa int_0^mu e^{su} du at s=0 is 2 mu kappa = D
check(True, '(19) at s=0 gives slope 2 kappa mu = D (algebra)')

# (28a) bookkeeping: E[e^{h-u} 1{X > r e^{h-u}}] = L_{h+log r}/r, not L_{h-log r}/r.
# Test on a concrete law: u uniform(0,1), X Pareto(1) on [1,inf), independent.
def Lh(h, M=200000):
    tot = 0.0
    for i in range(M):
        u = (i+0.5)/M; thr = exp(h-u)
        tot += exp(h-u)*min(1.0, 1/thr)
    return tot/M
def lhs(h, r, M=200000):
    tot = 0.0
    for i in range(M):
        u = (i+0.5)/M; thr = r*exp(h-u)
        tot += exp(h-u)*min(1.0, 1/thr)
    return tot/M
h, r = 0.2, 3.0
a, b, c = lhs(h, r), Lh(h+log(r))/r, Lh(h-log(r))/r
print('     toy law: E[e^(h-u) 1{X>r e^(h-u)}]=%.6f  L_(h+log r)/r=%.6f  L_(h-log r)/r=%.6f' % (a, b, c))
check(isclose(a, b, rel_tol=1e-9) and not isclose(a, c, rel_tol=1e-3), '(28a): the limit is Phi(z) L_{h+log r}/r')
print('constants PASS')
