"""Floating-point diagnostics for SplitExponent.md (numpy, binary64).
Shares nothing with split_exponent.py or split_recovery.py.

Transfer: for g on Z/3^(j-1) and a unit x mod 3^j, the exponents with
F_e^-1 x in Z_3 are e0 + 2t (e0 = 1 if x = 2 mod 3, else 2), the preimages are
the orbit z_(t+1) = 4 z_t + 1 of z_0 = (2^e0 x - 1)/3, and
    sum_e A_e^q 1_{I_e}(x) g(F_e^-1 x) = (3/2^e0)^q sum_t 4^(-q t) g(z_t).
The orbit is one cycle of Z/3^(j-1); the series is summed along the cycle
(truncated at 4^(-30 q)). q = 1 gives L, q = 2 gives T.

Sections:
 1. collision rows p_i = T^i G_(n-i) and noise rows t_i, n <= 13:
    optimal list miss E_(n,d), E^0_(n,d), best interval, integral of min t_i.
 2. (12): E_*(t_i/A_i^2)^s for i <= 13.
 3. (13) at u = 0: the two pairwise errors against l^(-1/2) R^l.
 4. per-date miss of the elimination rule of §6 (noise; collision with the q0 rule).
 5. min over units of L^l 1_units, the quantity in (7), and the best constant c_k
    in (6) at depth k (power iteration of h -> min over lifts of L h).
 6. an independent integer witness h at depth 14 (written for check_certificate.py).
"""
import sys
import time
import numpy as np

T0 = time.time()
R = 0.9465045768325842
B = 0.9050896504298102
b = 0.9319957857748076
NMAX = 13
_cyc = {}


def cycle(k):
    if k not in _cyc:
        m = 3 ** k
        # z_t = (4^t - 1)/3 mod m, from p_t = 4^t mod 3m built by doubling
        p = np.empty(m, dtype=np.int64)
        M3 = 3 * m
        p[0] = 1
        filled = 1
        while filled < m:
            step = pow(4, filled, M3)
            n = min(filled, m - filled)
            p[filled:filled + n] = (p[:n] * step) % M3
            filled += n
        cyc = (p - 1) // 3 % m
        assert len(np.unique(cyc)) == m
        _cyc[k] = cyc
    return _cyc[k]


_pre = {}


