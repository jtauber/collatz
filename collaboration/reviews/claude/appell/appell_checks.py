"""Claude's independent checks for AppellCert/appell.md (Gemini). Standard library only; shares no code with appell.py.

A. Theorem 1, exactly: b_k from (7) with closed-form inner sums; the martingale identity E_*[u^k P_k(q')] = P_k(q) as a
   polynomial identity in q for k <= 6; |b_k| <= (2/3)^k for k <= 60 (60-digit decimals); the side constants.
B. Theorem 1 part 3, numerically: h(y) = y^-gamma Psi(-y) from the power series; Pi at y, 3y/2, 9y/4.
C. Theorem 2, recomputed by a different method: my own suffix test (from the Paper 9 review), then for each of the 48
   box corners and each live residue an exact-breakpoint sweep in d over [0, 3]. On each elementary interval the
   bound is one cubic in d, maximised at its endpoints and critical points (doubles; margins are reported). Adds the
   tail (13) and checks the d >= 3 bound and the side conditions at every corner.
Run: python3 -I -B appell_checks.py
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import comb, log, exp, floor, ceil, sqrt
import time


# ---------- A. exact algebra ----------

def inner(k, r):
    """sum_{l>=2} 3 4^-l (1 - 2^(1-l))^(k-r) (3 2^-l)^r, exactly."""
    tot = F(0)
    for m in range(k - r + 1):
        e = 2 + r + m
        tot += comb(k - r, m) * F(-2) ** m * F(1, 4 ** e) / (1 - F(1, 2 ** e)) * 4 ** 0
    return 3 ** (r + 1) * tot * F(1, 1)


def bs_exact(K):
    b = [F(1)]
    for k in range(1, K + 1):
        Eu = F(3 ** (k + 1), 2 ** (k + 2) - 1)
        rhs = -sum(comb(k, r) * inner(k, r) * b[r] for r in range(k))
        b.append(rhs / (Eu - 1))
    return b


def poly_P(b, k):
    return [comb(k, j) * b[k - j] for j in range(k + 1)]   # coefficient of q^j


def polymul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def martingale_ok(b, k):
    """E_* [u^k P_k(q')] with q' = (2^l (q+1) - 2)/3 and u = 3/2^l, as a polynomial in q; compare with P_k."""
    P = poly_P(b, k)
    out = [F(0)] * (k + 1)
    for j, cj in enumerate(P):
        # ((2^l (q+1) - 2)/3)^j = 3^-j sum_i C(j,i) 2^(l i) (q+1)^i (-2)^(j-i)
        for i in range(j + 1):
            # E_*[u^k 2^(l i)] = sum_l 3 4^-l 3^k 2^(-l k) 2^(l i) = 3^(k+1) / (2^(2+k-i) - 1)
            w = cj * F(comb(j, i) * (-2) ** (j - i), 3 ** j) * F(3 ** (k + 1), 2 ** (2 + k - i) - 1)
            for t in range(i + 1):          # (q+1)^i
                out[t] += w * comb(i, t)
    return out == P


def bs_decimal(K, prec=80):
    getcontext().prec = prec
    D = Decimal
    L = 2 * prec + 40
    b = [D(1)]
    for k in range(1, K + 1):
        Eu = D(3) ** (k + 1) / (D(2) ** (k + 2) - 1)
        rhs = D(0)
        for r in range(k):
            s = D(0)
            for l in range(2, L):
                x = D(2) ** (1 - l)
                s += 3 * D(4) ** (-l) * (1 - x) ** (k - r) * (3 * D(2) ** (-l)) ** r
            rhs -= comb(k, r) * s * b[r]
        b.append(rhs / (Eu - 1))
    return b


# ---------- C. certificate ----------

def v2(n):
    return (n & -n).bit_length() - 1


def restriction(j, i, rho, b, R0):
    """My Paper 9 review's suffix test: None if index (j, i) is impossible for top residue rho mod 2^b, else the
    least d allowed. Reads at most b + j bits."""
    h = 1 << j
    r = b + j
    res = (h * rho + 2 * i) % (1 << r)
    alpha, beta = F(h), F(2 * i)
    lb = -beta / alpha
    ratio = F(1, h)
    while r > 0:
        z = (3 * res + 2) % (1 << r)
        l = r if z == 0 else v2(z)
        alpha = alpha * 3 / (1 << l)
        beta = (3 * beta + 2) / (1 << l) - 1
        ratio = ratio * (1 << l) / 3
        if ratio * R0 > 1:
            return None
        lb = max(lb, -beta / alpha)
        if l == r:
            break
        res = ((z >> l) - 1) % (1 << (r - l))
        r -= l
    return lb


def gcoef(a, h):
    """g_h(q) = sum_k a_k h^-k P_k(q) = c0 + c1 q + c2 q^2 + c3 q^3."""
    a1, a2, a3 = a
    return (-0.5 * a1 / h + 0.01 * a3 / h ** 3, a1 / h - a2 / h ** 2, a2 / h ** 2 - 1.5 * a3 / h ** 3, a3 / h ** 3)


def root_g1(a, h):
    """Unique q > 1 with g_h(q) = 1 (g_h < 1 on [0, 1], increasing after)."""
    c = gcoef(a, h)
    g = lambda q: c[0] + c[1] * q + c[2] * q * q + c[3] * q ** 3
    lo, hi = 1.0, 2.0
    while g(hi) < 1:
        hi *= 2
    for _ in range(200):
        mid = (lo + hi) / 2
        if g(mid) < 1:
            lo = mid
        else:
            hi = mid
    return hi


def term_in_d(a, h, s):
    """h^-2 (1 - g_h(h d + s)) as cubic coefficients in d."""
    c = gcoef(a, h)
    # q = h d + s
    q1 = [s, h]
    q2 = [s * s, 2 * s * h, h * h]
    q3 = [s ** 3, 3 * s * s * h, 3 * s * h * h, h ** 3]
    out = [0.0] * 4
    out[0] += 1
    for coef, qp in ((c[0], [1]), (c[1], q1), (c[2], q2), (c[3], q3)):
        for n, x in enumerate(qp):
            out[n] -= coef * x
    return [x / (h * h) for x in out]


def cubic_max(co, lo, hi):
    A0, A1, A2, A3 = co
    f = lambda d: A0 + d * (A1 + d * (A2 + d * A3))
    best = max(f(lo), f(hi))
    # f' = A1 + 2 A2 d + 3 A3 d^2
    if abs(A3) > 1e-300:
        disc = 4 * A2 * A2 - 12 * A3 * A1
        if disc >= 0:
            for sgn in (-1, 1):
                d = (-2 * A2 + sgn * sqrt(disc)) / (6 * A3)
                if lo < d < hi:
                    best = max(best, f(d))
    elif abs(A2) > 1e-300:
        d = -A1 / (2 * A2)
        if lo < d < hi:
            best = max(best, f(d))
    return best


def sweep(a, terms, dmin):
    """sup over d in [dmin, 3] of mandatory + sum of positive parts; terms = [(j, i, th)]."""
    pieces = [(dmin, 3.0, term_in_d(a, 1, 0))]          # mandatory, class 0, with its sign
    for j, i, th in terms:
        h = 1 << j
        top = (root_g1(a, h) - 2 * i) / h if (j, a) not in ROOT else (ROOT[(j, a)] - 2 * i) / h
        lo, hi = max(th, dmin), min(top, 3.0)
        if lo < hi:
            pieces.append((lo, hi, term_in_d(a, h, 2 * i)))
    ev = {}
    for lo, hi, co in pieces:
        ev.setdefault(lo, [0.0] * 4)
        ev.setdefault(hi, [0.0] * 4)
        for n in range(4):
            ev[lo][n] += co[n]
            ev[hi][n] -= co[n]
    pts = sorted(ev)
    run = [0.0] * 4
    best, arg = -1e9, None
    for n in range(len(pts) - 1):
        for c in range(4):
            run[c] += ev[pts[n]][c]
        if pts[n] < dmin or pts[n] >= 3.0:
            continue
        v = cubic_max(run, pts[n], pts[n + 1])
        if v > best:
            best, arg = v, pts[n]
    return best, arg


ROOT = {}


def tail13(a, J):
    a1, a2, a3 = a
    H = 2.0 ** J
    b1, b2, b3 = a1 - a2 / H, a2 - 1.5 * a3 / H, a3
    assert b1 > 0 and b2 > 0
    M = 1 + a1 / (2 * H)
    f = lambda x: b1 * x + b2 * x * x + b3 * x ** 3
    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < M else (lo, mid)
    x = hi
    I = M * x - b1 * x * x / 2 - b2 * x ** 3 / 3 - b3 * x ** 4 / 4
    al = 2.0 ** -J
    return 4 / 3 * al * al + 4 / 7 * a1 * al ** 3 + al * I


def d3_bound(a):
    a1, a2, a3 = a
    g13 = 2.5 * a1 + 6 * a2 + 13.51 * a3
    f = lambda x: 0.75 * a1 * x + 0.5 * a2 * x * x + 0.25 * a3 * x ** 3
    lo, hi = 0.0, 20.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 1 else (lo, mid)
    x = hi
    I = x - 0.375 * a1 * x * x - a2 * x ** 3 / 6 - a3 * x ** 4 / 16
    return (1 - g13) + 1 / 3 + a1 / 14 + a2 / 60 + 49 * a3 / 3100 + I / 2


def rbar(k, R):
    return 1.0 if R == 1 else (R ** k - 1) / (k * log(R))


def fR(R):
    return 2 * log(R) / (1 - R ** -2)


C = (0.027, 0.105, 0.163)
ROWS = [  # (R-, R+, R0, b, J, cap)
    (1.0, 6 / 5, F(1), 2, 7, 1.85),
    (6 / 5, 7 / 5, F(1), 4, 8, 1.64),
    (7 / 5, 36 / 25, F(7, 5), 8, 8, 1.60),
    (36 / 25, 37 / 25, F(36, 25), 10, 9, 1.568),
    (37 / 25, 599 / 400, F(36, 25), 10, 9, 1.555),
    (599 / 400, 3 / 2, F(36, 25), 10, 10, 1.5534),
]


def main():
    t0 = time.time()
    b = bs_exact(8)
    print("A. b_0..b_8 from (7), exactly:", [str(x) for x in b])
    assert b[1] == F(-1, 2) and b[2] == 0 and b[3] == F(1, 100) and b[4] == F(2, 375)
    for k in range(1, 7):
        assert martingale_ok(b, k), k
    print("A. E_*[u^k P_k(q')] = P_k(q) identically in q for k = 1..6: exact")
    bd = bs_decimal(60)
    worst = max(abs(float(bd[k])) / (2 / 3) ** k for k in range(1, 61))
    assert all(abs(float(bd[k]) - float(b[k])) < 1e-30 for k in range(9))
    print("A. max_k<=60 |b_k| / (2/3)^k = %.4f (<= 1 claimed)" % worst)
    # side constants
    P1 = lambda q: q - F(1, 2)
    P2 = lambda q: q * q - q
    P3 = lambda q: q ** 3 - F(3, 2) * q * q + F(1, 100)
    assert (P1(4), P2(4), P3(4)) == (F(7, 2), 12, F(4001, 100)) and P3(3) == F(1351, 100)
    assert P2(F(1, 2)) == F(-1, 4) and P3(1) == F(-49, 100)
    gam = log(4 / 3) / log(3 / 2)
    Cg = 1 / (4 * 2 ** gam - 1)
    s = sum(exp(-3 * 1.5 ** m) for m in range(60))
    print("A. P_k(4) = 7/2, 12, 4001/100; P_3(3) = 1351/100; minima -1/2, -1/4, -49/100; gamma = %.10f; "
          "C_gamma = %.5f; sum e^(-3 (3/2)^m) = %.5f" % (gam, Cg, s))
    # B. pantograph numerics
    getcontext().prec = 80
    bd = bs_decimal(160, 90)
    getcontext().prec = 90

    def Psi(y):
        y = Decimal(y)
        tot, term = Decimal(0), Decimal(1)
        for k in range(len(bd)):
            tot += bd[k] * term
            term = term * (-y) / (k + 1)
        return tot

    hs = [(y, float(Psi(y)) / y ** gam) for y in (9, 10, 11, 12, 13, 13.5)]
    print("B. h(y) on [9, 13.5]:", ", ".join("%.6f" % v for _, v in hs))
    big = [float(Psi(y)) / y ** gam for y in (1, 2, 3, 5, 8)]
    print("B. h(y) at 1, 2, 3, 5, 8:", ", ".join("%.5f" % v for v in big))
    pis = [float(Psi(y)) / y ** gam for y in (20, 30, 45)]
    print("B. Pi from y = 20, 30, 45: %.10f %.10f %.10f" % tuple(pis))
    # C. certificate
    overall = []
    for (Rm, Rp, R0, bb, J, cap) in ROWS:
        lo_a = [floor(C[k] * rbar(k + 1, Rm) * 1e5) / 1e5 for k in range(3)]
        hi_a = [ceil(C[k] * rbar(k + 1, Rp) * 1e5) / 1e5 for k in range(3)]
        corners = [(x, y, z) for x in (lo_a[0], hi_a[0]) for y in (lo_a[1], hi_a[1]) for z in (lo_a[2], hi_a[2])]
        live = []
        for rho in range(0, 1 << bb, 4):
            th0 = restriction(0, 0, rho, bb, R0)
            if th0 is None or th0 > 3:
                continue
            terms = []
            for j in range(1, J):
                h = 1 << j
                for i in range(-(3 * h) // 2, h + 1):
                    th = restriction(j, i, rho, bb, R0)
                    if th is not None and th <= 3:
                        terms.append((j, i, float(th)))
            live.append((rho, float(max(F(0), th0)), terms))
        best, where, worst_d3, worst_tail = -1e9, None, -1e9, 0
        for a in corners:
            for j in range(1, J):
                ROOT[(j, a)] = root_g1(a, 1 << j)
            tb = tail13(a, J)
            worst_tail = max(worst_tail, tb)
            worst_d3 = max(worst_d3, d3_bound(a))
            a1, a2, a3 = a
            assert 3.5 * a1 + 12 * a2 + 40.01 * a3 > 1 and 1.75 * a1 + 3 * a2 + 5 * a3 > 1
            for rho, dmin, terms in live:
                v, d = sweep(a, terms, dmin)
                if v + tb > best:
                    best, where = v + tb, (a, rho, d)
        clb = 1 / (fR(Rp) * cap)
        overall.append(clb)
        print("C. R in [%.4f, %.4f] (b, J) = (%d, %d): live residues %d; sup over 8 corners %.6f < cap %.4f "
              "(margin %.2e); d>=3 bound %.4f; tail <= %.2e; C_lb %.6f"
              % (Rm, Rp, bb, J, len(live), best, cap, cap - best, worst_d3, worst_tail, clb))
        assert best < cap and worst_d3 < 0
    print("C. C >= min C_lb = %.7f > 0.4410" % min(overall))
    assert min(overall) > 0.441
    print("PASS")


if __name__ == "__main__":
    main()
