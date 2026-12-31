"""Independent high-precision check of every constant in FourPiece.md.

Run: uv run --offline --with mpmath python -B constants_check.py
Shares no code with four_piece_audit.py.  Uses mpmath at 60 digits; every
comparison is printed with its margin so that rounding cannot hide a failure.
"""
from mpmath import mp, mpf, log, pi, ceil, floor

mp.dps = 60
LN2, LN3 = log(2), log(3)
p = LN2 / LN3           # log_3 2
lam = 1 / p             # log_2 3
ok_all = True


def report(name, lhs, rhs, strict=True):
    """Print lhs < rhs (or <=) with the margin rhs - lhs."""
    global ok_all
    ok = lhs < rhs if strict else lhs <= rhs
    ok_all &= bool(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {mp.nstr(lhs, 15)} "
          f"{'<' if strict else '<='} {mp.nstr(rhs, 15)}  margin {mp.nstr(rhs - lhs, 6)}")


def h(z):        # cross-entropy in bits of Bernoulli(p) against Bernoulli(z)
    return -p * log(z, 2) - (1 - p) * log(1 - z, 2)


def omega(z):    # log_3(z / (1 - z))
    return log(z / (1 - z)) / LN3


print("p =", mp.nstr(p, 20), " H(p) =", mp.nstr(h(p), 20))

# ---- Section 1 moment table: R_j <= (L-1) L^(j-1) and L <= P^eps ----------
moment = {  # (P, bias, j): (R_j, L, eps)
    (2, "0.605", 9): ("0.000044635365", "1.00004462", "0.000065"),
    (3, "0.615", 9): ("0.015353682232", "1.013764", "0.01245"),
    (3, "0.615", 11): ("0.008023040369", "1.0074492", "0.006756"),
    (2, "0.627", 16): ("0.000015891804", "1.000015888018", "0.0000229214"),
    (3, "0.630", 25): ("0.000556631919", "1.000549343306", "0.0004998966"),
}
print("\n# Section 1 table")
for (P, bias, j), (R, L, eps) in moment.items():
    R, L, eps = mpf(R), mpf(L), mpf(eps)
    report(f"P={P} j={j} R_j <= (L-1)L^(j-1)", R, (L - 1) * L ** (j - 1), strict=False)
    report(f"P={P} j={j} log_P L < eps", log(L) / log(P), eps)
# 448 (26) states d_P above 0.999977078618 (binary) and 0.999500103469 (ternary)
report("448(26) binary 1-d_P <= eps_2", 1 - mpf("0.999977078618"), mpf("0.0000229214"), False)
report("448(26) ternary 1-d_P <= eps_3", 1 - mpf("0.999500103469"), mpf("0.0004998966"), False)

# ---- Section 2: U, A, c --------------------------------------------------
rows = [  # name, eps2, eps3, b, a, Q, U, A, c, targets
    ("9/9", "0.000065", "0.01245", "0.605", "0.615", 2048, "0.953621", "0.93826", "0.404",
     {3: "0.94", 6: "0.93831", 9: "0.938262", 12: "0.938262"}),
    ("9/11", "0.000065", "0.006756", "0.605", "0.615", 2048, "0.952371", "0.93660", "0.405",
     {3: "0.93824", 6: "0.93665", 9: "0.936602", 12: "0.936602"}),
    ("16/25", "0.0000229214", "0.0004998966", "0.627", "0.630", 2 ** 18, "0.950079895",
     "0.9334407", "0.4894", {3: "0.93598", 6: "0.93355", 9: "0.933445", 12: "0.933441"}),
]
for name, e2, e3, b, a, Q, U, A, c, targets in rows:
    e2, e3, b, a, U, A, c = map(mpf, (e2, e3, b, a, U, A, c))
    print(f"\n# Row {name}  (Q = {Q})")
    L0 = h(b) + e2 / 4
    L1 = h(a) + e3 / 4
    Rr = omega(a) - omega(b) - e3 / 4
    print("  h_b, h_a =", mp.nstr(h(b), 15), mp.nstr(h(a), 15))
    print("  omega_b, omega_a =", mp.nstr(omega(b), 15), mp.nstr(omega(a), 15))
    print("  L0, L1, R =", mp.nstr(L0, 15), mp.nstr(L1, 15), mp.nstr(Rr, 15))
    report("R > 0", mpf(0), Rr)
    report("L0 <= L1", L0, L1, False)
    Umin = L0 + (L1 - L0) / (1 + 4 * Rr)
    # brute-force the min over Y of the two exponents to confirm the closed form
    Ystar = 4 * (L1 - L0) / (1 + 4 * Rr)
    worst = max(min(L0 + y / 4, L1 - Rr * y) for y in
                [Ystar * k / 1000 for k in range(0, 3001)])
    report("closed-form max-min equals grid max (diff)", abs(worst - Umin), mpf("1e-40"), False)
    report("L0 + (L1-L0)/(1+4R) <= U", Umin, U, False)
    Amin = U - (1 - U) * (1 - mpf(13) / Q) / 3
    cmin = omega(b) + (1 - U) / 3
    report("U - (1-U)(1-13/Q)/3 <= A", Amin, A, False)
    report("omega_b + (1-U)/3 <= c", cmin, c, False)
    # margins of the two count tests (coefficients of n/Q)
    report("13p - 6 > 0", mpf(0), 13 * p - 6)
    report("13p - 8 > 0", mpf(0), 13 * p - 8)
    # restart recursion of Section 3
    bi = mpf(1)
    for i in range(12):
        d = (bi - A) / (bi + c)
        assert abs(bi * (1 - d) - (A + c * d)) < mpf("1e-50")  # the two forms agree
        report(f"  step {i}: 2/2^60 < d_i < 0.05 (d_i)", mpf(2) / 2 ** 60, d)
        if not d < mpf("0.05"):
            ok_all = False
            print("FAIL d_i >= 0.05")
        bi = A + c * d + mpf("1e-9")
        if i + 1 in targets:
            report(f"  b_{i + 1} < table entry", bi, mpf(targets[i + 1]))
    # fixed point of the recursion, for context
    fp = A + mpf("1e-9") * (A + c) / A
    print("  approximate fixed point A + 1e-9 (A+c)/A =", mp.nstr(fp, 15))

