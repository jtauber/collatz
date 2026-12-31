"""Exact check of the planted-word bound p_i >= sum_{w good} q_(i,w) of
SplitExponent.md (9), including r > 0, and of the ingredients of §4.
Shares nothing with split_exponent.py or split_recovery.py.

For n = l + r <= NMAX, every block length 1 <= l <= n, every date i < l and
every x modulo 3^(n+1) (one more trit than observed, because for r = 0 the
unit restriction depends on z mod 3):
  q_(i,w)(x) = 1_{I_w}(x) A_i A_w f_r(z) * S_i,
  S_i = sum over v of length l-i, y_i in I_v, v_1 != w_(i+1), F_v^-1 y_i a unit,
        of A_v f_r(F_v^-1 y_i)
      = (L^(l-i) g)(y_i) - A_(w_(i+1)) (L^(l-i-1) g)(y_(i+1)),   g = 1_units f_r,
with z = F_w^-1 x and y_i = F_(w_(i+1)..w_l) z. The rows p_i = T^i G_(n-i) and
f_r, L^k g are computed exactly by my own transfer along z -> 4z+1.
Also: the rotation count, the two example words of §4, and (8) at small l.
"""
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
import time

T0 = time.time()
NMAX = 7
U, V = 113, 67          # a = U/V


