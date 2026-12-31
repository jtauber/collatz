"""Independent check of astra-31/windows.md and its LOG follow-up.

Written from the statements, not from windows.py or constants.py.
gamma = chi^2_3.  F(a) = (c/2) int |P_d + sum a_i P_i| dgamma,
(S_u a)_i = u^(d-i) a_i, M(rho) = min_a max_{rho<=u<=1} F(S_u a).

Method: exact rational orthogonal polynomials from the moments
(2n+1)!!; F and its gradient by integrating each monomial over the
sign intervals with the regularised incomplete gamma function
(mpmath.gammainc), roots by mpmath.polyroots; Hessian by central
differences of the gradient (also compared with the closed formula);
minimax over [rho,1] solved as a two-point certificate (Newton on
weights and coefficients), then checked on a fine grid of u.

Run: uv run --offline --with mpmath python -B wcheck.py
"""
import sys
import time
from fractions import Fraction
from math import comb, factorial, prod

import mpmath as mp

mp.mp.dps = 40


# ---------- exact orthogonal polynomials ----------
def moment(n):
    return prod(2 * k + 3 for k in range(n))  # E x^n = 3*5*...*(2n+1)


def inner(p, q):
    return sum(pi * qj * moment(i + j) for i, pi in enumerate(p) for j, qj in enumerate(q))


def monic_orthogonal(n):
    P = [[Fraction(1)]]
    for k in range(1, n + 1):
        xk = [Fraction(0)] * k + [Fraction(1)]
        p = xk[:]
        for Pi in P:
            coef = inner(xk, Pi) / inner(Pi, Pi)
            for i, v in enumerate(Pi):
                p[i] -= coef * v
        P.append(p)
    return P


# ---------- integrals against gamma ----------
def mono_int(n, X):
    """int_0^X x^n dgamma, X may be mp.inf."""
    if X == mp.inf:
        return mp.mpf(moment(n))
    # x = 2y, dgamma = y^(1/2) e^(-y) dy / Gamma(3/2)
    return mp.mpf(2) ** n * mp.gammainc(n + mp.mpf(3) / 2, 0, X / 2) / mp.gamma(mp.mpf(3) / 2)