# ---- scalar inequalities -------------------------------------------------
print("\n# Scalar inequalities")
report("2 log2 3 >= 3.16", mpf("3.16"), 2 * lam, False)
report("C0 = 2^16 3^25 < 2^56", mpf(2) ** 16 * mpf(3) ** 25, mpf(2) ** 56)
report("Fejer 2 pi^2 <= 32", 2 * pi ** 2, mpf(32), False)
report("(1 + 8 pi t) <= 32 (t+1) at t = 1 (worst ratio)", 1 + 8 * pi, mpf(64), False)
report("height: 4/3 + log2(3/2) < 2", mpf(4) / 3 + log(mpf(3) / 2, 2), mpf(2))
report("restart: (4/3) log2(3/2) < 0.79", mpf(4) / 3 * log(mpf(3) / 2, 2), mpf("0.79"))
report("H bound: (4/3) log2(3/2) < 0.8 - 2/n (n large)", mpf(4) / 3 * log(mpf(3) / 2, 2), mpf("0.8"))
report("(20/19)^12 < 2", (mpf(20) / 19) ** 12, mpf(2))
# ln c_* > T_Q given n/Q >= 100 T_Q, T_Q >= 1: 316 T ln 2 - ln 12 > T
report("ln(2^{316}/12) > 1 (T_Q = 1 worst case)", mpf(1), 316 * LN2 - log(12))
report("12 * 2^{-3.16 x} <= 2^{-2 x} at x = n/Q = 100", 12 * mpf(2) ** (-316), mpf(2) ** (-200), False)
# prefactor budget in Section 3: log2(2^70 (t+1)^14 + 12 n) <= 1e-9 n for n >= 2^60
worst = max(log(mpf(2) ** 70 * (2 * mpf(2) ** k) ** 14 + 12 * mpf(2) ** k, 2) - mpf("1e-9") * mpf(2) ** k
            for k in range(60, 200))
report("max_{60<=k<200} [log2(2^70 (2n)^14 + 12n) - 1e-9 n], n = 2^k", worst, mpf(0))
# (F2) constant: shapes (t+1)^13, Fejer 32, C0 < 2^56, 1+8 pi l <= 32(t+1), +1 rounding bit
report("2^5 * 2^56 * 2^5 * 2^1 <= 2^70", mpf(2) ** 67, mpf(2) ** 70, False)
# H claim: 2^70 (t+1)^14 2^{An + 2c} + 2^{0.8 n} <= 2^72 (2n)^14 2^{An} needs 2c < 1
report("2c < 1 for the largest c = 0.4894", 2 * mpf("0.4894"), mpf(1))
# groups at most 3n: 2 dates times (t+1) counts, t <= 4n/3
report("2 (4n/3 + 1) <= 3n at n = 6", 2 * (mpf(4) * 6 / 3 + 1), mpf(18), False)
print("\nALL PASS" if ok_all else "\nSOME CHECK FAILED")
