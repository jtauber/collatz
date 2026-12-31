"""Exact finite tests for SplitExponent.md, from the definitions.
Shares nothing with split_exponent.py or split_recovery.py.

Part A (collision, brute force). Depth n <= 5. A history is n letters
e >= 1 with P(e) = 2^-e. Its residue mod 3^n is sum_k 3^(k-1) 2^(-s_k), which
depends on letter k only modulo P_k = 2*3^(n-k). Enumerate class words
(letter k a class mod P_k, probability 2^-c/(1-2^-P_k)). Two independent
letters in the same class are equal with probability
rho_k = (2^P_k - 1)/(2^P_k + 1), independently over positions. Hence
    P(K >= i, both residues = x) = prod_{k<=i} rho_k * sum_beta W(beta, x)^2
where beta runs over class prefixes of length i and W(beta, x) is the
probability of the class words extending beta with residue x. Difference in
i to get the joint law of (K, x). No transfer operators are used.

Part B (Haar noise, brute force). t_i(x) = 3^i P_*(the length-i word has
cylinder containing x), with P_*(e) = 3*4^-e, again by class words
(classes mod 2*3^(i-k) at depth i).

Part C. My own exact transfer along the cycle z -> 4z+1 (preimages of a unit
x are z_j = 4^j z_0 + (4^j-1)/3 for exponents e0 + 2j) gives f_j = L^j 1,
t_j = T^j 1, G_j = f_j^2 - T(f_(j-1)^2) and p_i = T^i G_(n-i). Check (3):
P(K=i, x) = 3^(-2n) p_i(x), and the noise rows equal t_i.

Part D. Optimal list miss, best single interval and the sum of pairwise
minima at separation >= d, for both experiments; per-date (conditional)
miss of the endpoint-elimination rule of §6 with u = 0.
"""
from fractions import Fraction as Fr
from itertools import product
import time

T0 = time.time()
NMAX = 5


def classes_collision(n):
    """Return dict sq[i][x] (integers) and the scale so that
    P(K >= i, x) = rho_prod[i] * sq[i][x] / Den^2."""
    mod = 3 ** n
    P = [2 * 3 ** (n - k) for k in range(1, n + 1)]
    inv2 = pow(2, -1, mod)
    sq = [dict() for _ in range(n + 1)]

    def dfs(k, s, xpart, wexp):
        # k letters fixed; returns {x: sum of 2^wexp over completions}
        if k == n:
            return {xpart % mod: 1 << wexp}
        out = {}
        Pk = P[k]
        for c in range(1, Pk + 1):
            s2 = s + c
            x2 = xpart + 3 ** k * pow(inv2, s2, mod)
            child = dfs(k + 1, s2, x2, wexp + Pk - c)
            lvl = sq[k + 1]
            for x, w in child.items():
                lvl[x] = lvl.get(x, 0) + w * w
                out[x] = out.get(x, 0) + w
        return out

    root = dfs(0, 0, 0, 0)
    sq[0] = {x: w * w for x, w in root.items()}
    Den = 1
    for Pk in P:
        Den *= (1 << Pk) - 1
    rho = [Fr(1)]
    for Pk in P:
        rho.append(rho[-1] * Fr((1 << Pk) - 1, (1 << Pk) + 1))
    joint = {}
    for x in range(mod):
        tails = [rho[i] * Fr(sq[i].get(x, 0), Den * Den) for i in range(n + 1)]
        joint[x] = [tails[i] - tails[i + 1] for i in range(n)] + [tails[n]]
    single = {x: Fr(w, Den) for x, w in root.items()}
    return joint, single


def noise_rows(n):
    """t_i(x) for x mod 3^n, i = 0..n, by class words at depth i."""
    mod = 3 ** n
    rows = []
    for i in range(n + 1):
        mi = 3 ** i
        P = [2 * 3 ** (i - k) for k in range(1, i + 1)]
        inv2 = pow(2, -1, mi) if i else 0
        prob = {}
        for cl in product(*[range(1, Pk + 1) for Pk in P]):
            s = 0
            x = 0
            pr = Fr(1)
            for k, (c, Pk) in enumerate(zip(cl, P)):
                s += c
                x += 3 ** k * pow(inv2, s, mi)
                pr *= Fr(3, 4 ** c) / (1 - Fr(1, 4 ** Pk))
            key = x % mi if i else 0
            prob[key] = prob.get(key, 0) + pr
        rows.append([mi * prob.get(x % mi, 0) for x in range(mod)])
    return rows


# ---------- Part C: my own exact transfers ----------
def transfer(g, j, power):
    """g on Z/3^(j-1) (list), returns sum_e A_e^power 1_{I_e} g(F_e^-1 x) on Z/3^j."""
    mj, mlow = 3 ** j, 3 ** (j - 1)
    N = mlow
    cyc = []
    z = 0
    for _ in range(N):
        cyc.append(z)
        z = (4 * z + 1) % mlow
    assert z == 0 and len(set(cyc)) == N
    r = Fr(1, 4 ** power)                    # (4^-t)^power along the orbit
    # Phi(z_0) by closed form, then backwards
    tot = Fr(0)
    for t in range(N - 1, -1, -1):
        tot = g[cyc[t]] + r * tot
    phi = {cyc[0]: tot / (1 - r ** N)}
    nxt = phi[cyc[0]]
    for t in range(N - 1, 0, -1):
        cur = g[cyc[t]] + r * nxt
        phi[cyc[t]] = cur
        nxt = cur
    out = [Fr(0)] * mj
    for x in range(mj):
        if x % 3 == 0:
            continue
        e0 = 1 if x % 3 == 2 else 2
        z0 = ((x << e0) - 1) // 3 % mlow
        out[x] = Fr(3 ** power, 2 ** (power * e0)) * phi[z0]
    return out


