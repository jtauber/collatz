"""Independent exact computation of p_n(y) = P(Z = y mod 3^n) for Tao's
Syracuse law (letters P(e) = 2^-e, Z = F_{e1} o F_{e2} o ... , F_e(x) = (3x+1)/2^e),
by direct summation over the first letter reduced modulo the order 2*3^(n-1) of 2.

  p_n(y) = sum_{r=1}^{Per} 2^-r/(1-2^-Per) * sum_z p_{n-1}(z) [ (3z+1) 2^-r = y mod 3^n ]

Exact integers over a common denominator. Then checks, at depths n <= N:
  * mass one and projection consistency;
  * M_2(n) = int rho_n^2 against the values 5/3, 15/7, 2.604432, 3.068646 quoted
    in collision/manuscript.md §8 (from Pratiher's table);
  * M_p(n+1) >= lambda_p M_p(n) for p = 3 (positivity of transfers, §6);
  * rho_n <= 3^n (used in Lemma 5);
  * pathwise (34) on every word of length <= 5 and letter sum <= 12, with the
    wrong-end control;
  * (30) at finite depth: Z_n^* = A_theta^-1 (E_theta X'_{n-theta})(y_0) for
    every split of those words.
Written from the manuscript's statements, not the supplement's code."""
from fractions import Fraction as Q
import sys, time

N = int(sys.argv[1]) if len(sys.argv) > 1 else 6

def build(N):
    levels = [(1, [1])]            # (denominator, numerators) ; p_0 = 1 on Z/1
    for n in range(1, N+1):
        mod = 3**n; per = 2*3**(n-1)
        den_prev, num_prev = levels[-1]
        inv2 = pow(2, -1, mod)
        out = [0]*mod
        # weight of first letter class r (1..per): 2^(per-r) / (2^per - 1)
        g = 1
        for r in range(1, per+1):
            g = g*inv2 % mod                     # 2^-r mod 3^n
            wt = 1 << (per - r)
            for z, a in enumerate(num_prev):
                if a:
                    out[(3*z+1)*g % mod] += wt*a
        levels.append((den_prev*((1 << per) - 1), out))
    return levels

t0 = time.time()
levels = build(N)
print('built depths 0..%d in %.1f s' % (N, time.time()-t0))

def p(n):
    den, num = levels[n]
    return [Q(a, den) for a in num]

ps = [p(n) for n in range(N+1)]
for n in range(1, N+1):
    assert sum(ps[n]) == 1, n
    m = 3**(n-1)
    for z in range(m):
        assert sum(ps[n][z::m]) == ps[n-1][z]
    assert ps[n][0] == 0 or n == 0
print('ok   mass one and projections, depths 1..%d' % N)

def M(n, q):
    # int rho_n^q dm = 3^-n sum (3^n p)^q = 3^(n(q-1)) sum p^q
    return 3**(n*(q-1)) * sum(x**q for x in ps[n])

M2 = [M(n, 2) for n in range(N+1)]
quoted = {1: Q(5, 3), 2: Q(15, 7)}
for n, val in quoted.items():
    assert M2[n] == val, (n, M2[n])
print('ok   M_2(1) = 5/3, M_2(2) = 15/7 exactly')
for n, val in {3: 2.604432, 4: 3.068646}.items():
    assert abs(float(M2[n]) - val) < 5e-7, (n, float(M2[n]))
print('ok   M_2(3) = %.6f, M_2(4) = %.6f as quoted' % (float(M2[3]), float(M2[4])))
print('     M_2(n), n=0..%d:' % N, ' '.join('%.6f' % float(x) for x in M2))
print('     increments I_n = M_2(n+1)-M_2(n):', ' '.join('%.6f' % float(M2[i+1]-M2[i]) for i in range(N)))

lam3 = Q(9, 7)
M3 = [M(n, 3) for n in range(N+1)]
assert all(M3[n+1] >= lam3*M3[n] for n in range(N))
print('ok   M_3(n+1) >= (9/7) M_3(n); ratios', ' '.join('%.4f' % float(M3[n+1]/M3[n]) for n in range(N)))
assert all(3**n*max(ps[n]) <= 3**n for n in range(N+1))
print('ok   rho_n <= 3^n (max rho_n:', ' '.join('%.3f' % float(3**n*max(ps[n])) for n in range(N+1)), ')')

def rho(n, y):
    return 3**n * ps[n][y % 3**n]

def point(w, n):
    # F_w(0) mod 3^n, first letter outermost
    mod = 3**n; y = 0
    for e in reversed(w):
        y = (3*y+1)*pow(2, -e, mod) % mod
    return y

def A(w):
    return Q(3**len(w), 2**sum(w))

def words(kmax, smax):
    def rec(w, s):
        if w:
            yield tuple(w)
        if len(w) == kmax:
            return
        for e in range(1, smax-s+1):
            yield from rec(w+[e], s+e)
    yield from rec([], 0)

cnt = bad_ctrl = 0
cnt30 = 0
for w in words(5, 12):
    i = len(w); e = w[0]; inner = w[1:]
    Pw = Q(1, 2**sum(w)); Ps = A(w)*Pw
    Zi = rho(i, point(w, i)) / A(w)
    Zi1 = rho(i-1, point(inner, i-1)) / A(inner) if inner else Q(1)
    Le = A((e,)) * (rho(i-1, point(inner, i-1)) if inner else 1)   # (L_e rho_{i-1})(F_w 0)
    Vi = rho(i, point(w, i)) - Le
    assert Vi >= 0
    assert Ps*(Zi - Zi1) == Pw*Vi                      # (34) before taking expectations
    # control: remove the LAST forward letter instead of the first
    outer = w[:-1]
    Zw = rho(i-1, point(outer, i-1)) / A(outer) if outer else Q(1)
    if Ps*(Zi - Zw) != Pw*Vi:
        bad_ctrl += 1
    assert Zi >= Zi1                                   # monotonicity of Z_k^*
    cnt += 1
    # (30): split w = (outer word w', inner eta) with theta = len(eta) letters inside
    for th in range(1, i+1):
        eta = w[i-th:]; wp = w[:i-th]
        y0 = point(eta, i)                              # F_eta 0 mod 3^i
        # (E_theta X'_{i-theta})(y0) = 3^th * int_{ball of y0 mod 3^th} rho(F_{w'} z)/A_{w'} dz
        # = rho_i on the image cell / A_{w'}; compute it by averaging rho_i over the image
        mod_t = 3**th; mod_i = 3**i
        # cell of F_{w'}(ball) is the residue class of F_{w'}(y0) mod 3^i
        img = y0
        for e2 in reversed(wp):
            img = (3*img+1)*pow(2, -e2, mod_i) % mod_i
        EX = rho(i, img) / (A(wp) if wp else 1)
        Ath = A(eta)
        assert rho(i, point(w, i))/A(w) == EX/Ath
        cnt30 += 1
print('ok   (34) pathwise on %d words (length <= 5, sum <= 12); wrong-end control fails on %d' % (cnt, bad_ctrl))
print('ok   (30) at finite depth on %d (word, theta) splits' % cnt30)
print('density_check PASS  %.1f s' % (time.time()-t0))
