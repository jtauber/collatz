"""High-precision checks of the constants and elementary identities in
SplitRecovery.md (Claude, review). Shares no code with split_recovery.py.

Run: uv run --offline --with mpmath python -B constants_check.py
"""
import os
import sys
from fractions import Fraction as Fr

import mpmath as mp

mp.mp.dps = 50
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
import orbit_transfer as ot

ok = []


def check(label, cond, detail=""):
    ok.append(bool(cond))
    print(f"[{'ok' if cond else 'FAIL'}] {label}" + (f": {detail}" if detail else ""))


# 1. lambda_q = 3^(q-1)/(2^q-1); lambda_2 = 1; d/dq log lambda_q at 2 = mu
lam = lambda q: mp.power(3, q - 1) / (mp.power(2, q) - 1)
mu = mp.log(3) - mp.mpf(4) / 3 * mp.log(2)
chi480 = mp.log(3) - mp.log(2) / (1 - mp.power(2, -2))   # 480 (24) at d=2,m=3,R=2
dlog = mp.diff(lambda q: mp.log(lam(q)), 2)
check("lambda_2 = 1", lam(2) == 1)
check("(log lambda)'(2) = mu = log3 - (4/3)log2 = 480 chi", abs(dlog - mu) < mp.mpf(10) ** -40
      and abs(chi480 - mu) < mp.mpf(10) ** -45, mp.nstr(mu, 20))
check("mu > 0 (27 > 16)", mu > 0)

# 2. P_q is a probability law; T preserves integrals (sum_e A_e^2 / 3 = 1)
for q in (mp.mpf("1.5"), mp.mpf(2), mp.mpf("2.5")):
    s = mp.nsum(lambda e: (mp.power(2, q) - 1) * mp.power(2, -q * e), [1, mp.inf])
    check(f"sum_e P_q(e) = 1 at q={q}", abs(s - 1) < mp.mpf(10) ** -40)
s = mp.nsum(lambda e: (3 * mp.power(2, -e)) ** 2 / 3, [1, mp.inf])
check("sum_e A_e^2/3 = 1 (T preserves Haar integrals)", abs(s - 1) < mp.mpf(10) ** -40)
# K(u) of 480 equals lambda_u, and A_w^q 3^-k = lambda_q^k P_q(w) for one letter
for q in (mp.mpf("1.7"), mp.mpf("2.3")):
    for e in (1, 2, 5):
        lhs = (3 * mp.power(2, -e)) ** q / 3
        rhs = lam(q) * (mp.power(2, q) - 1) * mp.power(2, -q * e)
        check(f"A_e^q/3 = lambda_q P_q(e), q={q}, e={e}", abs(lhs - rhs) < mp.mpf(10) ** -45)

# 3. TV(Exp(1), Exp(beta)) = O(|beta-1|): exact value and ratio
def tv_exp(beta):
    x = mp.log(beta) / (beta - 1)        # densities cross here
    return abs(mp.exp(-x) - mp.exp(-beta * x))
for beta in (mp.mpf("0.9"), mp.mpf("0.99"), mp.mpf("1.01"), mp.mpf("1.1")):
    r = tv_exp(beta) / abs(beta - 1)
    check(f"TV(Exp(1),Exp({beta}))/|beta-1| near 1/e", abs(r - 1 / mp.e) < 0.05, mp.nstr(r, 10))

# 4. likelihood ratio e^{(q-2)V}/(q-1) under Exp(q-1): mean 1, second moment 1/((q-1)(3-q))
for q in (mp.mpf("1.8"), mp.mpf("2.2")):
    dens = lambda v: (q - 1) * mp.exp(-(q - 1) * v)
    lr = lambda v: mp.exp((q - 2) * v) / (q - 1)
    m1 = mp.quad(lambda v: lr(v) * dens(v), [0, mp.inf])
    m2 = mp.quad(lambda v: lr(v) ** 2 * dens(v), [0, mp.inf])
    check(f"LR mean 1 and second moment 1/((q-1)(3-q)) at q={q}",
          abs(m1 - 1) < mp.mpf(10) ** -30 and abs(m2 - 1 / ((q - 1) * (3 - q))) < mp.mpf(10) ** -30,
          mp.nstr(m2, 15))
# survival under rate q-1: Pr(V >= -log b) = b^(q-1)
b, q = mp.mpf("0.3"), mp.mpf("2.2")
check("Pr(Exp(q-1) >= -log b) = b^(q-1)",
      abs(mp.exp(-(q - 1) * (-mp.log(b))) - b ** (q - 1)) < mp.mpf(10) ** -45)

# 5. window fraction Z_h(q)/Z_n(q) at q = 2 + tau/n
def Z(j, q):
    l = lam(q)
    return mp.mpf(j) if l == 1 else (l ** j - 1) / (l - 1)