def lift(g, j_from, j_to):
    m_from, m_to = 3 ** j_from, 3 ** j_to
    return [g[x % m_from] for x in range(m_to)]


def collision_rows_transfer(n):
    f = [[Fr(1)]]
    for j in range(1, n + 1):
        f.append(transfer(f[j - 1], j, 1))
    G = [[Fr(1)]]
    for j in range(1, n + 1):
        Tf = transfer([a * a for a in f[j - 1]], j, 2)
        G.append([a * a - b for a, b in zip(f[j], Tf)])
    rows = []
    for i in range(n + 1):
        g = G[n - i]
        for k in range(1, i + 1):
            g = transfer(g, n - i + k, 2)
        rows.append(g)
    return f, G, rows


def noise_rows_transfer(n):
    t = [[Fr(1)]]
    for j in range(1, n + 1):
        t.append(transfer(t[j - 1], j, 2))
    return [lift(t[i], i, n) for i in range(n + 1)]


def scores(col, d):
    tot = sum(col)
    miss = tot - sum(sorted(col, reverse=True)[:d])
    win = tot - max(sum(col[i:i + d]) for i in range(len(col) - d + 1))
    price = sum(min(col[i], col[j]) for i in range(len(col)) for j in range(i + d, len(col)))
    return miss, win, price


def eliminate(col, d):
    lo, hi = 0, len(col) - 1
    while hi - lo + 1 > d:
        if col[hi] > col[lo]:     # u = 0 test: keep the larger likelihood
            lo += 1
        else:
            hi -= 1
    return lo, hi


print("A/B/C: exact laws and the identity (3)")
results = {}
for n in range(1, NMAX + 1):
    joint, single = classes_collision(n)
    coll = sum(p * p for p in single.values())
    assert sum(single.values()) == 1
    assert sum(sum(v) for v in joint.values()) == coll
    assert all(min(v) >= 0 for v in joint.values())
    f, G, prow = collision_rows_transfer(n)
    Mn = sum(a * a for a in f[n]) / 3 ** n
    assert coll == Mn / 3 ** n, "collision probability = 3^-n M_n"
    for x in range(3 ** n):
        for i in range(n + 1):
            assert joint[x][i] == prow[i][x] / 3 ** (2 * n), (n, x, i)
    nrow = noise_rows(n)
    nrow2 = noise_rows_transfer(n)
    assert nrow == nrow2, "t_i by classes = t_i by transfer"
    assert all(sum(r) == 3 ** n for r in nrow)
    # projection of collision row i through trit i is b'_{n-i} t_i
    for i in range(n + 1):
        bprime = sum(G[n - i]) / 3 ** (n - i)
        mi = 3 ** i
        for y in range(mi):
            proj = sum(prow[i][y::mi]) / 3 ** (n - i)
            assert proj == bprime * nrow[i][y], "projection"
    results[n] = (joint, coll, nrow)
    print("  n=%d: brute-force joint law = 3^(-2n) T^i G_(n-i) on all %d cells; noise rows agree; projections OK;"
          " M_n = %s" % (n, 3 ** n, float(Mn)))

print("\nD: miss probabilities (exact, shown to 10 places)")
print(" n d | collision: optimal list, best interval, pair-min sum | noise: optimal, interval, pair-min sum")
for n in range(1, NMAX + 1):
    joint, coll, nrow = results[n]
    for d in range(1, n + 1):
        c = [Fr(0)] * 3
        z = [Fr(0)] * 3
        for x in range(3 ** n):
            col = joint[x]
            for k, val in enumerate(scores(col, d)):
                c[k] += val
            colz = [nrow[i][x] for i in range(n + 1)]
            for k, val in enumerate(scores(colz, d)):
                z[k] += val
        c = [v / coll for v in c]
        z = [v / (3 ** n * (n + 1)) for v in z]
        assert c[0] <= c[1] <= c[2] and z[0] <= z[1] <= z[2]
        print(" %d %d | %.10f %.10f %.10f | %.10f %.10f %.10f" % (n, d, *c, *z))

print("\nauthor's d=n values: collision 0.4000000000 0.1336589337 0.0594218856 0.0390922485 0.0260305487;"
      " noise 0.2666666667 0.1168091168 0.0624574864 0.0385573721 0.0264282264")

print("\nper-date miss of the elimination rule (u = 0), n = 5")
joint, coll, nrow = results[5]
for d in range(1, 6):
    cm = [Fr(0)] * 6
    cmass = [Fr(0)] * 6
    zm = [Fr(0)] * 6
    for x in range(3 ** 5):
        col = [nrow[i][x] for i in range(6)]
        lo, hi = eliminate(col, d)
        colc = joint[x]
        loc, hic = eliminate(colc, d)   # the collision version uses the posterior itself
        for i in range(6):
            if not lo <= i <= hi:
                zm[i] += col[i] / 3 ** 5
            cmass[i] += colc[i]
        # the §6 rule for collisions uses the noise likelihoods t_k, not the posterior
        for i in range(6):
            if not lo <= i <= hi:
                cm[i] += colc[i]
    print("  d=%d noise, given date i: %s" % (d, " ".join("%.6f" % float(v) for v in zm)))
    print("      collision (rule from t_k), given K=i: %s" % " ".join("%.6f" % float(cm[i] / cmass[i]) for i in range(6)))

print("\nelapsed %.1f s" % (time.time() - T0))