class Problem:
    def __init__(self, b):
        self.b = b
        self.d = d = 2 * b
        self.c = mp.mpf(factorial(d + 1)) / factorial(2 * d + 1)
        self.P = monic_orthogonal(d)
        self.Pm = [[mp.mpf(v.numerator) / v.denominator for v in p] for p in self.P]

    def R(self, a):
        d = self.d
        coef = [mp.mpf(0)] * (d + 1)
        for i, v in enumerate(self.Pm[d]):
            coef[i] += v
        for i in range(1, d):
            for k, v in enumerate(self.Pm[i]):
                coef[k] += a[i - 1] * v
        return coef

    def intervals(self, a):
        coef = self.R(a)
        rts = mp.polyroots(coef[::-1], maxsteps=200, extraprec=60)
        real = sorted(mp.re(r) for r in rts if abs(mp.im(r)) < mp.mpf(10) ** (-25) and mp.re(r) > 0)
        # signs of R between consecutive positive real roots
        cuts = [mp.mpf(0)] + real + [mp.inf]
        tab = {}
        for X in cuts:
            tab[X] = [mono_int(n, X) for n in range(self.d + 1)]
        out = []
        for lo, hi in zip(cuts, cuts[1:]):
            mid = (lo + hi) / 2 if hi != mp.inf else lo + 1
            s = mp.sign(mp.polyval(coef[::-1], mid))
            out.append((s, [tab[hi][n] - tab[lo][n] for n in range(self.d + 1)]))
        return coef, real, out

    def F(self, a):
        coef, _, ivs = self.intervals(a)
        return self.c / 2 * mp.fsum(s * mp.fsum(cn * I[n] for n, cn in enumerate(coef)) for s, I in ivs)

    def grad(self, a):
        _, _, ivs = self.intervals(a)
        g = []
        for i in range(1, self.d):
            g.append(self.c / 2 * mp.fsum(s * mp.fsum(cn * I[n] for n, cn in enumerate(self.Pm[i])) for s, I in ivs))
        return g

    def hess_fd(self, a, h=mp.mpf(10) ** -15):
        n = self.d - 1
        H = mp.matrix(n, n)
        for l in range(n):
            ap = list(a); am = list(a)
            ap[l] += h; am[l] -= h
            gp, gm = self.grad(ap), self.grad(am)
            for i in range(n):
                H[i, l] = (gp[i] - gm[i]) / (2 * h)
        return (H + H.T) / 2

    def hess_formula(self, a):
        """Note's formula c * sum gamma'(x) P_i P_l / |R'| over roots."""
        coef, real, _ = self.intervals(a)
        dcoef = [k * coef[k] for k in range(1, len(coef))]
        n = self.d - 1
        H = mp.matrix(n, n)
        for x in real:
            dens = mp.sqrt(x / (2 * mp.pi)) * mp.exp(-x / 2)
            Rp = abs(mp.polyval(dcoef[::-1], x))
            vals = [mp.polyval(self.Pm[i][::-1], x) for i in range(1, self.d)]
            for i in range(n):
                for l in range(n):
                    H[i, l] += self.c * dens * vals[i] * vals[l] / Rp
        return H

    def S(self, u, a):
        return [mp.mpf(u) ** (self.d - i) * a[i - 1] for i in range(1, self.d)]

    def minimise(self, a0=None):
        n = self.d - 1
        a = list(a0) if a0 else [mp.mpf(0)] * n
        f = self.F(a)
        for it in range(100):
            g = self.grad(a)
            if max(abs(x) for x in g) < mp.mpf(10) ** -32:
                break
            H = self.hess_fd(a)
            step = mp.lu_solve(H, mp.matrix(g))
            lam = mp.mpf(1)
            while True:
                trial = [a[i] - lam * step[i] for i in range(n)]
                ft = self.F(trial)
                if ft <= f or lam < mp.mpf(10) ** -12:
                    break
                lam /= 2
            a, f = trial, ft
        return a, f

    def two_point(self, rho, a0, p0=mp.mpf(1) / 2):
        """Solve p*grad(F o S_rho)(a) + (1-p)*grad F(a) = 0, F(S_rho a) = F(a)."""
        rho = mp.mpf(rho)
        n = self.d - 1
        Srho = [rho ** (self.d - i) for i in range(1, self.d)]

        def G(z):
            a, p = z[:n], z[n]
            g1 = self.grad(self.S(rho, a))
            g0 = self.grad(a)
            eq = [p * Srho[i] * g1[i] + (1 - p) * g0[i] for i in range(n)]
            eq.append((self.F(self.S(rho, a)) - self.F(a)) / self.c)
            return eq

        z = list(a0) + [p0]
        for it in range(60):
            r = G(z)
            if max(abs(x) for x in r) < mp.mpf(10) ** -34:
                break
            h = mp.mpf(10) ** -16
            J = mp.matrix(n + 1, n + 1)
            for k in range(n + 1):
                zp = list(z); zm = list(z)
                zp[k] += h; zm[k] -= h
                rp, rm = G(zp), G(zm)
                for i in range(n + 1):
                    J[i, k] = (rp[i] - rm[i]) / (2 * h)
            dz = mp.lu_solve(J, mp.matrix(r))
            z = [z[k] - dz[k] for k in range(n + 1)]
        a, p = z[:n], z[n]
        return a, p, self.F(a), max(abs(x) for x in G(z))

    def grid_check(self, rho, a, value, N=400):
        """max over interior grid of F(S_u a) minus value (should be < 0)."""
        rho = mp.mpf(rho)
        worst = -mp.inf
        for k in range(1, N):
            u = rho + (1 - rho) * k / N
            worst = max(worst, self.F(self.S(u, a)) - value)
        return worst


