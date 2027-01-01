"""Independent exact check of the split paper's finite numbers (Claude, 1 Jan 2027).

Functions on Z/3^k are lists indexed by residue. L and T lift a depth-k function to depth k+1:
  (L g)(y) = sum_e A_e [y in I_e] g(F_e^{-1} y),  (T g)(y) = sum_e A_e^2 [y in I_e] g(F_e^{-1} y),
with A_e = 3/2^e, F_e^{-1}(y) = (2^e y - 1)/3, and exponents grouped mod 2*3^k (exact geometric sums).
Rows: f_s = L^s 1, t_s = T^s 1, G_0 = 1, G_s = f_s^2 - T(f_{s-1}^2), p_i = T^i G_{n-i} (Part III (3)).
Written from the definitions in the manuscript, without reading split_information.py or split_exponent.py.
"""
from fractions import Fraction as F
from math import log2

def lift(g, k, square):
    P = 2 * 3**k; N = 3**(k + 1); out = [F(0)] * N
    r = F(1, 4) if square else F(1, 2); base = 9 if square else 3
    w = [base * r**c / (1 - r**P) for c in range(P + 1)]
    for y in range(N):
        s = F(0)
        for c in range(1, P + 1):
            v = pow(2, c, N) * y % N
            if v % 3 != 1: continue
            s += w[c] * g[((v - 1) // 3) % 3**k]
        out[y] = s
    return out

def up(g, k, m):  # view a depth-k function at depth m >= k
    return [g[y % 3**k] for y in range(3**m)]

def rows(n):
    f = [[F(1)]]; t = [[F(1)]]
    for k in range(n):
        f.append(lift(f[k], k, False)); t.append(lift(t[k], k, True))
    G = [[F(1)]]
    for s in range(1, n + 1):
        sq = [x * x for x in f[s]]; Tsq = lift([x * x for x in f[s - 1]], s - 1, True)
        G.append([a - b for a, b in zip(sq, Tsq)])
    p = []
    for i in range(n + 1):
        g, k = G[n - i], n - i
        for _ in range(i):
            g = lift(g, k, True); k += 1
        p.append(g)
    return f, t, G, p

def integral(g):  # Haar integral of a depth-k function
    return sum(g) / len(g)

def proj(g, k, h):  # cell integrals at depth h (unnormalised by M_n)
    out = [F(0)] * 3**h
    for y, v in enumerate(g):
        out[y % 3**h] += v / 3**k
    return out

if __name__ == "__main__":
    # (6): t_1 and the ratios t_2/t_1 on the units modulo nine
    f, t, G, p = rows(2)
    print("t_1 on residues 0,1,2:", [str(x) for x in t[1]])
    print("91 t_2/t_1 on 1,2,4,5,7,8:", [str(91 * t[2][y] / t[1][y % 3]) for y in (1, 2, 4, 5, 7, 8)])
    n = 5
    f, t, G, p = rows(n)
    M = sum(integral(r) for r in p)
    fsq = [x * x for x in f[n]]
    print("sum_i p_i == f_n^2 at n=5:", all(sum(r[y] for r in p) == fsq[y] for y in range(3**n)))
    print("M_5 =", float(M), " integral f_5^2 =", float(integral(fsq)))
    # Part III section 8: d = n = 5 miss probabilities
    miss_c = sum(min(r[y] for r in p) for y in range(3**n)) / 3**n / M
    miss_u = sum(min(tt[y % 3**i] for i, tt in enumerate(t)) for y in range(3**n)) / 3**n / (n + 1)
    print("E_{5,5} collision = %.10f   uniform noise = %.10f" % (float(miss_c), float(miss_u)))
    # Part IV section 1: n=5, h=2 decision error and information; h=1 information
    for h in (1, 2, 3):
        joint = [proj(r, n, h) for r in p]  # joint[i][x] * (1/M) = P(K=i, X_h=x)
        early = sum(sum(joint[i]) for i in range(h)) / M
        err = sum(min(sum(joint[i][x] for i in range(h)), sum(joint[i][x] for i in range(h, n + 1))) for x in range(3**h)) / M
        px = [sum(joint[i][x] for i in range(n + 1)) / M for x in range(3**h)]
        pk = [sum(joint[i]) / M for i in range(n + 1)]
        I = sum(float(joint[i][x] / M) * log2(float(joint[i][x] / M / (px[x] * pk[i])))
                for i in range(n + 1) for x in range(3**h) if joint[i][x] > 0)
        print("h=%d: P(K<h) = %.9f  best binary error = %.9f  late always optimal: %s  I(K;X_h) = %.9f bits"
              % (h, float(early), float(err), err == early, I))
    # (6) at n=5: Q_{h-l} <= (273/4)^(l-1) t_h on depth-h cells, for every h
    ok = True
    for h in range(1, n + 1):
        th = proj(t[h], h, h)
        for l in range(1, h + 1):
            i = h - l; Q = [v / integral(p[i]) for v in proj(p[i], n, h)]
            ok &= all(Q[x] <= F(273, 4)**(l - 1) * th[x] for x in range(3**h))
            if l == 1: ok &= Q == th
    print("(6) holds on all cells for n=5, 1<=h<=5 (equality at l=1):", ok)
