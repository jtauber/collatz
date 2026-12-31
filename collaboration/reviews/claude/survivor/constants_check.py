"""Independent check of the constants in astra-31/survivor.md (Claude review).

Written from the statements, not from constants.py.  Standard library only.

* Exact (Fraction) parts: monic orthogonal polynomials P_k of chi^2_3 from the
  moments (2k+1)!!, their norms, the coefficients c_k(y) of hierarchy section 3,
  and the Gaussian-quadrature identity giving the coefficient -c.
* High-precision (Decimal, 60 digits) parts: the L1 problem
      min_a  int |P_d + sum_{i=1}^{d-1} a_i P_i| dgamma
  is solved by Newton's method on the gradient int sgn(R) P_i dgamma, every
  integral being evaluated through lower incomplete gamma functions on the
  sign intervals (no integration by parts).  The minimum is then confirmed by
  a derivative-free golden-section search for b=1 and by random
  perturbations for b=2,3.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Fr
from math import factorial
import random
import time

getcontext().prec = 60
T0 = time.time()


# ---------- exact algebra ----------------------------------------------------
def moment(k):                       # E x^k under chi^2_3 = (2k+1)!!
    m = 1
    for i in range(k):
        m *= 2 * i + 3
    return m


def pmul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def padd(a, b, s=1):
    n = max(len(a), len(b))
    a = a + [Fr(0)] * (n - len(a))
    b = b + [Fr(0)] * (n - len(b))
    return [x + s * y for x, y in zip(a, b)]


def integ(a):                        # int poly dgamma, coefficients low->high
    return sum(c * moment(k) for k, c in enumerate(a))


def monic_orth(n):
    P = [[Fr(1)]]
    for k in range(1, n + 1):
        p = [Fr(0)] * k + [Fr(1)]
        for q in P:
            p = padd(p, q, -integ(pmul(p, q)) / integ(pmul(q, q)))
        P.append(p)
    return P


P = monic_orth(6)
assert P[2] == [15, -10, 1], P[2]
for k in range(7):
    assert integ(pmul(P[k], P[k])) == factorial(2 * k + 1)
    for l in range(k):
        assert integ(pmul(P[k], P[l])) == 0
print("P_k exact: P_2 = x^2-10x+15; ||P_k||^2 = (2k+1)! for k<=6; orthogonal")

# c_k(y) = [h^k] e^{-h/2} sinh(sqrt(yh))/sqrt(yh) as a polynomial in y.
def ck(k):
    out = [Fr(0)] * (k + 1)
    for m in range(k + 1):           # y^m h^m /(2m+1)!  times (-1/2)^{k-m} h^{k-m}/(k-m)!
        out[m] += Fr(1, factorial(2 * m + 1)) * Fr(-1, 2) ** (k - m) / factorial(k - m)
    return out


for k in range(7):
    c = ck(k)
    assert c[-1] == Fr(1, factorial(2 * k + 1))
    assert integ(c) == (1 if k == 0 else 0)
print("c_k exact: leading coefficient 1/(2k+1)!, gamma-mean delta_{k0} for k<=6")

# Gauss rule with b nodes matches moments to 2b-1; its 2b-th moment deficit is
# ||P_b||^2, so c_d(rule) - c_d(*) = -(2b+1)!/(4b+1)!.  Check via the exact
# identity  sum w x^{2b} = int (x^{2b} - P_b^2) dgamma  (the rule kills P_b^2).
for b in (1, 2, 3):
    d = 2 * b
    x2b = [Fr(0)] * d + [Fr(1)]
    rule_moment = integ(padd(x2b, pmul(P[b], P[b]), -1))
    deficit = rule_moment - moment(d)
    assert deficit == -factorial(2 * b + 1)
    cd = ck(d)
    # lower moments agree, so only the top coefficient contributes
    coef = cd[-1] * deficit
    c = Fr(factorial(2 * b + 1), factorial(4 * b + 1))
    assert coef == -c
    print(f"b={b}: degree-{d} moment difference -(2b+1)! = {deficit}; "
          f"c = {c} = {float(c):.6g}")


# ---------- high-precision numerics -----------------------------------------
def pi_dec():
    getcontext().prec += 10
    # Machin
    def arctan_inv(n):
        x = D(1) / n
        x2 = x * x
        s, term, k = D(0), x, 0
        while True:
            t = term / (2 * k + 1)
            if t == 0 or abs(t) < D(10) ** (-(getcontext().prec + 2)):
                break
            s += t if k % 2 == 0 else -t
            term *= x2
            k += 1
        return s
    p = 4 * (4 * arctan_inv(5) - arctan_inv(239))
    getcontext().prec -= 10
    return +p


PI = pi_dec()
SQPI = PI.sqrt()
SQ2PI = (2 * PI).sqrt()


def lower_gamma(s, z):
    """gamma(s,z) = z^s e^-z sum z^n / (s(s+1)...(s+n)), s>0, z>=0."""
    if z == 0:
        return D(0)
    total, term, n = D(0), 1 / s, 0
    eps = D(10) ** (-(getcontext().prec + 5))
    while True:
        total += term
        n += 1
        term = term * z / (s + n)
        if term < eps * total and n > z:
            break
    return total * (z ** s) * (-z).exp()


GAMMA_FULL = {}


def G(k, X):
    """int_0^X x^k dgamma(x); X=None means infinity."""
    if X is None:
        return D(moment(k))
    s = D(2 * k + 3) / 2
    return D(2) ** (k + 1) / SQPI * lower_gamma(s, X / 2)


def peval(coefs, x):
    v = D(0)
    for c in reversed(coefs):
        v = v * x + c
    return v


def pderiv(coefs):
    return [k * c for k, c in enumerate(coefs)][1:]


def real_pos_roots(coefs, hi=80):
    """Simple positive roots by scanning in floats, refining by Newton in Decimal."""
    fc = [float(c) for c in coefs]
    f = lambda x: sum(c * x ** k for k, c in enumerate(fc))
    grid = [hi * (i / 20000) ** 2 for i in range(20001)]
    roots = []
    for a, b in zip(grid, grid[1:]):
        if f(a) == 0:
            roots.append(a)
        elif f(a) * f(b) < 0:
            lo, up = a, b
            for _ in range(80):
                mid = (lo + up) / 2
                if f(lo) * f(mid) <= 0:
                    up = mid
                else:
                    lo = mid
            roots.append((lo + up) / 2)
    dc = pderiv(coefs)
    out = []
    for r in roots:
        x = D(repr(r))
        for _ in range(60):
            step = peval(coefs, x) / peval(dc, x)
            x -= step
            if abs(step) < D(10) ** -55:
                break
        out.append(x)
    return out


def abs_integral(coefs, roots):
    """int |R| dgamma, R positive at +infinity, using the given sign changes."""
    cuts = [D(0)] + roots + [None]
    deg = len(coefs) - 1
    Gs = [[G(k, X) if X is not None else D(moment(k)) for k in range(deg + 1)]
          for X in cuts]
    total = D(0)
    n = len(roots)
    for m in range(n + 1):
        sign = 1 if (n - m) % 2 == 0 else -1
        seg = sum(D(c) * (Gs[m + 1][k] - Gs[m][k]) for k, c in enumerate(coefs))
        total += sign * seg
    return total


def sign_moments(roots, deg):
    """int sgn(R) x^k dgamma for k<=deg, R monic with exactly these sign changes."""
    cuts = [D(0)] + roots + [None]
    Gs = [[G(k, X) if X is not None else D(moment(k)) for k in range(deg + 1)]
          for X in cuts]
    n = len(roots)
    out = []
    for k in range(deg + 1):
        s = D(0)
        for m in range(n + 1):
            sign = 1 if (n - m) % 2 == 0 else -1
            s += sign * (Gs[m + 1][k] - Gs[m][k])
        out.append(s)
    return out


def density(x):
    return x.sqrt() * (-x / 2).exp() / SQ2PI


def build(a, d):
    R = [D(c.numerator) / D(c.denominator) for c in P[d]]
    for i, ai in enumerate(a, start=1):
        Pi = [D(c.numerator) / D(c.denominator) for c in P[i]]
        for k, c in enumerate(Pi):
            R[k] += ai * c
    return R


def solve(d):
    a = [D(0)] * (d - 1)                     # start at P_d itself
    Pd = [[D(c.numerator) / D(c.denominator) for c in P[i]] for i in range(d + 1)]
    for it in range(100):
        R = build(a, d)
        roots = real_pos_roots(R)
        assert len(roots) == d, (d, roots)
        sm = sign_moments(roots, d)
        g = [sum(c * sm[k] for k, c in enumerate(Pd[i])) for i in range(1, d)]
        if max(abs(x) for x in g) < D(10) ** -50:
            return a, R, roots
        dR = pderiv(R)
        H = [[D(0)] * (d - 1) for _ in range(d - 1)]
        for x in roots:
            w = 2 * density(x) / abs(peval(dR, x))
            vals = [peval(Pd[i], x) for i in range(1, d)]
            for i in range(d - 1):
                for k in range(d - 1):
                    H[i][k] += w * vals[i] * vals[k]
        # solve H delta = -g
        M = [row[:] + [-gi] for row, gi in zip(H, g)]
        n = d - 1
        for i in range(n):
            piv = max(range(i, n), key=lambda r: abs(M[r][i]))
            M[i], M[piv] = M[piv], M[i]
            for r in range(n):
                if r != i:
                    f = M[r][i] / M[i][i]
                    M[r] = [x - f * y for x, y in zip(M[r], M[i])]
        delta = [M[i][n] / M[i][i] for i in range(n)]
        # damped step keeping d positive simple roots
        lam = D(1)
        while True:
            trial = [x + lam * y for x, y in zip(a, delta)]
            if len(real_pos_roots(build(trial, d))) == d:
                break
            lam /= 2
        a = trial
    raise RuntimeError("Newton did not converge")


results = {}
for b in (1, 2, 3):
    d = 2 * b
    t0 = time.time()
    a, R, roots = solve(d)
    c = D(factorial(2 * b + 1)) / D(factorial(4 * b + 1))
    F = abs_integral(R, roots)
    const = c / 2 * F
    Fsim = abs_integral(build([D(0)] * (d - 1), d),
                        real_pos_roots(build([D(0)] * (d - 1), d)))
    sim = c / 2 * Fsim
    # equal w(x)|R'(x)|, w = x^{3/2} e^{-x/2}
    dR = pderiv(R)
    ws = [x ** D("1.5") * (-x / 2).exp() * abs(peval(dR, x)) for x in roots]
    spread = (max(ws) - min(ws)) / max(ws)
    alt = 2 * c * ws[0] / SQ2PI
    results[b] = (a, roots, const, sim, spread, alt)
    print(f"\nb={b} (d={d}), {time.time()-t0:.1f}s")
    print("  a_i      =", [f"{float(x):.15g}" for x in a])
    print("  roots    =", [f"{float(x):.12g}" for x in roots])
    print(f"  optimal constant (c/2) min int|R| = {const:.25f}")
    print(f"  via 2c w(x)|R'(x)|/sqrt(2pi)       = {alt:.25f}")
    print(f"  relative spread of w|R'| over roots = {float(spread):.3e}")
    print(f"  simultaneous constant (c/2) int|P_d| = {sim:.20f}")
    print(f"  ratio optimal/simultaneous = {float(const/sim):.10f}")

# ---------- derivative-free confirmation of the minimum ---------------------
print("\nDerivative-free checks")
# b=1: golden section on F(a) = int |P_2 + a P_1|
def F1(a):
    R = build([a], 2)
    rr = real_pos_roots(R)
    assert len(rr) == 2
    return abs_integral(R, rr)

lo, hi = D(0), D(5)
gr = (D(5).sqrt() - 1) / 2
x1, x2 = hi - gr * (hi - lo), lo + gr * (hi - lo)
f1, f2 = F1(x1), F1(x2)
for _ in range(120):
    if f1 < f2:
        hi, x2, f2 = x2, x1, f1
        x1 = hi - gr * (hi - lo)
        f1 = F1(x1)
    else:
        lo, x1, f1 = x1, x2, f2
        x2 = lo + gr * (hi - lo)
        f2 = F1(x2)
amin = (lo + hi) / 2
print(f"  b=1 golden section: a* = {float(amin):.12g}, "
      f"(c/2)F = {float(D(1)/40*F1(amin)):.15g}")

random.seed(1)
for b in (2, 3):
    d = 2 * b
    a, _, const, _, _, _ = results[b]
    c = D(factorial(2 * b + 1)) / D(factorial(4 * b + 1))
    worst = None
    for _ in range(40):
        eps = [D(repr(random.uniform(-1, 1) * 1e-3)) for _ in a]
        tr = [x + e for x, e in zip(a, eps)]
        R = build(tr, d)
        rr = real_pos_roots(R)
        val = c / 2 * abs_integral(R, rr)
        diff = val - const
        worst = diff if worst is None else min(worst, diff)
    print(f"  b={b}: 40 random perturbations of size 1e-3, smallest increase "
          f"= {float(worst):.3e} (positive means local minimum)")

print(f"\ntotal time {time.time()-T0:.1f}s")
