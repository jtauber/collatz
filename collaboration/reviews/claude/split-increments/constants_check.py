"""Constants and elementary inequalities in SplitIncrements.md, at 40 digits.

Claude review code. Run: uv run --offline --with mpmath python -B constants_check.py
"""
import random
from fractions import Fraction as Q
from mpmath import mp, mpf, log, sqrt, findroot, nsum, inf, exp

mp.dps = 40


def require(ok, tag):
    if not ok:
        raise AssertionError(tag)


print("Section 2 and 3 constants")
s = nsum(lambda e: (3/mpf(2)**e)**2, [1, inf])
print(" sum (3/2^e)^2           =", s)
require(abs(s-3) < mpf(10)**-35, "sum squares")
s1 = nsum(lambda e: 3*mpf(4)**-e, [1, inf])
print(" sum 3*4^-e              =", s1)
Ee = nsum(lambda e: e*3*mpf(4)**-e, [1, inf])
print(" E[e] under 3*4^-e       =", Ee, "(4/3)")
mean = 2*log(3) - mpf(8)/3*log(2)
mu = log(3) - mpf(4)/3*log(2)
print(" 2 log 3 - (8/3) log 2   =", mean, " = 2*mu, mu =", mu)
require(mean > 0 and abs(mean - 2*mu) < mpf(10)**-35, "mean")
odd2 = nsum(lambda k: (3/mpf(2)**(2*k+1))**2, [0, inf])
even2 = nsum(lambda k: (3/mpf(2)**(2*k+2))**2, [0, inf])
odd1 = nsum(lambda k: 3/mpf(2)**(2*k+1), [0, inf])
even1 = nsum(lambda k: 3/mpf(2)**(2*k+2), [0, inf])
print(" one-parity sums, power 2:", odd2, even2, " power 1:", odd1, even1)
require(abs(odd1-2) < mpf(10)**-35 and odd2 < 3, "parity sums")


def psi(theta, a):
    # E exp(-theta (X - a)), X = log((3/2^e)^2), e ~ 3*4^-e; finite for theta < 1
    return exp(theta*a) * mpf(9)**(-theta) * 3*mpf(4)**(theta-1)/(1-mpf(4)**(theta-1))


print()
print("Chernoff factor in (6): min over theta of E exp(-theta(X-a)) < 1 for a below the mean")
for a in (mpf('0.1'), mpf('0.2'), mpf('0.3'), mpf('0.34')):
    best = min((psi(mpf(k)/1000, a), mpf(k)/1000) for k in range(1, 999))
    print(f" a = {float(a):.2f}: min psi = {float(best[0]):.6f} at theta = {float(best[1]):.3f};"
          f"  delta must be < a/log 3 = {float(a/log(3)):.4f}")
    require(best[0] < 1, "chernoff")
a = mean
best = min(psi(mpf(k)/1000, a) for k in range(1, 999))
print(f" a = mean: min psi = {float(best):.12f} (no margin, as expected)")

print()
print("Jensen constant: ||Tg||_p <= 3^(1-1/p)||g||_p; checked on random step functions")
rnd = random.Random(1)
for trial in range(200):
    # g on Z/3^u, T g on Z/3^(u+1) by direct sum over exponents (truncated, tail < 1e-30)
    u = rnd.choice([1, 2, 3])
    N = 3**u
    g = [rnd.random()**4*10 for _ in range(N)]
    m = 3*N
    Tg = [mpf(0)]*m
    for e in range(1, 60):
        inv = pow(2, -e, m)
        w = (mpf(3)/2**e)**2
        for y in range(N):
            x = (3*y+1)*inv % m
            Tg[x] += w*g[y]
    pw = mpf(rnd.choice([1.25, 1.5, 2, 3]))
    lhs = (sum(v**pw for v in Tg)/m)**(1/pw)
    rhs = mpf(3)**(1-1/pw)*(sum(mpf(v)**pw for v in g)/N)**(1/pw)
    require(lhs <= rhs*(1+mpf(10)**-20), "jensen")
    ratio_int = (sum(Tg)/m)/(sum(g)/N)
    require(abs(ratio_int-1) < mpf(10)**-15, "T preserves integrals")
print(" 200 random cases: Jensen bound holds and T preserves integrals")

print()
print("Binary entropy: sup h2(x)/sqrt(x) on (0,1]")
h2 = lambda x: -x*log(x, 2)-(1-x)*log(1-x, 2) if 0 < x < 1 else mpf(0)
c0 = max(h2(mpf(k)/10**5)/sqrt(mpf(k)/10**5) for k in range(1, 10**5))
print(" c0 =", mp.nstr(c0, 12))

