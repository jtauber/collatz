#!/usr/bin/env python3
"""Independent check of CarrySpectrum.md (SHA-256 4bccd52fa23467e2...).

Claude (review subagent), 31 December 2026. Written from the note's
statements, not from carry_spectrum_audit.py. Standard library only.
Constants use Decimal at 60 digits; identities use exact integers and
Fractions; the finite probability checks use floats with stated
tolerances. Run: python3 -B independent_check.py
"""
import math
import random
import time
from collections import defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as Fr
from itertools import product

getcontext().prec = 60
RESULTS = []


def ok(cond, label, detail=""):
    RESULTS.append((label, bool(cond), detail))
    print(("PASS " if cond else "FAIL ") + label + (f"  [{detail}]" if detail else ""))


# ---------------------------------------------------------------- Decimal
def atan_inv(k):
    x = D(1) / k
    x2, term, s, n, sign = x * x, x, x, 1, 1
    while True:
        term *= x2
        n += 2
        sign = -sign
        t = term / n
        if t < D(10) ** -70:
            return s
        s += sign * t


PI = 16 * atan_inv(5) - 4 * atan_inv(239)
LN2, LN3 = D(2).ln(), D(3).ln()


def log2(x):
    return D(x).ln() / LN2


def ln1p(y):
    y = D(y)
    if y < D(10) ** -12:
        return y - y * y / 2 + y ** 3 / 3
    return (1 + y).ln()


def dcos(x):
    x = D(x)
    s, term, k = D(1), D(1), 0
    while True:
        k += 2
        term *= -x * x / (k * (k - 1))
        if abs(term) < D(10) ** -70:
            return s
        s += term


p = LN2 / LN3
lam = 1 / p
theta = -(p * log2(p) + (1 - p) * log2(1 - p))
rho = (1 - p) / p
gamma = -p * log2(rho)
mu = 2 * p * (1 - p)
alpha = theta - D("0.0001")
alpha2 = theta - D(1) / 5000


def section_constants():
    print("\n== A. Constants of the preamble, (3)-(5), section 3 ==")
    print(f"p={p:.15f} theta={theta:.13f} rho={rho:.12f} gamma={gamma:.12f} mu={mu:.12f}")
    print(f"alpha=theta-1e-4={alpha:.13f}  alpha'=theta-1/5000={alpha2:.13f}")
    ok(str(alpha).startswith("0.9498555271"), "alpha = 0.9498555271...")
    ok(str(alpha2).startswith("0.9497555271"), "alpha' = 0.9497555271...")
    ok(gamma < D("0.489"), "gamma < 0.489", f"{gamma:.6f}")
    ok(theta < D("0.95"), "theta < 0.95")
    # tilt identity used in (10): rho^p (1+1/rho) = 2^theta
    ok(abs(rho ** p * (1 + 1 / rho) - D(2) ** theta) < D(10) ** -50, "rho^p(1+1/rho)=2^theta")
    ok(D("0.64") * log2(3) > D("1.014"), "0.64 log2 3 > 1.014", f"{D('0.64')*log2(3):.6f}")
    # (5) contradiction needs 12*2^{-0.014s} <= 2^{-0.013 s}: s >= 1000 log2 12
    ok(1000 * log2(12) < 10000, "12 <= 2^{0.001 s} once s >= 3585", f"{1000*log2(12):.1f}")
    # log c_* >= T_Q from c_* >= 2^{0.014 s}/12 and s >= 1000 T_Q (T_Q >= 1)
    ok(D("0.014") * 1000 * LN2 - D(12).ln() > 1, "0.014*1000*ln2 - ln12 > 1 (onset)")
    # c_* <= 2^{M+1} 3^{u+1} <= 2^{2n}: exponent n+s+1+(u+1)log2 3 - u with u<=n
    for frac in (D(1) / 400, D(1) / 200):
        coeff = 1 + frac + (log2(3) - 1)
        ok(coeff < 2, f"height exponent coefficient < 2 at s<=n*{frac:.4f}", f"{coeff:.5f}")
    for Q, scale in ((65536, 401), (32768, 201), (2 ** 19, 2401), (2 ** 18, 1201)):
        ok(Fr(2 * scale, Q) < Fr(13, 1000), f"2n/Q <= 0.013 s at Q={Q}, n<={scale}s",
           f"{float(Fr(2*scale, Q)):.5f}")
    # section 3 cosine envelope
    y = D("2.25")
    ok(mu * PI ** 2 / 2 > y, "mu pi^2/2 > 2.25", f"{mu*PI**2/2:.5f}")
    ok(mu * PI ** 4 / 24 < y * y * (1 - y / 12) / 2, "mu pi^4/24 < 2.25^2(1-2.25/12)/2",
       f"{mu*PI**4/24:.5f} < {y*y*(1-y/12)/2:.5f}")
    # grid sanity for R(z) <= exp(-2.25 z^2) on [0,1/2] (the proof is the line above)
    worst = None
    for k in range(0, 2001):
        z = D(k) / 4000
        gap = (-(y * z * z)).exp() - (1 - mu * (1 - dcos(PI * z)))
        if k and (worst is None or gap / (z * z) < worst):
            worst = gap / (z * z)
    ok(worst > 0, "R(z) <= exp(-2.25 z^2) on a 2001-point grid of [0,1/2]",
       f"min gap/z^2 = {worst:.5f}")