for tau in (mp.mpf(-3), mp.mpf(2)):
    for x in (mp.mpf("0.3"), mp.mpf("0.7")):
        n = 10 ** 6
        h = int(x * n)
        frac = Z(h, 2 + tau / n) / Z(n, 2 + tau / n)
        lim = mp.quad(lambda u: mp.exp(mu * tau * u), [0, x]) / mp.quad(lambda u: mp.exp(mu * tau * u), [0, 1])
        check(f"Z_h/Z_n -> window ratio, tau={tau}, x={x}", abs(frac - lim) < 1e-5,
              f"{mp.nstr(frac, 10)} vs {mp.nstr(lim, 10)}")

# 6. M_{2+delta}(n) ~ D lambda^n/(lambda-1) ~ (2 kappa/delta) lambda^n with D = 2 mu kappa:
#    delta/(lambda_{2+delta}-1) -> 1/mu
for d in (mp.mpf("1e-3"), mp.mpf("1e-6")):
    r = d / (lam(2 + d) - 1)
    check(f"delta/(lambda-1) -> 1/mu, delta={d}", abs(r * mu - 1) < 10 * d, mp.nstr(r * mu, 12))

# 7. Branch structure on units (section 5)
def v3(i):
    c = 0
    while i % 3 == 0:
        i //= 3
        c += 1
    return c
check("v3(4^i - 1) = 1 + v3(i), 1 <= i <= 3000",
      all(v3(4 ** i - 1) == 1 + v3(i) for i in range(1, 3001)))
for u in range(1, 9):
    M = 3 ** u
    z, seen = 0, set()
    for _ in range(M):
        seen.add(z)
        z = (4 * z + 1) % M
    check(f"z -> 4z+1 is a single cycle mod 3^{u}", len(seen) == M and z == 0)
for u in range(1, 7):
    M = 3 ** u
    ok1 = sorted(((4 * y - 1) // 3) % (M // 1) for y in range(1, 3 * M, 3)) == list(range(M))
    ok2 = sorted(((2 * y - 1) // 3) % M for y in range(2, 3 * M, 3)) == list(range(M))
    check(f"first preimage of a uniform unit-coset point is uniform mod 3^{u}", ok1 and ok2)

# 8. finite-depth facts from the exact transfer (Fractions, depths 1..6)
res = ot.run(6, "exact")
E = [Fr(1)] + [r["E"] for r in res]
check("E_1 = 5/3, b_1 = E_1 - E_0 = 2/3 (note, related calculation)", E[1] == Fr(5, 3) and E[1] - E[0] == Fr(2, 3))
# split law in reverse order: P(K = n - j) = b_j / M_2(n), b_0 = 1, b_j = E_j - E_{j-1}
for r in res:
    n = r["n"]
    bj = [Fr(1)] + [E[j] - E[j - 1] for j in range(1, n + 1)]
    assert all(r["marg"][n - j] == bj[j] / E[n] for j in range(n + 1))
check("P(K = n-j) = b_j/M_2(n) with b_j = int G_j(2) (434 (13)), n <= 6", True)
# identity behind the TV limit: TV(L(K), Unif) = (1/(2M)) sum_j |d_j - mean d| for ANY D
for r in res:
    n = r["n"]
    bj = [Fr(1)] + [E[j] - E[j - 1] for j in range(1, n + 1)]
    M = E[n]
    tv = sum(abs(bj[j] / M - Fr(1, n + 1)) for j in range(n + 1)) / 2
    for D in (Fr(0), Fr(466, 1000), Fr(7, 3)):
        d = [x - D for x in bj]
        dbar = sum(d) / (n + 1)
        assert tv == sum(abs(x - dbar) for x in d) / (2 * M)
check("TV(L(K),Unif) = sum|d_j - dbar|/(2 M_2(n)) exactly, n <= 6, three values of D", True)

# 9. interaction positive on every unit cell at finite depth (finite analogue of G > 0)
for r_n in range(1, 7):
    mus = [[Fr(1)]]
    for d_ in range(1, r_n + 1):
        mus.append(ot.transfer(mus[-1], 1, Fr(1)))
    f = mus[r_n]                 # masses at depth r_n
    sq_of_sum = [v * v for v in f]
    sum_of_sq = ot.transfer([v * v for v in mus[r_n - 1]], 2, Fr(1))
    G = [a - b for a, b in zip(sq_of_sum, sum_of_sq)]
    units = [x for x in range(3 ** r_n) if x % 3]
    assert all(G[x] > 0 for x in units) and all(G[x] == 0 for x in range(0, 3 ** r_n, 3))
check("G_r(2) > 0 on every unit cell and = 0 on 3Z_3, depths 1..6", True)

print("all checks passed" if all(ok) else "SOME CHECKS FAILED")
