"""Constants and algebra used in prefix.md, checked at high precision.

Run: uv run --offline --with mpmath --with sympy python -B constants.py
"""
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
beta = mp.log(3, 2) - 1
gamma = 1 + beta
p = 1 / gamma
q = 1 - p
print("beta  =", mp.nstr(beta, 30))
print("gamma =", mp.nstr(gamma, 30))
print("p     =", mp.nstr(p, 30), " q =", mp.nstr(q, 30))

# moments, forward steps (+beta w.p. p, -1 w.p. q) and reversed (-beta, +1)
for name, sgn in (("forward", 1), ("reverse", -1)):
    mom = {r: p * (sgn * beta) ** r + q * (-sgn) ** r for r in range(1, 7)}
    rho = mom[3] / mom[2]
    print("%s: mu1=%s mu2-beta=%s mu3=%s mu3+sgn*beta(1-beta)=%s mu5=%s rho=%s" % (
        name, mp.nstr(mom[1], 5), mp.nstr(mom[2] - beta, 5), mp.nstr(mom[3], 20),
        mp.nstr(mom[3] + sgn * beta * (1 - beta), 5), mp.nstr(mom[5], 20), mp.nstr(rho, 20)))

# symbolic harmonicity of K and the H6 drift, for a general centred step law
X, Y, m2, m3, m4, m5, m6, r = sp.symbols("X Y m2 m3 m4 m5 m6 rho")
mu = {0: 1, 1: 0, 2: m2, 3: m3, 4: m4, 5: m5, 6: m6}


def drift(f):
    """E f(X+xi, Y+eta) - f(X,Y) for independent centred xi, eta with moments mu."""
    a, b = sp.symbols("a b")
    g = sp.expand(f.subs({X: X + a, Y: Y + b}, simultaneous=True))
    poly = sp.Poly(g, a, b)
    out = 0
    for (i, j), coeff in poly.terms():
        out += coeff * mu[i] * mu[j]
    return sp.expand(out - f)


K = X * Y * (Y - X) * (X + Y - r)
dK = sp.factor(drift(K))
print("drift of K =", dK, "-> zero iff rho = m3/m2:", sp.simplify(dK.subs(r, m3 / m2)) == 0)
H4 = X * Y * (Y**2 - X**2)
H6 = X * Y**5 - X**5 * Y
dH6 = drift(H6)
claim = 10 * m2 * H4 + 10 * m3 * X * Y * (Y - X) + m5 * (X - Y)
print("H6 drift equals 10 m2 H4 + 10 m3 XY(Y-X) + m5 (X-Y):", sp.expand(dH6 - claim) == 0)
dH4 = sp.factor(drift(H4))
print("drift of H4 =", dH4)
# the cube used in prefix.md section 3
s = sp.symbols("s")
cube = drift((1 + X) ** 3).subs(Y, 0)
print("drift of (1+X)^3 =", sp.expand(cube), "; forward m3 < 0, so it is <= 3 beta (1+X)")

# exit signs, both directions, worst cases (X' just above the bottom of the exit interval)
for name, low, rho in (("forward", -1, beta - 1), ("reverse", -beta, 1 - beta)):
    # noncollision exit: low < X' <= 0, Y' >= X' + gamma
    m_shift = 2 + 2 * low + gamma - rho     # lower bound of 2 + X' + Y' - rho
    m_plain = 2 * low + gamma - rho         # lower bound of X' + Y' - rho
    print("%s: at a noncollision exit inf(2+X'+Y'-rho) = %s, inf(X'+Y'-rho) = %s;"
          " neither infimum is attained, so both are > 0 and K <= 0 there" % (
        name, mp.nstr(m_shift, 15), mp.nstr(m_plain, 15)))
    # inside comparability of shifted K with W: factor (2+X+Y-rho)/(2+X+Y), X+Y > gamma
    lo_f = (2 + gamma - abs(rho)) / (2 + gamma) if rho > 0 else 1
    hi_f = 1 if rho > 0 else (2 + gamma - rho) / (2 + gamma)
    print("   shifted K / W inside in [%s, %s]" % (mp.nstr(lo_f, 10), mp.nstr(hi_f, 10)))

# tie heights x = gamma(k-1) - (n-1), and the sixth-power inequality
xs = []
for n in range(5, 20001):
    k = int(mp.ceil(n / mp.log(3, 2)))
    if 3 ** k < 2 ** n:
        k += 1
    while 3 ** k <= 2 ** n:
        k += 1
    if 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3):
        xs.append((gamma * (k - 1) - (n - 1), n))
lo, hi = min(xs), max(xs)
print("ties 5..20000: %d ties, x in [%s (n=%d), %s (n=%d)]" % (
    len(xs), mp.nstr(lo[0], 12), lo[1], mp.nstr(hi[0], 12), hi[1]))
print("theoretical open interval: (1-beta, log2(8/3)-beta) = (%s, %s)" % (
    mp.nstr(1 - beta, 12), mp.nstr(mp.log(mp.mpf(8) / 3, 2) - beta, 12)))
W = lambda u, v: (1 + u) * (1 + v) * (v - u) * (2 + u + v)
print("W(x,x+gamma) over those ties in [%s, %s]" % (
    mp.nstr(min(W(x, x + gamma) for x, _ in xs), 8), mp.nstr(max(W(x, x + gamma) for x, _ in xs), 8)))
C6 = (1 - (mp.mpf(2) / 3) ** (mp.mpf(1) / 5)) ** -5
f = lambda t: ((1 + t) ** 6 - mp.mpf(3) / 2) / t ** 6
grid = [mp.mpf(i) / 1000 for i in range(-20000, 20001) if i]
worst = max(f(t) for t in grid)
print("|a+b|^6 <= 1.5|a|^6 + C|b|^6: convexity gives C = %s; max over grid of needed C = %s" % (
    mp.nstr(C6, 10), mp.nstr(worst, 10)))

# the recursion M_t <= 1.5 M_{floor(t/2)} + (1+t): growth of the extremal solution
M = [1.0]
for t in range(1, 1 << 20):
    M.append(1.5 * M[t // 2] + (1 + t))
print("extremal M_t/(1+t): max over t < 2^20 = %.6f (bounded, consistent with M_t << 1+t)" %
      max(M[t] / (1 + t) for t in range(len(M))))
print("W(u,v) <= 2(1+u)(1+v)^3 for 0<u<v: (v-u)<=1+v and 2+u+v<=2(1+v): trivially true")
print("first two bits forced: 3^1>2^1, 3^1<2^2, 3^2>2^2 ->", 3 > 2, 3 < 4, 9 > 4,
      "; 110 and 111 positive:", 9 > 8, 27 > 8)