print()
print("(15) on random nonnegative vectors: |Phi(v)-Phi(w)| <= (log2 N + c0) sqrt(eps L)")


def Phi(v):
    t = sum(v)
    return sum(x*log(t/x, 2) for x in v if x > 0) if t > 0 else mpf(0)


worst = 0
for trial in range(3000):
    N = rnd.choice([2, 3, 5, 10, 30])
    v = [mpf(rnd.random())**rnd.choice([1, 3, 8]) for _ in range(N)]
    w = list(v)
    k = rnd.randrange(N)
    for _ in range(rnd.choice([1, 2, N])):
        i = rnd.randrange(N)
        w[i] = max(mpf(0), w[i] + mpf(rnd.random()-0.5)*mpf(10)**(-rnd.randrange(0, 8)))
    if rnd.random() < 0.3:
        w[k] = mpf(0)
    eps = sum(abs(x-y) for x, y in zip(v, w))
    L = sum(v)+sum(w)
    if eps == 0:
        continue
    lhs = abs(Phi(v)-Phi(w))
    rhs = (log(N, 2)+c0)*sqrt(eps*L)
    worst = max(worst, lhs/rhs)
    require(lhs <= rhs, "(15)")
print(f" 3000 random cases, worst ratio lhs/rhs = {float(worst):.4f}")

print()
print("Lipschitz constant 3 for Phi(v) = sum_i v_i F(shift_i v/|v|), random 1-Lipschitz F")
worst = 0
for trial in range(2000):
    N = rnd.choice([2, 4, 8])
    gfun = [rnd.uniform(-1, 1) for _ in range(-N, N+1)]   # F(pi) = sum_j g(j) pi(j), |g| <= 1
    mode = rnd.choice(["lin", "max", "zero"])

    def F(pi):
        if mode == "lin":
            return sum(gfun[j+N]*pi.get(j, 0) for j in range(-N, N+1))
        if mode == "max":
            return max(pi.values())
        return pi.get(0, 0)

    def PhiF(v):
        t = sum(v)
        if t == 0:
            return 0
        return sum(v[i]*F({j-i: v[j]/t for j in range(len(v))}) for i in range(len(v)))

    v = [rnd.random()**3 for _ in range(N)]
    w = [max(0.0, x + rnd.uniform(-0.3, 0.3)) for x in v]
    eps = sum(abs(x-y) for x, y in zip(v, w))
    if eps == 0:
        continue
    ratio = abs(PhiF(v)-PhiF(w))/eps
    worst = max(worst, ratio)
    require(ratio <= 3+1e-12, "lipschitz 3")
print(f" 2000 random cases, worst ratio = {worst:.4f} (bound 3)")

print()
print("Arithmetic facts")
def v3(k):
    c = 0
    while k % 3 == 0:
        k //= 3
        c += 1
    return c
require(all(v3(4**i-1) == 1+v3(i) for i in range(1, 3001)), "v3")
for j in range(1, 13):
    m = 3**j
    o = 1
    x = 2
    while x != 1:
        x = x*2 % m
        o += 1
    require(o == 2*3**(j-1), "order of 2")
print(" v_3(4^i-1) = 1+v_3(i) for i <= 3000; ord(2 mod 3^j) = 2*3^(j-1) for j <= 12")
for h in range(1, 7):
    m = 3**h
    P = 2*3**(h-1)
    for e in range(1, 4*P):
        for y in range(3**(h-1)):
            require((3*y+1)*pow(2, -e, m) % m == (3*y+1)*pow(2, -(e+P), m) % m, "same map")
print(" letters congruent mod 2*3^(h-1) give the same map Z/3^(h-1) -> Z/3^h, h <= 6")
print(" rounding: e_max < 1/(1-2^-p') =", [str(1/(1-Q(1, 2**pp))) for pp in (1, 2)])
print(" scores through n=11:", sum((n+1)**2 for n in range(12)),
      "; triples 1<=h<=n<=5, d<=n+1:", sum(n*(n+1) for n in range(1, 6)))
n = 11
err = Q(2*(n+1)*(n*2**(n+2)+1+2*n), 2**84)
print(f" rounding radius at n = 11, scale 2^84: {float(err):.3e} (unnormalised)")
ok = all(min(1, u+v) == u + min(v, 1-u) for u in [k/20 for k in range(21)] for v in [k/20 for k in range(41)])
print(" u + min(v, 1-u) = min(1, u+v) on a grid:", ok)
require(ok, "minlimit")
print("All checks passed.")