def digit_sum(c):
    """sum_{d in Z} exp(-c d^2), returned as (sum - 1) to keep precision."""
    s, d = D(0), 1
    while True:
        t = (-c * d * d).exp()
        if t < D(10) ** -80 * (s if s else D(10) ** -500):
            return s
        s += 2 * t
        d += 1
        if d > 200:
            return s


def section_digits():
    print("\n== B. Digit sums: (7) at B=390 and (15) at B=195 ==")
    B = 390
    c = D("2.25") * (B - 1) / 169
    r0 = (-c).exp()
    DB1 = digit_sum(c)  # D_B - 1
    ok(r0 < D("0.00565"), "r0 = exp(-2.25*389/169) < 0.00565", f"{r0:.7f}")
    ok(DB1 <= 2 * r0 / (1 - r0 ** 3), "D_B <= 1+2r0/(1-r0^3)")
    lhs = D(401) / 780 * ln1p(DB1) / LN2
    ok(lhs < D("0.0085"), "(401/780) log2 D_390 < 0.0085", f"{lhs:.6f}")
    n = 2 ** 40
    ok(780 * math.log2(n + 1) + 5 < 0.0005 * (n // 400), "780 log2(n+1)+5 < 0.0005 s at n=2^40")
    # and it improves with n: derivative of RHS 0.0005/400 vs LHS 780/((n+1) ln 2)
    ok(0.0005 / 400 > 780 / ((n + 1) * math.log(2)), "shape-cost margin increases beyond 2^40")
    # count fit in section 4: p*400 - 1 > 249.6 (+1560/s)
    ok(p * 400 - 1 > D("249.6"), "pn-s-1 > B(r+1): 400p-1 > 249.6", f"{p*400-1:.4f}")
    ok((p * 400 - 1 - D("249.6")) * 10000 > 1561, "... with s>=10000 absorbing 1561")

    # (15): J values with exact pair weights
    Bp = 195
    cp = D("2.25") * (Bp - 1)
    wts = [(1 - p) ** 2, 2 * p * (1 - p), p * p]
    ok(wts[0] < D("0.137") and wts[1] < D("0.467") and wts[2] < D("0.399"),
       "pair weights below 0.137, 0.467, 0.399")
    J = {}
    lim = {(0, 0): D("0.009"), (0, 1): D("0.031"), (1, 0): D("0.031"), (1, 1): D("0.064")}
    for l, r in product((0, 1), repeat=2):
        tot = D(0)
        for a in range(3):
            den = 16 + 9 ** a + 36 * l + 4 * 3 ** a * r
            tot += wts[a] * digit_sum(cp / den)
        J[l, r] = tot
        ok(tot < lim[l, r], f"J_{l}{r} < {lim[l, r]}", f"{tot:.7f}")
    Jtot = J[0, 0] + J[0, 1] * J[1, 0] / (1 - J[1, 1])
    Jbound = D("0.009") + D("0.031") ** 2 / (1 - D("0.064"))
    ok(Jbound < D("0.0101"), "J from the four bounds < 0.0101", f"{Jbound:.7f}; exact J={Jtot:.7f}")
    per = D(201) / 390 * ln1p(D("0.0101")) / LN2
    ok(per < D("0.0075"), "(201/390) log2(1.0101) < 0.0075", f"{per:.6f}")
    ok(195 * math.log2(2 ** 40 + 1) * 2 + 5 < 0.0005 * (2 ** 40 // 200), "390 log2(n+1)+5 < 0.0005 s (n=2^40)")
    ok(p * 200 - 1 > D("124.8") and (p * 200 - 1 - D("124.8")) * 10000 > 781,
       "section 9.3 count fit: 200p-1 > 124.8 with margin")
    return J


def section_induction():
    print("\n== C. Sections 5-6 and 9.3: (10), (11), (13) ==")
    one = D(1)
    ok(1 - theta - D("0.009") > D("0.041"), "1-theta-0.009 > 0.041", f"{1-theta-D('0.009'):.6f}")
    ok(1 - theta - D("0.008") > D("0.042"), "1-theta-0.008 > 0.042", f"{1-theta-D('0.008'):.6f}")
    # 0.041 floor(n/400) >= 0.000102 n  <=  0.041(n/400-1) >= 0.000102 n  iff n >= 82000
    ok(D("0.041") / 400 - D("0.000102") > 0 and D("0.041") / (D("0.041") / 400 - D("0.000102")) <= 82000,
       "0.041 floor(n/400) >= 0.000102 n for n >= 82000")
    ok(D("0.042") / (D("0.042") / 200 - D("0.000205")) <= 8400, "0.042 floor(n/200) > 0.000205 n for n >= 8400")
    beta, beta2 = theta - D("0.000102"), theta - D("0.000205")
    ok(beta > D("0.949") and beta2 > D("0.949"), "beta, beta' > 0.949")
    # base case from TightBarrier (5), j=6
    ok(D("0.34") ** 6 / 16 < D("0.000097"), "0.34^6/16 < 0.000097", f"{D('0.34')**6/16:.8f}")
    for tag, e0, imax, frac, clock in (("(11)", D("0.000202"), 5, 400, 12), ("(13)", D("0.000305"), 4, 200, 11)):
        b = beta if tag == "(11)" else beta2
        a_target = alpha if tag == "(11)" else alpha2
        ok(abs(b + e0 - (theta + D("0.0001"))) < D(10) ** -40, f"{tag}: beta+e_0 = theta+0.0001")
        ok(D("0.7") * e0 < D(1) / (2 * frac) * D("0.99"), f"{tag}: delta=0.7 e_0 n <= s/2")
        ok(1 - D("0.7") * e0 >= 1 / D("1.01"), f"{tag}: width n-delta >= n/1.01")
        ok(1 - D("0.7") * D("0.949") < D("0.336"), f"{tag}: low-total factor 1-0.7*0.949 < 0.336")
        ok(D("0.489") * D("0.7") == D("0.3423"), f"{tag}: high-total factor 0.3423")
        ei = [e0 * D("0.35") ** i for i in range(imax + 1)]
        ok(D("0.35") - D("0.3423") > D("0.007"), f"{tag}: absorption slack 0.0077")
        # absorption: log2(1+8n) < 0.007 e_{imax-1} n at n = 2^40
        n = 2 ** 40
        ok(math.log2(1 + 8 * n) < 0.007 * float(ei[imax - 1]) * n, f"{tag}: log2(1+8n) < 0.007 e_(last) n at 2^40")
        ok(b + ei[imax] < a_target, f"{tag}: beta+e_final < target exponent", f"e_final={ei[imax]}")
        ok(D("1.01") ** imax < 2, f"{tag}: 1.01^{imax} < 2")
        ok(6 + imax * (1 + one / frac) < clock, f"{tag}: 6n+{imax}(n+n/{frac}) < {clock}n")
        # halving: 2^{0.7n} + 2^{b n + 0.978} <= 2^{a n} needs (a-b) n > ~1 (true for n >= n_0)
        ok(a_target - b > 0, f"{tag}: halving exponent gap a-b = {a_target-b}")
        ok((log2(3) - 1) * (1 + one / frac) < D("0.7") - D("0.05"), f"{tag}: (3/2)^(n+s) << 2^(0.7n-2)")
    ok(D("0.000305") * D("0.35") ** 4 == D("0.00000457690625"), "e_4' = 0.00000457690625 exactly")
    # fallback base case: audited Paper 2 Theorem 2, P_j(n) = (n/10)(4/9)^j
    j9 = D(4) / 9
    ok(j9 ** 9 / 10 < D("0.0001") and j9 ** 8 / 10 > D("0.0001"),
       "Paper 2 Thm 2 gives the base excess <1e-4 first at j=9",
       f"(4/9)^9/10={j9**9/10:.3e}")
    ok(9 + 5 * (1 + D(1) / 400) < 15 and 9 + 4 * (1 + D(1) / 200) < 14,
       "fallback clocks: 15n for (1), 14n for (13)")


def section_sixteen():
    print("\n== D. (16): x <= exp(-0.0129/tau) and log2 D_B/(2B) <= 2 tau e^{-0.0129/tau} ==")
    taus = [Fr(1, k) for k in (400, 401, 437, 500, 777, 1000, 2000, 5000, 10 ** 4, 10 ** 5)]
    taus += [Fr(24, 10000), Fr(173, 100000), Fr(1, 2499) * Fr(9, 10)]
    worst = D(0)
    for tau in taus:
        B = math.floor(Fr(975, 1000) / tau)
        tD = D(tau.numerator) / D(tau.denominator)
        c = D("2.25") * (B - 1) / 169
        x = (-c).exp()
        val = ln1p(digit_sum(c)) / LN2 / (2 * B)
        claim = 2 * tD * (-D("0.0129") / tD).exp()
        good = (B - 1) * tau >= Fr(97, 100) and x <= (-D("0.0129") / tD).exp() and x < D("0.006") \
            and 2 * B * tau > Fr(194, 100) and val <= claim
        worst = max(worst, val / claim)
        ok(good, f"(16) at tau={float(tau):.3e}, B={B}", f"ratio actual/claimed={val/claim:.3f}")
    w = 2 * D("0.001") * (-D("12.9")).exp()
    ok(w < D("5e-9"), "width at tau=1/1000 below 5e-9", f"{w:.5e}")
    ok(Fr(975, 1000) * Fr(64, 100) < Fr(625, 1000) and p - D(1) / 400 > D("0.624"),
       "B stops fit: 0.975*0.64=0.624 < p-1/400")


# ------------------------------------------------------------ integers
def centred(x, m):
    x %= m
    return x - m if 2 * x > m else x


def nu(h, i, j, N):
    """centred residue of h*2^{i-N} mod 3^j (N = n+s)."""
    m = 3 ** j
    return centred(h * pow(2, i - N, m), m)


def run_bits(x, t):
    bits, y = [], x
    for _ in range(t):
        b = y & 1
        bits.append(b)
        y = (3 * y + 1) >> 1 if b else y >> 1
    return bits, y


def section_records():
    print("\n== E1-E3. Actual translates: (1.x) phase product, (5.1) arc, Fejer step, tilt count ==")
    pf = float(p)
    thf, rhof = float(theta), float(rho)
    cases = phase_checks = arc_checks = fej_checks = tilt_checks = 0
    worst_fejer = 0.0
    t0 = time.time()
    for n, s in ((8, 2), (10, 3), (11, 3), (12, 4), (13, 2)):
        H, N = 2 ** s, n + s
        K = H // 4
        for start in (0, 1, 5000, 3 ** 40 + 7, 2 ** 70 - 3):
            cases += 1
            recs = defaultdict(list)
            for x in range(start, start + 2 ** n):
                bits, _ = run_bits(x, N)
                y = x
                for _ in range(n):
                    y = (3 * y + 1) >> 1 if y & 1 else y >> 1
                k = sum(bits[:n])
                c = 2 ** n * y - 3 ** k * x
                # affine identity, independent formula
                a, cc = 0, 0
                for i in range(n):
                    if bits[i]:
                        cc += 2 ** i * 3 ** (k - a - 1)
                        a += 1
                assert c == cc
                M = 3 ** k
                Z = Fr((c * pow(2, -N, M)) % M, M) if k else Fr(0)
                lab = (pow(3, -k, H) * (y % H)) % H
                diff = (Fr(x, 2 ** n) + Fr(c, 2 ** n * M) - lab) / H - Z
                arc_checks += 1
                if diff.denominator != 1:
                    ok(False, "translate identity", f"x={x}")
                rec = tuple(bits[i] + bits[i + 1] for i in range(0, n - 1, 2)) + ((bits[n - 1],) if n % 2 else ())
                recs[rec].append((Z, tuple(bits[n:N]), y % H))
            for rec, items in recs.items():
                mixed = sum(1 for v in rec[: n // 2] if v == 1)
                assert len(items) == 2 ** mixed
                # continuation word <-> residue mod H
                vmap = {}
                for _, v, yr in items:
                    assert vmap.setdefault(v, yr) == yr
                a_i, zs = 0, []
                for idx, cnt in enumerate(rec[: n // 2]):
                    if cnt == 1:
                        zs.append((2 * idx, a_i))
                    a_i += cnt
                C = []
                for h in range(H):
                    prod_cos = 1.0
                    for i, ai in zs:
                        prod_cos *= math.cos(math.pi * nu(h, i, ai + 1, N) / 3 ** (ai + 1))
                    direct = abs(sum(complex(math.cos(2 * math.pi * h * float(Z)),
                                             math.sin(2 * math.pi * h * float(Z))) for Z, _, _ in items)) / len(items)
                    phase_checks += 1
                    if abs(direct - prod_cos) > 1e-9 or prod_cos < -1e-12:
                        ok(False, "orientation product", f"n={n} s={s} rec={rec} h={h}")
                    C.append(prod_cos)
                counts = defaultdict(int)
                for _, v, _ in items:
                    counts[v] += 1
                maxP = max(counts.values()) / len(items)
                if K >= 1:
                    b1 = math.pi ** 2 / (4 * K) * (1 + 2 * sum(C[1:K]))
                    b2 = 32 / H * sum(C)
                    fej_checks += 1
                    worst_fejer = max(worst_fejer, maxP / b1)
                    if not (maxP <= b1 + 1e-12 and b1 <= b2 + 1e-12):
                        ok(False, "Fejer step", f"n={n} s={s} rec={rec}")
                recs[rec] = (maxP, sum(rec), len(items))
            # tilt count, first line of (10), with the true p
            outcomes = []
            for x in range(start, start + 2 ** n):
                bits, _ = run_bits(x, N)
                outcomes.append(sum(bits))
            for delta in (0.0, 0.5, 1.0, s / 2):
                high = sum(1 for w in outcomes if w >= pf * (N - delta))
                total = 0.0
                for rec, (maxP, k, size) in recs.items():
                    if k >= pf * n - s:
                        total += size * pf ** k * (1 - pf) ** (n - k) * maxP
                rhs = 2 ** (thf * n) * rhof ** (pf * (s - delta)) * (1 + 1 / rhof) ** s * total
                tilt_checks += 1
                if high > rhs * (1 + 1e-12):
                    ok(False, "tilt count (10)", f"n={n} s={s} delta={delta}")
    ok(True, f"orientation product |E(e(hZ)|R)| = prod cos(pi z_i): {phase_checks} (record,h) pairs")
    ok(True, f"translate identity (5.1) exact for {arc_checks} sources in {cases} translates")
    ok(True, f"Fejer chain maxP <= (pi^2/4K)(1+2 sum C_h) <= (32/H) sum C_h on {fej_checks} records",
       f"max ratio maxP/bound = {worst_fejer:.3f}")
    ok(True, f"tilt conversion in (10) on {tilt_checks} (translate, delta) cases")
    print(f"   E1-E3 time {time.time()-t0:.1f}s")


def quad14(z, q):
    """Return (sum z^2, RHS of (14)) exactly; z has m entries, q has m-1."""
    m = len(z)
    d = [4 * z[i] - q[i] * z[i + 1] for i in range(m - 1)]
    S = [i for i in range(m - 1) if d[i] != 0]
    Sset = set(S)
    rhs = Fr(0)
    for i in S:
        L = 1 if i - 1 in Sset else 0
        R = 1 if i + 1 in Sset else 0
        rhs += Fr(d[i] * d[i]) / (16 + q[i] ** 2 + 36 * L + 4 * q[i] * R)
    return sum(x * x for x in z), rhs, d


def section_digits_exact():
    print("\n== E4. Carry digits, (7) quadratic cost and (14) ==")
    rnd = random.Random(20261231)
    nd = n14 = 0
    for n, s in ((20, 3), (40, 7), (64, 10), (101, 12)):
        N = n + s
        for _ in range(300):
            u = 2 * rnd.randrange(0, n // 2 - 4)
            a_u = rnd.randrange(0, u + 1)
            m = rnd.randrange(2, min(8, (n - u) // 2) + 1)
            path = [rnd.choice((0, 1, 1, 2)) for _ in range(m)]
            h = rnd.randrange(0, 2 ** s)
            js = [a_u + 1]
            for cnt in path:
                js.append(js[-1] + cnt)
            nus = [nu(h, u + 2 * t, js[t], N) for t in range(m + 1)]
            z = [Fr(nus[t], 3 ** js[t]) for t in range(m)]
            ds = []
            for t in range(m - 1):
                num = 4 * nus[t] - nus[t + 1]
                assert num % 3 ** js[t] == 0
                d = num // 3 ** js[t]
                assert abs(d) <= 6 and Fr(d) == 4 * z[t] - 3 ** path[t] * z[t + 1]
                assert nus[t + 1] == 4 * nus[t] - 3 ** js[t] * d
                ds.append(d)
                nd += 1
            assert sum(d * d for d in ds) <= 169 * sum(x * x for x in z)
            lhs, rhs, _ = quad14(z, [3 ** c for c in path[:m - 1]])
            assert rhs <= lhs
            n14 += 1
    # (14) is linear algebra: test arbitrary rationals with forced zero digits
    for _ in range(4000):
        m = rnd.randrange(2, 12)
        q = [rnd.choice((1, 3, 9)) for _ in range(m - 1)]
        z = [Fr(rnd.randrange(-500, 501), rnd.randrange(1, 997))]
        for i in range(m - 1):
            if rnd.random() < 0.35:
                z.append(4 * z[-1] / q[i])
            else:
                z.append(Fr(rnd.randrange(-500, 501), rnd.randrange(1, 997)))
        lhs, rhs, _ = quad14(z, q)
        assert rhs <= lhs
        n14 += 1
    ok(True, f"{nd} digits integral, |d|<=6, recursion nu_(i+2)=4nu_i-3^j d_i; 169-bound holds")
    ok(True, f"(14) holds in {n14} exact tests (Collatz-generated and arbitrary rational z)")


def factor_primes(x):
    x, ps, f = abs(x), set(), 2
    while f * f <= x:
        while x % f == 0:
            ps.add(f)
            x //= f
        f += 1 if f == 2 else 2
    if x > 1:
        ps.add(x)
    return ps


def section_injection():
    print("\n== E5. Injection lemma algebra on actual small collisions ==")
    t0 = time.time()
    lists = collisions = nontriv = 0
    stronger = 0
    for n, s, L in ((16, 3, 4), (29, 4, 4), (24, 5, 5), (36, 6, 6), (48, 8, 7), (60, 9, 7)):
        N, H = n + s, 2 ** s
        need = math.ceil(0.64 * s)
        for u in (0, 2, 4, 6, 8, 12):
            starts = range(u + 1) if s <= 4 else sorted({0, u // 3, u // 2})
            for a_u in starts:
                for path in product((0, 1, 2), repeat=L):
                    if sum(path) < need:
                        continue
                    v = u + 2 * L
                    js = [a_u + 1]
                    for cnt in path:
                        js.append(js[-1] + cnt)
                    seen = defaultdict(list)
                    for h in range(H):
                        nus = [nu(h, u + 2 * t, js[t], N) for t in range(L + 1)]
                        digs = tuple((4 * nus[t] - nus[t + 1]) // 3 ** js[t] for t in range(L))
                        lists += 1
                        seen[digs].append((h, nus))
                    pairs = [(x1, x2) for cls in seen.values() for i1, x1 in enumerate(cls) for x2 in cls[:i1]]
                    for (h, nus), (h2, nus2) in pairs:
                        collisions += 1
                        g = h - h2
                        a = nus[0] - nus2[0]
                        M = N - u
                        assert nus[-1] - nus2[-1] == 2 ** (v - u) * a
                        U = 2 ** M * a
                        Vv = U - g
                        assert a != 0 and Vv % 3 ** js[-1] == 0
                        b = Vv // 3 ** js[-1]
                        assert b != 0 and U * Vv > 0 and abs(Vv) < 2 * abs(U) and abs(g) < abs(U)
                        assert Fr(abs(b)) < Fr(2 ** (M + 1) * 3 ** js[0], 3 ** js[-1])
                        r = math.gcd(abs(U), abs(Vv))
                        nontriv += r > 1
                        A, Bv, G = abs(U) // r, abs(Vv) // r, abs(g) // r
                        cstar = max(A, Bv)
                        assert min(A, Bv) + G == cstar and math.gcd(A, Bv) == 1
                        primes = {2, 3} | factor_primes(a) | factor_primes(b) | factor_primes(g)
                        prod_ = A * Bv * G
                        rad = 1
                        for q in primes:
                            if prod_ % q == 0:
                                rad *= q
                        assert rad * r <= 6 * abs(a * b * g)
                        stronger += rad * r * r <= 6 * abs(a * b * g)
                        # (5): rad / c_* <= 12 * 2^s * 3^{j_u - j_v}
                        assert rad * 3 ** (js[-1] - js[0]) <= 12 * 2 ** s * cstar
                        assert cstar <= 2 ** (M + 1) * 3 ** (u + 1)
    ok(collisions > 0, f"{lists} digit lists, {collisions} collisions below the onset; every proof step holds",
       f"{nontriv} with gcd r>1; rad<=6|abg|/r^2 in {stronger}/{collisions}")
    # section 10 example
    n, s, u = 400, 1, 2
    N = n + s
    pair = [(nu(h, u, 1, N), nu(h, u + 2, 2, N)) for h in (0, 1)]
    digs = [(4 * x - y) // 3 for x, y in pair]
    ok(pair == [(0, 0), (-1, -4)] and digs == [0, 0], "section 10 example: residues (0,0),(-1,-4), both carries 0")
    print(f"   E5 time {time.time()-t0:.1f}s")


def section_holder():
    print("\n== E8. (6) with real cosines on whole segments, B in {2,5,195,390} ==")
    pf = float(p)
    muf = 2 * pf * (1 - pf)
    checks = 0
    worst = -1e9
    for (n, s, u, a_u, m) in ((30, 5, 4, 1, 5), (50, 7, 10, 6, 5), (80, 9, 20, 13, 6)):
        N, H = n + s, 2 ** s
        for event in ("all", "gain>=4", "stop@end"):
            for h in range(H):
                mh = 0.0
                rhs = {B: 0.0 for B in (2, 5, 195, 390)}
                rhs2 = {B: 0.0 for B in (2, 5, 195, 390)}
                for word in product((0, 1), repeat=2 * m):
                    cnts = [word[2 * t] + word[2 * t + 1] for t in range(m)]
                    if event == "gain>=4" and sum(cnts) < 4:
                        continue
                    if event == "stop@end" and not (sum(cnts) >= 3 and sum(cnts[:-1]) < 3):
                        continue
                    pw, X, Rs, z2 = 1.0, 1.0, [], 0.0
                    a = a_u
                    for t in range(m):
                        z = nu(h, u + 2 * t, a + 1, N) / 3 ** (a + 1)
                        Ri = 1 - muf * (1 - math.cos(math.pi * z))
                        Rs.append(Ri)
                        z2 += z * z
                        if cnts[t] == 1:
                            X *= math.cos(math.pi * z)
                        a += cnts[t]
                    for b in word:
                        pw *= pf if b else 1 - pf
                    mh += pw * X
                    for B in rhs:
                        rhs[B] += pw * math.prod(Ri ** (B - 1) for Ri in Rs)
                        rhs2[B] += pw * math.exp(-2.25 * (B - 1) * z2)
                for B in rhs:
                    checks += 1
                    if mh <= 0:
                        continue
                    l0, l1, l2 = B * math.log(mh), math.log(rhs[B]), math.log(rhs2[B])
                    worst = max(worst, l0 - l1)
                    if not (l0 <= l1 + 1e-9 and l1 <= l2 + 1e-9):
                        ok(False, "(6)", f"n={n} h={h} B={B} {event}")
    ok(True, f"(6) chain m^B <= E[1_E prod R^(B-1)] <= E[1_E exp(-2.25(B-1)sum z^2)] in {checks} cases",
       f"max B log m - log RHS = {worst:.3f}")


def section_supports(J):
    print("\n== E9. Support sum behind (15), exact transfer DP ==")
    lim = {(0, 0): Fr(9, 1000), (0, 1): Fr(31, 1000), (1, 0): Fr(31, 1000), (1, 1): Fr(64, 1000)}
    Jb = lim[0, 0] + lim[0, 1] * lim[1, 0] / (1 - lim[1, 1])

    def total(Jv, m):
        # states (s_{i-1}, s_i); weight of site i settled when s_{i+1} chosen
        st = {(0, 0): Fr(1) if isinstance(Jv[0, 0], Fr) else 1.0}
        for i in range(1, m + 1):
            new = defaultdict(lambda: 0)
            for (a, b), wv in st.items():
                for c in (0, 1):
                    wt = wv * (Jv[a, c] if b else 1)
                    new[b, c] += wt
            st = new
        return sum(wv * (Jv[a, 0] if b else 1) for (a, b), wv in st.items())

    good = all(total(lim, m) <= (1 + Jb) ** m for m in range(1, 301))
    Jf = {k: float(v) for k, v in J.items()}
    Jtf = Jf[0, 0] + Jf[0, 1] * Jf[1, 0] / (1 - Jf[1, 1])
    good2 = all(total(Jf, m) <= (1 + Jtf) ** m * (1 + 1e-12) for m in range(1, 301))
    rate = float(total(lim, 300)) ** (1 / 300)
    ok(good and good2, "sum over supports <= (1+J)^m for m<=300 (bounds and exact J)",
       f"actual growth per site at m=300: {rate:.6f} vs 1+J={float(1+Jb):.6f}")


def section_rotation():
    print("\n== E10. Rotation lower bound in section 11 ==")
    allgood = True
    for t in range(2, 23):
        k = math.ceil(float(p) * t)
        while 3 ** k < 2 ** t:  # ensure k >= p t exactly
            k += 1
        while k > 0 and 3 ** (k - 1) >= 2 ** t:
            k -= 1
        good = 0
        for pos in __import__("itertools").combinations(range(t), k):
            ones = set(pos)
            a, fine = 0, True
            for i in range(1, t + 1):
                a += (i - 1) in ones
                if 3 ** a < 2 ** i:
                    fine = False
                    break
            good += fine
        allgood &= good * t >= math.comb(t, k)
    ok(allgood, "#{k=ceil(pt) words with 3^(a_i) >= 2^i at every prefix} >= C(t,k)/t for t<=22")


def section_affine():
    print("\n== E6. Affine bound used in sections 6 and halving ==")
    rnd = random.Random(7)
    for _ in range(3000):
        t = rnd.randrange(1, 120)
        x = rnd.randrange(0, 2 ** 200)
        bits, y = run_bits(x, t)
        w = sum(bits)
        c = 2 ** t * y - 3 ** w * x
        assert 0 <= c and Fr(c, 2 ** t) <= Fr(3 ** w, 2 ** w) - 1 < Fr(3 ** t, 2 ** t)
    worst = 0.0
    for n, s in ((12, 3), (14, 2), (13, 4)):
        for start in (0, 999, 2 ** 40 + 1):
            byw = defaultdict(list)
            for x in range(start, start + 2 ** n):
                bits, y = run_bits(x, n + s)
                byw[sum(bits)].append(y)
            for w, ys in byw.items():
                spread = max(ys) - min(ys) + 1
                bound = 2 ** (float(lam) * w - s) + 1.5 ** (n + s) + 2
                worst = max(worst, spread / bound)
                assert spread <= bound
    ok(True, "c/2^t <= (3/2)^w - 1 (3000 random words); image spread <= 2^(lam w - s)+(3/2)^(n+s)+2",
       f"max spread/bound {worst:.3f}")


def main():
    t0 = time.time()
    section_constants()
    J = section_digits()
    section_induction()
    section_sixteen()
    section_records()
    section_digits_exact()
    section_injection()
    section_affine()
    section_holder()
    section_supports(J)
    section_rotation()
    fails = [r for r in RESULTS if not r[1]]
    print(f"\n{len(RESULTS)} checks, {len(fails)} failures, {time.time()-t0:.1f}s total")


if __name__ == "__main__":
    main()
