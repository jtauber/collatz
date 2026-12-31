#!/usr/bin/env python3
"""Exploration beyond tilt.md (not needed for its claims).

1. Section 1 at algebraic units.  Members of a cell sit at 3 mod 4, so
   F_b(x,t) = t^(3-x) * R_b(m0), R_b(m0) = sum_{j<W/4} h_b(m0+j) u^j,
   with u = t^4, h_b(m) = g_b(4m+3), m0 = floor(x/4).  Hence the sign of F_b
   depends only on u, and F_b can vanish only if u is a root of a nonzero
   polynomial with coefficients in {-1,0,1}.  We test u = phi, 1/phi,
   rho (plastic, rho^3 = rho + 1) and 1/rho, which are such roots and units.
   Exact zero test in Z[u]; sign of nonzero values by mpmath at a precision
   above the norm bound.

2. Section 2 beyond z < 1/3: zeros of E_b and wins for z in [1/3, 1).

Run:  uv run --offline --with mpmath python -B units_explore.py
"""
from fractions import Fraction as Fr
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilt_check as tc  # noqa: E402
import mpmath  # noqa: E402

# minimal polynomials u^d = sum_i c_i u^i, given as (d, [c_0,...,c_{d-1}])
RINGS = {
    "phi":   (2, [1, 1]),        # u^2 = 1 + u
    "1/phi": (2, [1, -1]),       # u^2 = 1 - u
    "rho":   (3, [1, 1, 0]),     # u^3 = 1 + u
    "1/rho": (3, [1, 0, -1]),    # u^3 = 1 - u^2
}


def mul_u(a, rel):
    d, cs = rel
    top = a[-1]
    out = [0] + a[:-1]
    return [out[i] + top * cs[i] for i in range(d)]


def div_u(a, rel):
    # u^{-1}: from u^d - sum c_i u^i = 0 with c_0 = +-1:
    # 1 = (u^d - sum_{i>=1} c_i u^i) / c_0, so u^{-1} = (u^{d-1} - sum_{i>=1} c_i u^{i-1}) / c_0
    d, cs = rel
    c0 = cs[0]
    assert c0 in (1, -1)
    # a = sum a_i u^i ; a/u = a_0 u^{-1} + sum_{i>=1} a_i u^{i-1}
    out = a[1:] + [0]
    inv = [-cs[i + 1] for i in range(d - 1)] + [1]
    inv = [v * c0 for v in inv]
    return [out[i] + a[0] * inv[i] for i in range(d)]


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scal(a, s):
    return [x * s for x in a]


def root(rel, prec):
    d, cs = rel
    mpmath.mp.prec = prec
    f = lambda x: x ** d - sum(cs[i] * x ** i for i in range(d))
    guess = {"phi": 1.618, "1/phi": 0.618, "rho": 1.3247, "1/rho": 0.7549}
    return f, guess


def sign_of(a, upows):
    if all(v == 0 for v in a):
        return 0
    val = sum(mpmath.mpf(a[i]) * upows[i] for i in range(len(a)))
    N = max(abs(v) for v in a).bit_length() + 8
    # norm bound: |val| >= 2^{-(d-1)(N+8)} for a nonzero element; demand a margin
    assert abs(val) > mpmath.mpf(2) ** (-(len(a) - 1) * (N + 8) - 16), "precision"
    return 1 if val > 0 else -1


def sec1_units(h, L, M, rel, u):
    """Signs of R(m0) for m0 in [0,M) (M = Q/4) by u R(m0+1) = R(m0) - h(m0) + u^L h(m0+L)."""
    d = rel[0]
    one = [1] + [0] * (d - 1)
    uL = one
    for _ in range(L):
        uL = mul_u(uL, rel)
    R = [0] * d
    for j in reversed(range(L)):       # Horner
        R = add(mul_u(R, rel), scal(one, h[j % M]))
    R0 = R
    signs = []
    zeros = 0
    upows = [u ** i for i in range(d)]
    for m0 in range(M):
        s = sign_of(R, upows)
        zeros += (s == 0)
        signs.append(s)
        R = add(R, scal(one, -h[m0]))
        R = add(R, scal(uL, h[(m0 + L) % M]))
        R = div_u(R, rel)
    assert R == R0
    return signs, zeros


def main():
    print("# units_explore.py: beyond tilt.md")
    print("\n## 1. Section 1 at algebraic units u = t^4")
    print("columns: n w u | x with F_0=0 | x with F_1=0 | wins (x with F_0F_1<0) | "
          "every step of the section 1 proof holds")
    for n in (5, 10, 13):
        k, B, Q, g = tc.build(n)
        M = Q // 4
        h = [[g[b][4 * m + 3] for m in range(M)] for b in (0, 1)]
        assert all(g[b][y] == 0 for b in (0, 1) for y in range(Q) if y % 4 != 3)
        for w in (1, 3, 5, 7):
            W = w * B
            L = W // 4
            prec = 4 * L + 256
            for name, rel in RINGS.items():
                f, guess = root(rel, prec)
                u = mpmath.findroot(f, guess[name])
                res = [sec1_units(h[b], L, M, rel, u) for b in (0, 1)]
                s0 = [v for v in res[0][0] for _ in range(4)]
                s1 = [v for v in res[1][0] for _ in range(4)]
                a = tc.analyse(s0, s1, g, Q)
                wins = a["wins"]
                print(f"{n:2d} {w} {name:>5s} | {4 * res[0][1]} | {4 * res[1][1]} | {wins} | "
                      f"{tc.ok1(a)}")
    print("\n## 2. Section 2 for z >= 1/3 (outside the theorem)")
    print("columns: n w z | zeros of E | sign(E)=sign(D) where D!=0 | max|E-D|/(2z/(1-z)) | "
          "wins (D wins) | D-wins kept | at least 8 wins | every step of the "
          "section 2 proof holds (changes only at departures, etc.)")
    for n in (5, 10):
        k, B, Q, g = tc.build(n)
        for w in (1, 3):
            W = w * B
            D = [tc.window_votes(g[b], Q, W) for b in (0, 1)]
            for z in (Fr(1, 3), Fr(2, 5), Fr(1, 2), Fr(3, 4), Fr(9, 10), Fr(99, 100)):
                p, q = z.numerator, z.denominator
                res = [tc.sec2_T(D[b], Q, p, q) for b in (0, 1)]
                s = [res[b][0] for b in (0, 1)]
                agreeD = all(s[b][x] == tc.sgn(D[b][x]) for b in (0, 1) for x in range(Q)
                             if D[b][x] != 0)
                a = tc.analyse(s[0], s[1], g, Q)
                dw = [x for x in range(Q) if D[0][x] * D[1][x] < 0]
                kept = all(s[0][x] * s[1][x] < 0 for x in dw)
                print(f"{n:2d} {w} {str(z):>6s} | {a['zeros']} | {agreeD} | "
                      f"{max(res[0][2], res[1][2]):.4f} | {a['wins']} ({len(dw)}) | {kept} | "
                      f"{a['wins'] >= 8} | {tc.ok1(a)}")


if __name__ == "__main__":
    main()
