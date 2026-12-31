"""Exact small-size checks for radius.md (Claude review). Standard library only.

Run from this folder:  python3 -B radius_exact.py

Formulation (independent of leading_check.c, which uses a valuation kernel):
the binary walk of the manuscript, state (t, k) = (bits read, ones read), height
k*kappa - t.  Alive means t == 0 or 3^k > 2^t, an exact integer test.  A word of
length m with exactly r ones is a surviving r-valuation string with K_r = m.  The
event K_j = K is "j ones at time K, then a one".

Part A: for r <= 12, every surviving valuation string is listed and the prefix
laws under arbitrary terminal weights are compared with the recursion, in exact
rational arithmetic with q replaced by two rational values (the identities are
polynomial in q).
Part B: the same recursion in floating point at the true q, for fixed j, under
the terminal laws of radius.md, comparing r and 2r.
"""
from fractions import Fraction
from math import log, sqrt
import random

KAPPA = log(3) / log(2)
BETA = KAPPA - 1
SIGMA2 = KAPPA * BETA
QTRUE = 1 - 1 / KAPPA


def kmin_table(T):
    """kmin[t] = least k with 3^k > 2^t (t >= 1); kmin[0] = 0."""
    out, k = [0], 0
    for t in range(1, T + 1):
        while 3**k <= 2**t:
            k += 1
        out.append(k)
    return out


def tmax(r):
    """Largest binary length m with 3^r > 2^m."""
    m = 0
    while 3**r > 2 ** (m + 1):
        m += 1
    return m


def prefix_laws(r, js, weight, q, one=1.0):
    """Laws of K_j (j in js, j < r) under the r-valuation survivor law with terminal weight w(m)."""
    p = one - q
    T = tmax(r)
    km = kmin_table(T + 1)
    zero = one - one
    lo_keep, hi_keep = min(js) + 1, tmax(max(js)) + 1
    G = [zero] * (r + 2)
    keep = {}
    for t in range(T, -1, -1):
        new = [zero] * (r + 2)
        lo = km[t] if t > 0 else 0
        nxt = km[t + 1]
        for k in range(lo, min(r, t) + 1):
            v = weight(t) if k == r else zero
            if t < T:
                if k < r and k + 1 >= nxt:
                    v += p * G[k + 1]
                if k >= nxt:
                    v += q * G[k]
            new[k] = v
        G = new
        if lo_keep <= t <= hi_keep:
            keep[t] = G
    total = G[0]
    out = {}
    for j in js:
        F = [one] + [zero] * (j + 1)
        law = {}
        for t in range(0, tmax(j) + 1):
            if t > 0:
                nf = [zero] * (j + 2)
                for k in range(km[t], min(j, t) + 1):
                    nf[k] = q * F[k] + (p * F[k - 1] if k >= 1 else zero)
                F = nf
            if t >= j and F[j] != zero:
                law[t] = F[j] * p * keep[t + 1][j + 1] / total
        out[j] = law
    return out


def brute_prefix_laws(r, weight, q):
    """List every surviving valuation string of length r directly; laws of K_j for all j < r."""
    p = 1 - q
    laws = [dict() for _ in range(r)]
    total = 0

    def rec(i, K, path, mass):
        nonlocal total
        if i == r:
            w = mass * weight(K)
            total += w
            for jj in range(1, r):
                laws[jj][path[jj]] = laws[jj].get(path[jj], 0) + w
            return
        l = 1
        while 3 ** (i + 1) > 2 ** (K + l):  # survival after valuation i+1
            rec(i + 1, K + l, path + [K + l], mass * p * q ** (l - 1))
            l += 1

    rec(0, 0, [0], Fraction(1))
    return {jj: {K: v / total for K, v in laws[jj].items()} for jj in range(1, r)}


def part_a():
    print("Part A: brute-force enumeration against the binary recursion (exact rationals)")
    random.seed(7)
    cases = 0
    for q in (Fraction(3, 8), Fraction(5, 13)):
        for r in range(2, 13):
            wts = {m: Fraction(random.randint(0, 9), random.randint(1, 5)) for m in range(r, 2 * r + 1)}
            wts[tmax(r)] += 1
            weight = lambda m: wts[m]
            A = brute_prefix_laws(r, weight, q)
            Bl = prefix_laws(r, list(range(1, r)), weight, q, one=Fraction(1))
            for j in range(1, r):
                a = {K: v for K, v in A[j].items() if v != 0}
                b = {K: v for K, v in Bl[j].items() if v != 0}
                assert a == b, (q, r, j)
                cases += 1
    print(f"   {cases} (q, r, j) cases with random terminal weights: exact agreement")


def terminal_laws(r):
    T = tmax(r)
    zs = {m: r * KAPPA - m for m in range(r, T + 1)}
    crit = min(zs, key=lambda m: abs(zs[m] - sqrt(3 * SIGMA2 * r)))
    high = min(zs, key=lambda m: abs(zs[m] - sqrt(6 * SIGMA2 * r)))
    lam = -log(2 * QTRUE)
    Z = lambda m: zs[m] / sqrt(SIGMA2 * r)
    return {
        "exp": lambda m: __import__("math").exp(-lam * zs[m]),
        "lowest": lambda m: 1.0 if m == T else 0.0,
        "free": lambda m: 1.0,
        "sqrt3": lambda m: 1.0 if m == crit else 0.0,
        "sqrt6": lambda m: 1.0 if m == high else 0.0,
        "Z>=1": lambda m: 1.0 if Z(m) >= 1 else 0.0,
    }


D_PRED = {"exp": 1, "lowest": 1, "free": 1 / 3, "sqrt3": 0, "sqrt6": -1, "mix": 0, "Z>=1": 0}


def laws_at(r, js):
    res = {name: prefix_laws(r, js, w, QTRUE) for name, w in terminal_laws(r).items()}
    out = {}
    for j in js:
        o = {name: res[name][j] for name in res}
        o["mix"] = {K: (o["lowest"][K] + o["sqrt6"][K]) / 2 for K in o["lowest"]}
        out[j] = o
    return out


def part_b():
    print("Part B: fixed j, coefficient c_T(K) = 2r(pi_r(K)/pi_2r(K) - 1); ratio c_T/c_lowest should tend to d")
    names = ["exp", "lowest", "free", "sqrt3", "sqrt6", "mix", "Z>=1"]
    print("   predicted d:", "  ".join(f"{n}={D_PRED[n]:+.3f}" for n in names))
    js = (2, 3, 4)
    cache = {r: laws_at(r, js) for r in (64, 128, 256, 512, 1024)}
    for j in js:
        for r in (64, 128, 256, 512):
            A, B = cache[r][j], cache[2 * r][j]
            Ks = sorted(A["lowest"])
            for K in Ks:
                c = {n: 2 * r * (A[n][K] / B[n][K] - 1) for n in names}
                a = j * KAPPA - K
                print(f"   j={j} r={r:4d} K_j={K} a={a:.3f} c_lowest={c['lowest']:+.4f}  ratios: "
                      + " ".join(f"{n}={c[n] / c['lowest']:+.3f}" for n in names if n != "lowest"))


if __name__ == "__main__":
    part_a()
    part_b()
    print("PASS")
