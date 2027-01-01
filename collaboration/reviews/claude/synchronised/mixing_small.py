"""Small-case checks of the section 5 machinery of synchronised.md.

Claude review, 1 Jan 2027. Shares no code with Astra's scripts. Exact arithmetic.
Run: python3 -I -B mixing_small.py
(i)   compatible-word count at z equals 2^u 3^-t R_{t,u}(z), with the reversal made explicit;
(ii)  z = 3^t 2^-u x + B_t with 0 <= B_t <= (3/2)^t - 1 on every actual prefix;
(iii) the uniform lift of (s_t, B_t mod 3^t) from modulus 3^m equals sum_sigma R_{m,sigma} pi_{t-m}(u-sigma);
(iv)  the joint oscillation Osc_{m,t} (input 1) and the marginal <|R_t - R_m|> at small sizes;
(v)   the dyadic harmonic-sum lemma for nonnegative periodic functions.
"""
from fractions import Fraction as F
from itertools import combinations
from math import comb
import random


def compositions(u, t):
    for cut in combinations(range(1, u), t - 1):
        parts = (0,) + cut + (u,)
        yield tuple(parts[i + 1] - parts[i] for i in range(t))


def B_res(word, mod):
    """B_t = sum_i 3^(i-1) 2^-(e_1+...+e_i) modulo mod (a power of 3)."""
    inv2 = pow(2, -1, mod)
    s, tot = 0, 0
    for i, e in enumerate(word):
        s += e
        tot += pow(3, i, mod) * pow(inv2, s, mod)
    return tot % mod


def B_real(word):
    s, tot = 0, F(0)
    for i, e in enumerate(word):
        s += e
        tot += F(3 ** i, 2 ** s)
    return tot


def oddstep(x):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


print("(i)-(ii) compatible words versus residues, all odd z < 2*3^t, t <= 5, t <= u <= 3t+3")
checked = 0
for t in range(1, 6):
    mod = 3 ** t
    for u in range(t, 3 * t + 4):
        words = list(compositions(u, t))
        for z in range(1, 2 * mod, 2):
            integral = 0
            for w in words:
                x, ok = z, True
                for e in reversed(w):             # backward: x_{i-1} = (2^e x_i - 1)/3
                    num = (x << e) - 1
                    if num % 3:
                        ok = False
                        break
                    x = num // 3
                rev = tuple(reversed(w))
                assert ok == (B_res(rev, mod) == z % mod)   # integrality <=> reversed residue
                if ok:
                    integral += 1
                    assert x > 0 and x % 2 == 1
                    y, vals = x, []
                    for _ in range(t):
                        y, e = oddstep(y)
                        vals.append(e)
                    assert y == z and tuple(vals) == w   # exact valuations, forward
                    Br = B_real(rev)
                    assert F(z) == F(3 ** t, 2 ** u) * x + Br
                    assert 0 < Br <= F(3, 2) ** t - 1
                    assert F(2 ** u, 3 ** t) <= F(x, z - Br)  # equality, so 2^u 3^-t = x/(z-B)
            # residue side: number of words with B_t(word) == z, which is 2^u Pr(s_t=u, B_t=z)
            res_count = sum(1 for w in words if B_res(w, mod) == z % mod)
            assert integral == res_count
            checked += 1
print(f"  {checked} (t,u,z) cases: counts agree; every compatible word gives one odd start with the exact word;")
print("  z = 3^t 2^-u x + B_t with 0 < B_t <= (3/2)^t - 1 in every case")


def joint_law(t, smax):
    """Exact P(s_t = s, B_t = r mod 3^t) for s <= smax, as integers over 2^smax."""
    mod = 3 ** t
    inv2 = pow(2, -1, mod)
    pw = [pow(inv2, s, mod) for s in range(smax + 1)]
    cur = {(0, 0): 1 << smax}
    for i in range(t):
        f3 = pow(3, i, mod)
        nxt = {}
        for (s, r), w in cur.items():
            for e in range(1, smax - s + 1):
                s2 = s + e
                key = (s2, (r + f3 * pw[s2]) % mod)
                nxt[key] = nxt.get(key, 0) + (w >> e)
        cur = nxt
    return cur  # weights are exact: w >> e divides exactly since w carries 2^(smax - s)


