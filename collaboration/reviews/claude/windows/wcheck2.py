"""Supplementary checks for astra-31/windows.md (run after wcheck.py).

(a) b=2,3: follow the two-endpoint certificate from rho near 1 down to
    small rho, checking p in (0,1) and the interior slack on a grid of u.
    Where it holds, the two endpoints are the only active ratios and M(rho)
    is certified (up to floating point) by the tangent inequalities.
(b) P_30: search further primes for irreducibility mod p.

Run: uv run --offline --with mpmath python -B wcheck2.py
"""
import time

import mpmath as mp

import wcheck as W

# precision: inherits mp.mp.dps = 40 from wcheck


def damped(pr, rho, a0, p0):
    """Two-point system as in wcheck.Problem.two_point, with backtracking on the residual."""
    rho = mp.mpf(rho)
    n = pr.d - 1
    Srho = [rho ** (pr.d - i) for i in range(1, pr.d)]

    def G(z):
        a, p = z[:n], z[n]
        g1 = pr.grad(pr.S(rho, a))
        g0 = pr.grad(a)
        eq = [p * Srho[i] * g1[i] + (1 - p) * g0[i] for i in range(n)]
        eq.append((pr.F(pr.S(rho, a)) - pr.F(a)) / pr.c)
        return eq

    def norm(v):
        return max(abs(x) for x in v)

    z = list(a0) + [p0]
    r = G(z)
    for it in range(80):
        if norm(r) < mp.mpf(10) ** -34:
            break
        h = mp.mpf(10) ** -16 * max(1, norm(z))
        J = mp.matrix(n + 1, n + 1)
        for k in range(n + 1):
            zp = list(z); zm = list(z)
            zp[k] += h; zm[k] -= h
            rp, rm = G(zp), G(zm)
            for i in range(n + 1):
                J[i, k] = (rp[i] - rm[i]) / (2 * h)
        dz = mp.lu_solve(J, mp.matrix(r))
        lam = mp.mpf(1)
        while lam > mp.mpf(10) ** -6:
            zt = [z[k] - lam * dz[k] for k in range(n + 1)]
            try:
                rt = G(zt)
            except Exception:
                lam /= 2
                continue
            if norm(rt) < norm(r):
                break
            lam /= 2
        z, r = zt, rt
    a, p = z[:n], z[n]
    return a, p, pr.F(a), norm(r)


def main():
    t0 = time.time()
    out = []

    def say(*s):
        line = " ".join(str(x) for x in s)
        print(line, flush=True)
        out.append(line)

    for b in (2, 3):
        pr = W.Problem(b)
        a_star, Fs = pr.minimise()
        F0 = pr.F([mp.mpf(0)] * (pr.d - 1))
        say(f"=== b={b}: F(0)={mp.nstr(F0, 12)} F(a_*)={mp.nstr(Fs, 12)}")
        say("rho, p (weight at u=rho), residual, max interior slack on 200-point grid, M(rho), (F(0)-M)/rho")
        rho_prev = mp.mpf(1)
        a_prev = a_star
        p_prev = mp.mpf(1) / 2
        vals = []
        report = {"0.9", "0.7", "0.5", "0.3", "0.2", "0.1", "0.05", "0.02", "0.01", "0.005", "0.002", "0.001"}
        grid = []
        r = mp.mpf("0.99")
        while r > mp.mpf("0.0009"):
            grid.append(r)
            nxt = r * mp.mpf("0.95")
            for t in sorted(report, key=float, reverse=True):
                if nxt < mp.mpf(t) < r:
                    nxt = mp.mpf(t)
                    break
            r = nxt
        for rho in grid:
            start = pr.S(mp.sqrt(rho_prev / rho), a_prev)
            a, p, val, res = damped(pr, rho, start, p_prev)
            if res > mp.mpf(10) ** -30 or not (0 < p < 1):
                say("two-point certificate lost at rho =", mp.nstr(rho, 6), "p =", mp.nstr(p, 6),
                    "residual", mp.nstr(res, 3))
                break
            key = mp.nstr(rho, 6)
            if key in report or rho == grid[0]:
                slack = pr.grid_check(rho, a, val, N=200)
                say(key, mp.nstr(p, 8), mp.nstr(res, 3), mp.nstr(slack, 4), mp.nstr(val, 12),
                    mp.nstr((F0 - val) / rho, 10))
            else:
                slack = pr.grid_check(rho, a, val, N=25)
            if slack >= 0:
                say("interior ratio active or grid tie at rho =", mp.nstr(rho, 6), "slack", mp.nstr(slack, 4))
            vals.append((rho, val))
            rho_prev, a_prev, p_prev = rho, a, p
        dec = all(v1 < v2 for (_, v1), (_, v2) in zip(vals, vals[1:]))
        say("M strictly increasing as rho decreases along the list:", dec)
        say("elapsed", round(time.time() - t0, 1), "s")

    f = [int(x) for x in W.monic_orthogonal(30)[30]]
    hit = next((p for p in W.primes(4000) if W.irreducible_mod(f, p)), None)
    say("P_30: first prime p < 4000 with P_30 irreducible mod p:", hit)
    say("elapsed", round(time.time() - t0, 1), "s")
    with open("wcheck2.txt", "w") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