# ---------- finite-field irreducibility (Rabin) ----------
def pmod(a, f, p):
    a = [x % p for x in a]
    df = len(f) - 1
    while len(a) - 1 >= df and any(a):
        while a and a[-1] == 0:
            a.pop()
        if len(a) - 1 < df:
            break
        q = a[-1] * pow(f[-1], -1, p) % p
        sh = len(a) - 1 - df
        for i, v in enumerate(f):
            a[sh + i] = (a[sh + i] - q * v) % p
        while a and a[-1] == 0:
            a.pop()
    return a or [0]


def pmul(a, b, f, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return pmod(r, f, p)


def ppow_x(e, f, p):
    result, base = [1], [0, 1]
    while e:
        if e & 1:
            result = pmul(result, base, f, p)
        base = pmul(base, base, f, p)
        e >>= 1
    return result


def pgcd(a, b, p):
    a = [x % p for x in a]
    b = [x % p for x in b]
    while any(b):
        while b and b[-1] == 0:
            b.pop()
        a = pmod(a, b, p)
        a, b = b, a
    while a and a[-1] == 0:
        a.pop()
    return a


def irreducible_mod(f, p):
    n = len(f) - 1
    if f[-1] % p == 0:
        return False
    xp = ppow_x(p ** n, f, p)
    xm = pmod([0, 1], f, p)
    diff = [(u - v) % p for u, v in zip(xp + [0] * (n + 1), xm + [0] * (n + 1))]
    if any(diff):
        return False
    for q in [q for q in range(2, n + 1) if n % q == 0 and all(q % r for r in range(2, q))]:
        h = ppow_x(p ** (n // q), f, p)
        h = h + [0] * (2 - len(h)) if len(h) < 2 else h[:]
        h[1] = (h[1] - 1) % p
        g = pgcd([x % p for x in f], h, p)
        if len(g) > 1:
            return False
    return True


def primes(n):
    return [q for q in range(2, n) if all(q % r for r in range(2, int(q ** 0.5) + 1))]


def main():
    t0 = time.time()
    out = []

    def say(*s):
        line = " ".join(str(x) for x in s)
        print(line)
        out.append(line)
        sys.stdout.flush()

    # 1. polynomials: closed form, norms, irreducibility
    Pall = monic_orthogonal(40)
    ok = True
    for d in range(0, 41):
        closed = [(-1) ** (d - k) * comb(d, k) * prod(2 * m + 1 for m in range(k + 1, d + 1)) for k in range(d + 1)]
        ok &= [Fraction(x) for x in closed] == Pall[d]
        ok &= inner(Pall[d], Pall[d]) == factorial(2 * d + 1)
    say("P_d closed form (-1)^(d-k) C(d,k) prod_{m=k+1}^d (2m+1) and norm^2=(2d+1)! for d<=40:", ok)
    irr = {}
    for d in range(2, 41, 2):
        f = [int(x) for x in Pall[d]]
        irr[d] = next((p for p in primes(400) if irreducible_mod(f, p)), None)
    say("first prime p with P_d irreducible mod p, d=2..40 even:", irr)

    for b in (1, 2, 3):
        pr = Problem(b)
        d = pr.d
        say(f"\n=== b={b}, d={d}, c={mp.nstr(pr.c, 12)} ===")
        g0 = pr.grad([mp.mpf(0)] * (d - 1))
        say("grad F(0):", [mp.nstr(x, 12) for x in g0])
        F0 = pr.F([mp.mpf(0)] * (d - 1))
        say("F(0) =", mp.nstr(F0, 15))
        a_star, Fs = pr.minimise()
        say("a_* =", [mp.nstr(x, 15) for x in a_star])
        say("F(a_*) =", mp.nstr(Fs, 15))
        _, rts, _ = pr.intervals(a_star)
        say("roots of R_{a_*}:", [mp.nstr(x, 12) for x in rts])
        Hfd = pr.hess_fd(a_star)
        Hfo = pr.hess_formula(a_star)
        diff = max(abs(Hfd[i, j] - Hfo[i, j]) for i in range(d - 1) for j in range(d - 1))
        say("Hessian: max |finite difference - formula| =", mp.nstr(diff, 5))
        ev = mp.eigsy(Hfd)[0]
        say("Hessian eigenvalues:", [mp.nstr(ev[i], 8) for i in range(d - 1)])
        Da = [(d - i) * a_star[i - 1] for i in range(1, d)]
        Bq = mp.fsum(Da[i] * Hfd[i, j] * Da[j] for i in range(d - 1) for j in range(d - 1)) / 8
        say("narrow-end coefficient (Da)^T H (Da)/8 =", mp.nstr(Bq, 15))

        # direct minimax near rho = 1
        say("eps, p, residual, interior slack, (M-F*)/eps^2")
        data = []
        a_prev = None
        for e in ["1e-2", "5e-3", "2e-3", "1e-3", "5e-4"]:
            eps = mp.mpf(e)
            rho = 1 - eps
            if a_prev is None:
                start = pr.S(1 / mp.sqrt(rho), a_star)
            else:
                start = pr.S(1 / mp.sqrt(rho), a_star)
            a, p, val, res = pr.two_point(rho, start)
            slack = pr.grid_check(rho, a, val, N=40)
            q = (val - Fs) / eps ** 2
            data.append((eps, q))
            say(e, mp.nstr(p, 10), mp.nstr(res, 3), mp.nstr(slack, 5), mp.nstr(q, 15))
        # fit q(eps) = B2 + B3 eps + B4 eps^2 + ... by exact interpolation through the five points
        xs = [x for x, _ in data]
        ys = [y for _, y in data]
        A = mp.matrix([[x ** k for k in range(5)] for x in xs])
        coefs = mp.lu_solve(A, mp.matrix(ys))
        say("fit (M-F*) = B2 eps^2 + B3 eps^3 + ...: B2 =", mp.nstr(coefs[0], 12), " B3 =", mp.nstr(coefs[1], 12),
            " B4 =", mp.nstr(coefs[2], 8))
        # same in t = -log(rho)/2: (M-F*)/t^2 should have no t^1 term
        say("elapsed", round(time.time() - t0, 1), "s")

        if b == 1:
            # table and wide-end slope
            a1 = a_star[0]
            fz = F0

            def bisect(fun, lo, hi, n=200):
                flo = fun(lo)
                for _ in range(n):
                    mid = (lo + hi) / 2
                    if (fun(mid) < 0) == (flo < 0):
                        lo, flo = mid, fun(mid)
                    else:
                        hi = mid
                return (lo + hi) / 2

            a_end = bisect(lambda x: pr.F([x]) - fz, a1, mp.mpf(10), 140)
            say("b=1: a_* =", mp.nstr(a1, 12), " endpoint of K (F(a)=F(0), a>a_*) =", mp.nstr(a_end, 12))
            Aslope = -g0[0] * a_end
            say("b=1: wide-end slope A = -g_1 * endpoint =", mp.nstr(Aslope, 12))
            say("rho, a, rho*a, M(rho)")
            for rho in ["0.1", "0.25", "0.5", "0.75", "0.9"]:
                r_ = mp.mpf(rho)
                a = bisect(lambda x: pr.F([x]) - pr.F([r_ * x]), a1, a1 / r_, 140)
                say(rho, mp.nstr(a, 10), mp.nstr(r_ * a, 10), mp.nstr(pr.F([a]), 10))
            say("rho, (F(0)-M(rho))/rho")
            for rho in ["1e-2", "1e-3", "1e-4", "1e-5"]:
                r_ = mp.mpf(rho)
                a = bisect(lambda x: pr.F([x]) - pr.F([r_ * x]), a1, a_end, 140)
                say(rho, mp.nstr((F0 - pr.F([a])) / r_, 12))
            say("elapsed", round(time.time() - t0, 1), "s")

    with open("wcheck.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