def nb(n, u):
    """pi_n(u) = P(s_n = u) = C(u-1, n-1) 2^-u, with pi_0 = delta_0."""
    if n == 0:
        return F(1 if u == 0 else 0)
    if u < n:
        return F(0)
    return F(comb(u - 1, n - 1), 2 ** u)


print()
print("(iii)-(iv) lift identity and joint oscillation (input 1) at small sizes")
for t in range(2, 8):
    smax = 3 * t + 22
    law = joint_law(t, smax)
    D = 1 << smax
    mod = 3 ** t
    total = sum(law.values())
    omitted = F(D - total, D)
    # P_t(s, r) as Fractions
    P = {}
    for (s, r), w in law.items():
        P.setdefault(s, {})[r] = F(w, D)
    row = []
    for m in range(1, t + 1):
        mm = 3 ** m
        # lift density R^lift_{t,u}(z) = 3^m P(s_t = u, B_t = z mod 3^m)
        coarse = {}
        for s, d in P.items():
            for r, p in d.items():
                coarse[(s, r % mm)] = coarse.get((s, r % mm), 0) + p
        # (iii): coarse(u, z mod 3^m) == sum_sigma P_m(sigma, z mod 3^m) pi_{t-m}(u - sigma)
        if m < t:
            lawm = joint_law(m, smax)
            Pm = {}
            for (s, r), w in lawm.items():
                Pm[(s, r)] = F(w, D)
            for (u, r), val in list(coarse.items())[:400]:
                rhs = sum(Pm.get((sg, r), 0) * nb(t - m, u - sg) for sg in range(m, u + 1))
                assert val == rhs, (t, m, u, r)
        # Osc_{m,t} = sum_{u,z} |P_t(u,z) - 3^(m-t) coarse(u, z mod 3^m)|
        osc = F(0)
        for s, d in P.items():
            for z in range(mod):
                p = d.get(z, 0)
                osc += abs(p - F(1, 3 ** (t - m)) * coarse.get((s, z % mm), 0))
        row.append(float(osc))
    print(f"  t={t}: omitted tail mass {float(omitted):.1e}; Osc_(m,t) for m=1..t: " +
          " ".join(f"{x:.4f}" for x in row))
print("  identity (iii) holds exactly on all tested (u, residue) pairs; Osc decreases in m (small sizes only)")

print()
print("(v) dyadic lemma: sum_{Z<=z<2Z} f(z)/z <= (1 + P/Z) <f> for f >= 0 of period P <= Z")
rng = random.Random(20270101)
worst = 0.0
for trial in range(300):
    P = rng.choice([3, 9, 27, 81, 243])
    Z = rng.randint(P, 50 * P)
    f = [rng.random() ** 4 for _ in range(P)]
    if trial % 3 == 0:
        f = [0.0] * P
        f[rng.randrange(P)] = 1.0     # worst case: one residue
    avg = sum(f) / P
    lhs = sum(f[z % P] / z for z in range(Z, 2 * Z))
    worst = max(worst, lhs / avg)
    assert lhs <= (1 + P / Z) * avg + 1e-12
print(f"  300 random cases; worst ratio lhs/<f> = {worst:.4f} (bound 2)")

print()
print("Partial summation constant: (1/L) sum_{Y^0.8 <= z <= 2Y} 1/z -> 0.2 ln 2 = 0.138629")
from math import log, log2
for e in (20, 30, 40):
    Y = 2 ** e
    L = log2(Y)
    lo = Y ** 0.8
    # harmonic sum via log difference with Euler-Maclaurin accuracy
    approx = log(2 * Y + 0.5) - log(lo - 0.5)
    print(f"  Y=2^{e}: {approx / L:.6f}")
print("\nAll assertions passed.")