def transfer(g, j, power):
    """g on Z/3^(j-1) -> sum_e A_e^power 1_{I_e} g(F_e^-1 .) on Z/3^j (exact)."""
    mj, mlow = 3 ** j, 3 ** (j - 1)
    cyc = []
    z = 0
    for _ in range(mlow):
        cyc.append(z)
        z = (4 * z + 1) % mlow
    assert z == 0
    r = Fr(1, 4 ** power)
    tot = Fr(0)
    for t in range(mlow - 1, -1, -1):
        tot = g[cyc[t]] + r * tot
    phi = {cyc[0]: tot / (1 - r ** mlow)}
    nxt = phi[cyc[0]]
    for t in range(mlow - 1, 0, -1):
        nxt = g[cyc[t]] + r * nxt
        phi[cyc[t]] = nxt
    out = [Fr(0)] * mj
    for x in range(mj):
        if x % 3:
            e0 = 1 if x % 3 == 2 else 2
            out[x] = Fr(3 ** power, 2 ** (power * e0)) * phi[((x << e0) - 1) // 3 % mlow]
    return out


def apply_L(g, depth, times):
    for k in range(times):
        g = transfer(g, depth + k + 1, 1)
    return g


def offset(word, mod):
    """F_word(0) mod `mod` = sum_k 3^(k-1) 2^(-s_k)."""
    inv2 = pow(2, -1, mod)
    s, c = 0, 0
    for k, e in enumerate(word):
        s += e
        c += 3 ** k * pow(inv2, s, mod)
    return c % mod


def good_words(l):
    S = (U * l) // V
    out = []
    for cuts in combinations(range(1, S), l - 1):
        ends = (0,) + cuts + (S,)
        if all(V * ends[i] <= U * i for i in range(1, l + 1)):
            out.append(tuple(ends[i + 1] - ends[i] for i in range(l)))
    return out, S


# rotation count and (8) at small l
print("good words: l, total S, count, binom(S-1,l-1)/l, ratio b^l*count*2^-S / (l^-1.5 B^l)")
B = 0.9050896504298102
b = 0.9319957857748076
for l in range(1, 15):
    gw, S = good_words(l)
    lower = Fr(comb(S - 1, l - 1), l)
    assert len(gw) >= lower
    val = b ** l * len(gw) * 2.0 ** (-S) / (l ** -1.5 * B ** l)
    print("  %2d %2d %6d %10.2f  %.4f" % (l, S, len(gw), float(lower), val))

# the two words of §4
for ps in ((1, 2, 3, 4, 5, 9, 11), (1, 2, 3, 4, 7, 10, 11)):
    w = tuple(ps[0:1]) + tuple(ps[k] - ps[k - 1] for k in range(1, 7))
    assert ps[-1] == (U * 7) // V and all(V * ps[k] <= U * (k + 1) for k in range(7))
    print("  example", ps, "letters", w, "residue mod 2187:", offset(w, 3 ** 7))

# exact transfers
f = [[Fr(1)]]
for j in range(1, NMAX + 1):
    f.append(transfer(f[j - 1], j, 1))
G = [[Fr(1)]]
for j in range(1, NMAX + 1):
    Tf = transfer([a * a for a in f[j - 1]], j, 2)
    G.append([a * a - c for a, c in zip(f[j], Tf)])
    assert min(G[j]) >= 0
rows = {0: [[Fr(1)]]}
for n in range(1, NMAX + 1):
    rows[n] = [G[n]] + [transfer(rr, n, 2) for rr in rows[n - 1]]
    assert [sum(c) for c in zip(*rows[n])] == [a * a for a in f[n]]
print("rows built and summed to f_n^2 for n <=", NMAX, "(%.1f s)" % (time.time() - T0))

print("\n n  l  r  i   cells_checked  max sum_q/p_i  mean captured fraction  shared cylinders")
worst_all = Fr(0)
for n in range(1, NMAX + 1):
    for l in range(1, n + 1):
        r = n - l
        D = max(r, 1)
        gfun = [Fr(0), Fr(1), Fr(1)] if r == 0 else f[r]
        Lg = [gfun]
        for k in range(1, l + 1):
            Lg.append(transfer(Lg[-1], D + k, 1))
        gw, S = good_words(l)
        M = 3 ** (n + 1)
        cyl = {}
        for w in gw:
            cyl.setdefault(offset(w, 3 ** l), []).append(w)
        shared = sum(1 for v in cyl.values() if len(v) > 1)
        for i in range(l):
            tot_q = {}
            for w in gw:
                cw = offset(w, M)
                sw = sum(w)
                Aw = Fr(3 ** l, 2 ** sw)
                Ai = Fr(3 ** i, 2 ** sum(w[:i]))
                Ae = Fr(3, 2 ** w[i])
                u_full = w[i:]
                u_next = w[i + 1:]
                for x in range(cw % 3 ** l, M, 3 ** l):
                    zmod = 3 ** (r + 1)
                    z = ((x - cw) // 3 ** l) * pow(2, sw, zmod) % zmod
                    fz = f[r][z % 3 ** r] if r else Fr(1)
                    if r == 0 and z % 3 == 0:
                        pass  # f_0 = 1; the unit restriction is on the alternatives only
                    my = 3 ** (l - i + r + 1)
                    yi = (offset(u_full, my) + 3 ** len(u_full) * pow(pow(2, sum(u_full), my), -1, my) * z) % my
                    if u_next:
                        my2 = 3 ** (l - i - 1 + r + 1)
                        yn = (offset(u_next, my2) + 3 ** len(u_next) * pow(pow(2, sum(u_next), my2), -1, my2) * z) % my2
                    else:
                        yn = z
                    S_i = Lg[l - i][yi % 3 ** (D + l - i)] - Ae * Lg[l - i - 1][yn % 3 ** (D + l - i - 1)]
                    assert S_i >= 0
                    q = Ai * Aw * fz * S_i
                    tot_q[x] = tot_q.get(x, 0) + q
            worst = Fr(0)
            cap = Fr(0)
            mass = Fr(0)
            for x in range(M):
                p = rows[n][i][x % 3 ** n]
                qq = tot_q.get(x, Fr(0))
                assert qq <= p, ("planted bound fails", n, l, i, x)
                if p:
                    worst = max(worst, qq / p)
                cap += qq
                mass += p
            worst_all = max(worst_all, worst)
            print(" %d  %d  %d  %d  %6d  %.6f  %.6f  %d"
                  % (n, l, r, i, M, float(worst), float(cap / mass), shared))
print("\nPASS: p_i >= sum over good w of q_(i,w) at every point, all cases above; worst ratio %.6f" % float(worst_all))
print("elapsed %.1f s" % (time.time() - T0))
