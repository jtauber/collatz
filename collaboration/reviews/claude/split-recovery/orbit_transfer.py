"""Independent transfer computation of the collision split law (Claude, review).

Shares no code with split_recovery.py. Works with probability masses
mu_N(x) = Pr(Z = x mod 3^N), not densities, and with a different cyclic
recurrence: along the orbit x -> 4x on each unit coset (length 3^(N-1)),
    V(x) = 4^-p V(4x) + 2^(-p e0(x)) g(z0(x)),
where e0(x) in {1,2} is the least admissible exponent at x and
z0(x) = (2^e0 x - 1)/3 mod 3^(N-1). This follows from the admissible
exponents e0 + 2i having preimages z_i(x) = z_0(4^i x).
Here V = U_p g with U_p g(x) = sum_e 2^(-p e) g(F_e^{-1} x).

Joint law at depth n: tail_k = U_2^k(mu_{n-k}^2) is the unnormalised
Pr(K >= k, x); split masses are consecutive differences plus the last tail.
Modes: exact (Fractions, depths 1..6), float (binary64, depths 1..10),
mp (mpmath, 40 digits, depths 1..10).
Run: python3 -B orbit_transfer.py exact|float
     uv run --offline --with mpmath python -B orbit_transfer.py mp
"""
import sys
from fractions import Fraction as Fr
from math import log2


def make_ring(mode):
    if mode == "exact":
        return Fr(1), (lambda a: a), lambda v: float(v)
    if mode == "float":
        return 1.0, float, float
    import mpmath
    mpmath.mp.dps = 40
    return mpmath.mpf(1), mpmath.mpf, float


def transfer(g, p, one):
    """U_p g on residues mod 3^N, from g on residues mod 3^(N-1)."""
    M = 3 * len(g)
    L = M // 3            # order of 4 mod M = 3^(N-1)
    out = [one * 0] * M
    q = one / 4 ** p
    for x0 in (1, 2):     # the two unit cosets mod 3
        e0 = 2 if x0 == 1 else 1
        w0 = one / 2 ** (p * e0)
        orbit = [0] * L
        x = x0
        for j in range(L):
            orbit[j] = x
            x = 4 * x % M
        assert x == x0
        c = [w0 * g[((2 ** e0) * y - 1) // 3 % L] for y in orbit]
        # V(x_j) = c_j + q V(x_{j+1}); solve the cycle
        s, f = one * 0, one
        for j in range(L):
            s += f * c[j]
            f *= q
        V0 = s / (1 - f)
        out[orbit[0]] = V0
        nxt = V0
        for j in range(L - 1, 0, -1):
            nxt = c[j] + q * nxt
            out[orbit[j]] = nxt
        if isinstance(one, Fr):
            assert c[0] + q * nxt == V0    # the cycle closes exactly
    return out


def project(rows, h):
    mod = 3 ** h
    out = []
    for r in rows:
        acc = [r[0] * 0] * mod
        for x, v in enumerate(r):
            acc[x % mod] += v
        out.append(acc)
    return out


def best(rows):
    return sum(max(col) for col in zip(*rows))


def run(maxdepth, mode):
    one, conv, tofloat = make_ring(mode)
    mus = [[one]]                       # mu_0 on Z/1
    tails_prev = [[one]]                # depth 0: tail_0 = mu_0^2
    results = []
    for n in range(1, maxdepth + 1):
        mus.append(transfer(mus[-1], 1, one))
        mu = mus[-1]
        tails = [[v * v for v in mu]] + [transfer(t, 2, one) for t in tails_prev]
        tails_prev = tails
        coll = sum(tails[0])            # sum_x mu_n(x)^2
        rows = [[a - b for a, b in zip(tails[k], tails[k + 1])]
                for k in range(n)] + [tails[n]]
        if mode == "exact":
            assert all(v >= 0 for r in rows for v in r)
        S = []
        for h in range(n + 1):
            S.append(best(project(rows, h)) / coll)
        marg = [sum(r) / coll for r in rows]
        # conditional entropy of K given all n trits, in bits
        H = 0.0
        for col, tot in zip(zip(*rows), tails[0]):
            ft = tofloat(tot)
            for v in col:
                fv = tofloat(v)
                if fv > 0:
                    H -= fv / tofloat(coll) * log2(fv / ft)
        HK = -sum(tofloat(m) * log2(tofloat(m)) for m in marg if tofloat(m) > 0)
        E = coll * 3 ** n               # E_n = M_2(n)
        results.append(dict(n=n, S=S, marg=marg, H=H, HK=HK, E=E))
    return results


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "float"
    depth = {"exact": 6, "float": 10, "mp": 10}[mode]
    res = run(depth, mode)
    print(f"mode={mode}")
    print(" n    E_n=M_2(n)      S(n,n)        S(n,n//2)     H(K|x) bits   H(K) bits  log2(n+1)")
    for r in res:
        n = r["n"]
        print(f"{n:2d}  {float(r['E']):.9f}  {float(r['S'][n]):.10f}  "
              f"{float(r['S'][n // 2]):.10f}  {r['H']:.8f}  {r['HK']:.6f}  {log2(n + 1):.6f}")
    if mode == "mp":
        import mpmath
        r = res[-1]
        print("depth 10, 30 significant digits:")
        print("  S(10,10) =", mpmath.nstr(r["S"][10], 30))
        print("  S(10,5)  =", mpmath.nstr(r["S"][5], 30))
    if mode == "exact":
        for r in res:
            n = r["n"]
            assert all(r["S"][h] <= r["S"][h + 1] for h in range(n))
            assert r["S"][1] == r["S"][0]
            assert r["marg"][n] * r["E"] == 1
        # exact rationals for comparison with the brute force
        for r in res[:3]:
            print(f"  n={r['n']}: S(n,n) = {r['S'][r['n']]}, E_n = {r['E']}")
    # partial observation law at the largest depth
    r = res[-1]
    n = r["n"]
    E = {q["n"]: q["E"] for q in res}
    E[0] = 1
    Shh = {q["n"]: q["S"][q["n"]] for q in res}
    Shh[0] = 1
    print(f"Partial observations at n={n}: h, S(n,h), S(n,h)*n/h, "
          "M2(n)S(n,h) - M2(h)S(h,h)")
    for h in range(n + 1):
        lhs = r["E"] * r["S"][h] - E[h] * Shh[h]
        ratio = float(r["S"][h]) * n / h if h else float("nan")
        print(f"  {h:2d}  {float(r['S'][h]):.10f}  {ratio:.6f}  {float(lhs):+.6f}")