def pre(j):
    if j not in _pre:
        m = 3 ** j
        x = np.arange(m, dtype=np.int64)
        unit = (x % 3) != 0
        e0 = np.where(x % 3 == 2, 1, 2)
        mlow = 3 ** (j - 1)
        z0 = (((x << e0) - 1) // 3) % mlow
        _pre[j] = (unit, e0, z0)
    return _pre[j]


def transfer(g, j, q):
    """g on Z/3^(j-1) -> function on Z/3^j."""
    mlow = 3 ** (j - 1)
    assert len(g) == mlow
    cyc = cycle(j - 1)
    gc = g[cyc]
    acc = gc.copy()
    r = 4.0 ** (-q)
    w = 1.0
    for t in range(1, 31):
        w *= r
        if w < 1e-22:
            break
        acc += w * np.roll(gc, -t)
    phi = np.empty(mlow)
    phi[cyc] = acc
    unit, e0, z0 = pre(j)
    out = (3.0 / 2.0 ** e0) ** q * phi[z0]
    out[~unit] = 0.0
    return out


def lift(g, n):
    return np.tile(g, 3 ** n // len(g))


def list_misses(rows):
    """rows: array (k, cells). For d = 1..k-1: sum over cells of the total
    minus the d largest entries (sort once)."""
    s = np.sort(rows, axis=0)
    k = rows.shape[0]
    part = np.cumsum(s.sum(axis=1))          # part[j] = sum of the j+1 smallest rows
    del s
    return {d: part[k - d - 1] for d in range(1, k)}


def best_interval_miss(rows, d):
    k = rows.shape[0]
    tot = rows.sum(axis=0)
    win = rows[:d].sum(axis=0)
    best = win.copy()
    for a in range(1, k - d + 1):
        win += rows[a + d - 1] - rows[a - 1]
        np.maximum(best, win, out=best)
    return (tot - best).sum()


print("1. miss probabilities (binary64)")
f = [np.ones(1)]
G = [np.ones(1)]
crow = [np.ones(1)]           # collision rows at depth 0
t = [np.ones(1)]
table = {}
for n in range(1, NMAX + 1):
    f.append(transfer(f[n - 1], n, 1))
    Tf2 = transfer(f[n - 1] ** 2, n, 2)
    G.append(f[n] ** 2 - Tf2)
    crow = [G[n]] + [transfer(r, n, 2) for r in crow]
    t.append(transfer(t[n - 1], n, 2))
    P = np.vstack(crow)
    Mn = (f[n] ** 2).mean()
    assert abs(P.sum(axis=0) - f[n] ** 2).max() < 1e-9 * (f[n] ** 2).max()
    assert G[n].min() > -1e-12 * G[n].max()
    Z = np.vstack([lift(t[i], n) for i in range(n + 1)])
    LP, LZ = list_misses(P), list_misses(Z)
    for d in range(1, n + 1):
        E = LP[d] / 3 ** n / Mn
        W = best_interval_miss(P, d) / 3 ** n / Mn
        E0 = LZ[d] / 3 ** n / (n + 1)
        W0 = best_interval_miss(Z, d) / 3 ** n / (n + 1)
        table[n, d] = (E, W, E0, W0)
    print("  n=%2d  M_n=%.6f  b'_n=%.6f  (%.0f s)" % (n, Mn, G[n].mean(), time.time() - T0))
    del P, Z

print("\n  n  d   E_(n,d)      W_(n,d)      E0_(n,d)     W0_(n,d)")
for (n, d), (E, W, E0, W0) in sorted(table.items()):
    if n in (5, 9, 13) or d == n:
        print("  %2d %2d  %.10f %.10f %.10f %.10f" % (n, d, E, W, E0, W0))

print("\n  ratios at n = 13: E_(13,d+1)/E_(13,d), E0_(13,d+1)/E0_(13,d)   (B = %.4f, R = %.4f)" % (B, R))
for d in range(1, 13):
    print("   d=%2d  %.4f  %.4f" % (d, table[13, d + 1][0] / table[13, d][0], table[13, d + 1][2] / table[13, d][2]))

print("\n  integral of min_{0<=i<=d} t_i (quantity in (17)), its ratio, and d-th root")
prev = None
for d in range(1, NMAX + 1):
    Z = np.vstack([lift(t[i], d) for i in range(d + 1)])
    v = Z.min(axis=0).mean()
    print("   d=%2d  %.6e  ratio %s  root %.4f" % (d, v, "-" if prev is None else "%.4f" % (v / prev), v ** (1 / d)))
    prev = v
    del Z

print("\n2. (12): E_*(t_i/A_i^2)^s")
for s in (0.1, 0.25, 0.4, 0.49):
    q = 2 - 2 * s
    u = [np.ones(1)]
    vals = []
    for i in range(1, NMAX + 1):
        u.append(transfer(u[i - 1], i, q))
        vals.append((t[i] ** s * u[i]).mean())
    print("   s=%.2f: %s" % (s, " ".join("%.4f" % x for x in vals)))

print("\n3. (13) at u = 0, worst over i, times l^(1/2) R^(-l)")
print("   l   max_i P_j(choose i)*sqrt(l)/R^l   max_i P_i(choose j)*sqrt(l)/R^l")
for l in range(1, NMAX + 1):
    w1 = w2 = 0.0
    for i in range(0, NMAX - l + 1):
        j = i + l
        tj = t[j]
        ti = lift(t[i], j)
        a1 = (tj * (tj <= ti)).mean()
        a2 = (ti * (tj > ti)).mean()
        w1, w2 = max(w1, a1), max(w2, a2)
    print("   %2d  %.4f  %.4f" % (l, w1 * l ** 0.5 / R ** l, w2 * l ** 0.5 / R ** l))

print("\n4. elimination rule (§6): worst and best per-date conditional miss, times sqrt(d) R^-d")
n = NMAX
Z = np.vstack([lift(t[i], n) for i in range(n + 1)])
P = np.vstack(crow)
cells = Z.shape[1]
for d in range(1, n + 1):
    lo = np.zeros(cells, dtype=np.int64)
    hi = np.full(cells, n, dtype=np.int64)
    ar = np.arange(cells)
    for _ in range(n + 1 - d):
        keep_hi = Z[hi, ar] > Z[lo, ar]
        lo = np.where(keep_hi, lo + 1, lo)
        hi = np.where(keep_hi, hi, hi - 1)
    noise_miss, coll_miss = [], []
    for i in range(n + 1):
        out = (i < lo) | (i > hi)
        noise_miss.append((Z[i] * out).mean())
        coll_miss.append((P[i] * out).sum() / P[i].sum())
    sc = d ** 0.5 / R ** d
    print("   d=%2d  noise max %.4f min %.4f | collision (rule from t_k) max %.4f min %.4f  [raw max %.2e, %.2e]"
          % (d, max(noise_miss) * sc, min(noise_miss) * sc, max(coll_miss) * sc, min(coll_miss) * sc,
             max(noise_miss), max(coll_miss)))
del Z, P, crow

print("\n5a. min over units of L^l 1_units, and min over units y and forbidden e of the sum in (7)")
g = np.array([0.0, 1.0, 1.0])       # 1_units on Z/3
gs = [g]
for l in range(1, 14):
    gs.append(transfer(gs[-1], l + 1, 1))
prevmin = None
for l in range(1, 14):
    F = gs[l]
    mn = F[F > 0].min()
    # (7): sum over v of length l avoiding first letter e = L^l 1_U(y) - A_e (L^(l-1) 1_U)(F_e^-1 y), worst e
    m = 3 ** (l + 1)
    x = np.arange(m, dtype=np.int64)
    unit = x % 3 != 0
    e0 = np.where(x % 3 == 2, 1, 2)
    Fprev = gs[l - 1]
    mlow = 3 ** l
    worst = np.zeros(m)
    for k in range(0, 40):
        e = e0 + 2 * k
        z = ((x * (2 ** e0) * pow(4, k, 3 * m)) - 1) // 3 % mlow
        worst = np.maximum(worst, 3.0 / 2.0 ** e * Fprev[z])
    s7 = (F - worst)[unit]
    del x, unit, e0, worst, z
    print("   l=%2d  min L^l 1_U = %.6e  ratio %s   min (7)-sum / b^l = %.4f"
          % (l, mn, "-" if prevmin is None else "%.4f" % (mn / prevmin), s7.min() / b ** l))
    prevmin = mn
del gs, F, Fprev, s7

_pre.clear()
print("\n5b. best constant c_k in (6) at depth k: Collatz-Wielandt bounds after power iteration")
witness = None
for k in range(1, 15):
    m = 3 ** k
    y = np.arange(m, dtype=np.int64)
    unit = y % 3 != 0
    e0 = np.where(y % 3 == 2, 1, 2)
    mlow = m
    cyc = cycle(k)
    # z0 of the three lifts x = y + s 3^k, all mod 3^k
    base = (((y << e0) - 1) // 3) % m
    shift = (2 ** e0 * 3 ** (k - 1)) % m
    Z0 = [base, (base + shift) % m, (base + 2 * shift) % m]
    coef = 3.0 / 2.0 ** e0
    h = unit.astype(float) if k == 1 else np.tile(h, 3) * unit
    lo_b = hi_b = None
    iters = 400 if k < 14 else 300
    for it in range(iters):
        hc = h[cyc]
        acc = hc.copy()
        w = 1.0
        for s_ in range(1, 27):
            w *= 0.25
            acc += w * np.roll(hc, -s_)
        phi = np.empty(m)
        phi[cyc] = acc
        Qh = coef * np.minimum(np.minimum(phi[Z0[0]], phi[Z0[1]]), phi[Z0[2]])
        Qh[~unit] = 0
        ratio = Qh[unit] / h[unit]
        lo_b, hi_b = ratio.min(), ratio.max()
        h = Qh / Qh.max()
        if hi_b - lo_b < 1e-13:
            break
    print("   k=%2d  %.10f <= c_k <= %.10f  (%d iterations; min h/max h = %.3e)"
          % (k, lo_b, hi_b, it + 1, h[unit].min() / h.max()))
    if k == 14:
        witness = h
    del Z0, base

print("\n6. integer witness from this power iteration at depth 14")
hint = np.floor(witness / witness.max() * 2.0 ** 62).astype(np.int64)
hint[np.arange(3 ** 14) % 3 == 0] = 0
assert hint[np.arange(3 ** 14) % 3 != 0].min() > 0
if len(sys.argv) > 1:
    hint.tofile(sys.argv[1])
    print("   written", len(hint), "values to", sys.argv[1].split("/")[-1], "; min", hint[hint > 0].min(), "max", hint.max())
print("\nelapsed %.0f s" % (time.time() - T0))
