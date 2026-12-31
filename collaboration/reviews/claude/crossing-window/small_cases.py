"""Independent exact small-case tests for CrossingWindow.md (sections 2-5).

Claude (review subagent), 31 December 2026. Shares no code with crossing_audit.py.
Run from this folder:  nice -n 10 python3 -B small_cases.py
Pure Python, exact integers and Fractions except where marked "float".
"""
import cmath
import math
import random
import time
from fractions import Fraction as Fr
from itertools import product
from decimal import Decimal, getcontext

T0 = time.time()
random.seed(20261231)
FAILS = []


def need(cond, label):
    if not cond:
        FAILS.append(label)
        raise AssertionError(label)


def egcd_inv(a, m):
    """Inverse of a modulo m by the extended Euclidean algorithm (no pow(.., -1, ..))."""
    r0, r1, s0, s1 = a % m, m, 1, 0
    while r1:
        qq = r0 // r1
        r0, r1 = r1, r0 - qq * r1
        s0, s1 = s1, s0 - qq * s1
    need(r0 == 1, "not invertible")
    return s0 % m


def v3(x):
    need(x != 0, "v3(0)")
    k = 0
    while x % 3 == 0:
        x //= 3
        k += 1
    return k


_cache = {}


def centred(h, N, i, j):
    """nu with nu * 2^(N-i) = h mod 3^j, |nu| < 3^j/2  (A_i = h 2^(i-N))."""
    key = (h, N, i, j)
    if key not in _cache:
        M = 3 ** j
        r = (h % M) * egcd_inv(pow(2, N - i, M), M) % M
        _cache[key] = r - M if 2 * r > M else r
    return _cache[key]


def precision(h, N, i, nu):
    """J_i = v3(A_i - nu_i) = v3(h - 2^(N-i) nu_i)."""
    return v3(h - (nu << (N - i)))


# ------------------------------------------------------------------ test A
def anchor_list():
    """Natural anchors (u = 10) plus constructed anchors with a large gap J_u - j_u."""
    out = []
    for N in (64, 96):
        for h in (1, 2, 3, 5, 9, 27, 81 * 7, 1001, 3 ** 7 * 11, 123457, 987654):
            for j0 in (1, 3, 6):
                out.append((N, h, j0, 10))
    # Constructed anchors: h = r + 3^J t with r = 2^(N-u) nu mod 3^J, so A_u = nu mod 3^J;
    # keep t with v3(h - 2^(N-u) nu) = J exactly, giving J_u = J and nu_u = nu.
    for N in (70, 101):
        u = 12
        for j0 in (2, 5):
            for gap in (4, 8, 12, 15):
                J = j0 + gap
                for nu in sorted({1, -1, 2, (3 ** j0 - 1) // 2, -((3 ** j0 - 1) // 2)}):
                    r = (nu << (N - u)) % 3 ** J
                    kept = 0
                    for t in range(0, 40):
                        h = r + 3 ** J * t
                        if not 0 < h < 1 << (N - u) or v3(h - (nu << (N - u))) != J:
                            continue
                        need(centred(h, N, u, j0) == nu and precision(h, N, u, nu) == J, "constructed anchor")
                        out.append((N, h, j0, u))
                        kept += 1
                        if kept == 2:
                            break
    return out


def test_crossings():
    """Sections 2.2-2.3 and Fact 1 on exhaustive pair-count continuations."""
    stats = dict(anchors=0, paths=0, crossings=0, comparisons=0, extra=0, extra_nonzero=0,
                 left=0, quiet=0, stretches_equal=0, stretches_other=0, carries=0, windows=0)


    P = 9
    conts = list(product((0, 1, 2), repeat=P))
    for N, h, j0, u in anchor_list():
        need(h < 1 << (N - u), "A_u < 1")
        nu_u = centred(h, N, u, j0)
        J = precision(h, N, u, nu_u)
        need(J >= j0, "J_u >= j_u")
        stats["anchors"] += 1
        recs = {}
        for c in conts:
            stats["paths"] += 1
            js = [j0]
            for x in c:
                js.append(js[-1] + x)
            times = [u + 2 * k for k in range(P + 1)]
            nus = [centred(h, N, times[k], js[k]) for k in range(P + 1)]
            carry = []
            for k in range(P):
                diff = 4 * nus[k] - nus[k + 1]
                need(diff % 3 ** js[k] == 0, "carry multiple")
                carry.append(diff != 0)
                if diff:
                    stats["carries"] += 1
                    z0 = Fr(abs(nus[k]), 3 ** js[k])
                    z1 = Fr(abs(nus[k + 1]), 3 ** js[k + 1])
                    need(4 * z0 + 9 * z1 >= 1, "carry: 1 <= 4z + 9z'")
            # sum z^2 over even times in [u, u+2P) >= (C - 1)/169
            zsq = sum(Fr(nus[k] ** 2, 9 ** js[k]) for k in range(P))
            need(169 * zsq >= sum(carry) - 1, "sum z^2 >= (C-1)/169")
            stats["windows"] += 1
            # Fact 1 / section 2.2: carry-free [v, w] gives j_w <= J_v, any v on the path
            for a in range(P + 1):
                Jv = precision(h, N, times[a], nus[a])
                for b in range(a + 1, P + 1):
                    if any(carry[a:b]):
                        break
                    need(js[b] <= Jv, "carry-free => j_w <= J_v")
                    need(nus[b] == nus[a] << (2 * (b - a)), "carry-free propagation")
                    stats["quiet"] += 1
            # crossing time relative to the anchor u
            tau = next((k for k in range(P + 1) if js[k] > J), None)
            for k in range(1, (tau if tau is not None else P + 1)):
                if nus[k] != nus[0] << (2 * k):
                    stats["left"] += 1
                    break
            # overshoot sub-lemma on carry-free stretches [v,w] ending before tau
            end = tau if tau is not None else P + 1
            for a in range(end):
                for b in range(a + 1, end):
                    if any(carry[a:b]):
                        break
                    prop_v = nus[0] << (2 * a)
                    prop_w = nus[0] << (2 * b)
                    if nus[a] == prop_v:
                        need(2 * abs(prop_w) < 3 ** js[b], "x_w = 0")
                        stats["stretches_equal"] += 1
                    else:
                        dlt = nus[a] - prop_v
                        need(dlt % 3 ** js[b] == 0, "3^{j_w} | nu_v - 2^{v-u} nu_u")
                        xv = max(0.0, math.log2(abs(prop_v)) - js[a] * math.log2(3)) if prop_v else 0.0
                        need(js[b] - js[a] <= xv + 1 + 1e-9, "j_w - j_v <= x_v + 1")  # float
                        stats["stretches_other"] += 1
            if tau is None:
                continue
            stats["crossings"] += 1
            need(js[tau] - J in (1, 2), "j_tau - J in {1,2}")
            for qk in range(P + 1 - tau):
                k = tau + qk
                num = nus[k] - (nus[0] << (2 * k))
                need(num % 3 ** J == 0, "w integer")
                w = num // 3 ** J
                need(w % 3 != 0, "w prime to 3")
                Jp = precision(h, N, times[k], nus[k])
                recs.setdefault(qk, set()).add((tau, w, Jp, js[k]))
        for qk, group in recs.items():
            g = sorted(group)
            for (t1, w1, a1, c1) in g:
                for (t2, w2, a2, c2) in g:
                    if t1 >= t2:
                        continue
                    D = 2 * (t2 - t1)
                    mod = 3 ** (min(a1, a2) - J)
                    need(((w1 << D) - w2) % mod == 0, "(3)")
                    stats["comparisons"] += 1
                    if min(a1, a2) > min(c1, c2):
                        stats["extra"] += 1
                        stats["extra_nonzero"] += ((w1 << D) - w2) != 0
    return stats


# ------------------------------------------------------------------ test B
def test_orientation_fourier():
    """Conditional Fourier coefficient of Z given a record has modulus prod cos(pi z_i);
    each 01 -> 10 move shifts hZ by nu_i/3^{j_i} mod 1 (exact)."""
    n, npairs = 12, 4
    count = flips = 0
    worst = 0.0
    for s in (1, 3):
        N = n + s
        for h in (1, 2, 3, 7, 40, 1000, 3 ** 5):
            for rec in product((0, 1, 2), repeat=npairs):
                for single in product((0, 1), repeat=n - 2 * npairs):
                    mixed = [i for i, c in enumerate(rec) if c == 1]
                    k = sum(rec) + sum(single)
                    M = 3 ** k
                    invN = egcd_inv(pow(2, N, M), M) if M > 1 else 0
                    zs = []
                    for orient in product((0, 1), repeat=len(mixed)):
                        bits = []
                        o = iter(orient)
                        for c in rec:
                            bits += [0, 0] if c == 0 else [1, 1] if c == 2 else ([1, 0] if next(o) == 0 else [0, 1])
                        bits += list(single)
                        cc, a = 0, 0
                        for i, b in enumerate(bits):
                            if b:
                                cc += (1 << i) * 3 ** (k - a - 1)
                                a += 1
                        zs.append(Fr(cc * invN % M, M) if M > 1 else Fr(0))
                    # exact shift check for each mixed pair (01 -> 10 flip of a single pair)
                    for idx, pi_ in enumerate(mixed):
                        a_i = sum(rec[:pi_])
                        nu = centred(h, N, 2 * pi_, a_i + 1)
                        base = 0
                        other = 1 << (len(mixed) - 1 - idx)
                        shift = (h * (zs[base | other] - zs[base])) % 1
                        need((shift - Fr(nu, 3 ** (a_i + 1))) % 1 == 0, "flip shift")
                        flips += 1
                    avg = sum(cmath.exp(2j * math.pi * float(h * z % 1)) for z in zs) / len(zs)
                    prod_cos = 1.0
                    for pi_ in mixed:
                        a_i = sum(rec[:pi_])
                        nu = centred(h, N, 2 * pi_, a_i + 1)
                        prod_cos *= math.cos(math.pi * abs(nu) / 3 ** (a_i + 1))
                    worst = max(worst, abs(abs(avg) - prod_cos))
                    count += 1
    need(worst < 1e-9, "Fourier modulus = prod cos")  # float
    return count, flips, worst


# ------------------------------------------------------------------ test C
def test_block_tilt():
    """E_P[prod_mixed cos(pi z_i) 1{C >= K}] <= exp(-8p(1-p)(K-1)/169), with the
    reweighting identity E_P[prod q 1] = E_Q[prod R 1] (float, exhaustive)."""
    p = math.log(2) / math.log(3)
    P = 10
    worst_ratio = 0.0
    cases = 0
    for (h, N, j0) in ((1, 80, 2), (5, 80, 4), (41, 90, 1), (3 ** 4 * 2, 90, 7), (99991, 100, 3)):
        u = 8
        mass_hi = {}
        tilt_hi = {}
        for c in product((0, 1, 2), repeat=P):
            js = [j0]
            for x in c:
                js.append(js[-1] + x)
            nus = [centred(h, N, u + 2 * k, js[k]) for k in range(P + 1)]
            z = [abs(nus[k]) / 3 ** js[k] for k in range(P + 1)]
            C = sum(4 * nus[k] != nus[k + 1] for k in range(P))
            pr = 1.0
            weight = 1.0
            qprob = 1.0
            Rprod = 1.0
            for k, x in enumerate(c):
                qk = math.cos(math.pi * z[k])
                base = [(1 - p) ** 2, 2 * p * (1 - p), p * p][x]
                pr *= base
                Rk = 1 - 2 * p * (1 - p) * (1 - qk)
                Rprod *= Rk
                if x == 1:
                    weight *= qk
                    qprob *= base * qk / Rk
                else:
                    qprob *= base / Rk
            for K in range(1, P + 1):
                if C >= K:
                    mass_hi[K] = mass_hi.get(K, 0.0) + pr * weight
                    tilt_hi[K] = tilt_hi.get(K, 0.0) + qprob * Rprod
        for K, v in mass_hi.items():
            need(abs(v - tilt_hi[K]) < 1e-12, "P/Q identity")
            bound = math.exp(-8 * p * (1 - p) * (K - 1) / 169)
            need(v <= bound, "block tilt bound")
            worst_ratio = max(worst_ratio, v / bound)
            cases += 1
    return cases, worst_ratio


# ------------------------------------------------------------------ test D
def test_label_sums():
    """Section 5.1: lattice sums with exact binomial label counts (float, s <= 400)."""
    p = math.log(2) / math.log(3)
    rho = (1 - p) / p
    worst_disc = worst_main = worst_cut = worst_term = 0.0
    for s in list(range(1, 81)) + list(range(96, 401, 16)):
        dl = s / 32
        cut = p * (s - dl)
        binom = [math.comb(s, b) for b in range(s + 1)]
        tail = [0] * (s + 2)
        for b in range(s, -1, -1):
            tail[b] = tail[b + 1] + binom[b]
        for f in (0.0, 0.13, 0.5, 0.77, 0.999):
            # d runs over f + Z; |A(d)| = #{b >= cut - d}
            dmin = math.floor(cut - s - 2) + f
            disc = 0.0
            biggest = 0.0
            d = dmin
            while d < cut + 400:
                bmin = max(0, math.ceil(cut - d - 1e-12))
                size = tail[bmin] if bmin <= s else 0
                term = rho ** d * math.sqrt(size)
                disc += term
                biggest = max(biggest, term)
                d += 1
            bound_term = rho ** cut * (1 + rho ** -2) ** (s / 2)
            worst_term = max(worst_term, biggest / bound_term)
            worst_disc = max(worst_disc, disc / ((s + 4) * math.exp(0.38 * s)))
            # main term: sum_d (1+|d+p delta|) rho^d P_unif(b >= cut - d)
            main = 0.0
            d = dmin
            while d < cut + 400:
                bmin = max(0, math.ceil(cut - d - 1e-12))
                frac = tail[bmin] / 2 ** s if bmin <= s else 0.0
                main += (1 + abs(d + p * dl)) * rho ** d * frac
                d += 1
            rhs = 16 * (1 + s) * rho ** cut * ((1 + 1 / rho) / 2) ** s
            worst_main = max(worst_main, main / rhs)
            # one cutoff at a time: sum_{d >= c} (1+|d+p delta|) rho^d <= 16(1+s) rho^c
            for b in range(0, s + 1, max(1, s // 8)):
                c0 = cut - b
                d = math.ceil(c0 - f - 1e-12) + f
                tot = 0.0
                while d < c0 + 400:
                    tot += (1 + abs(d + p * dl)) * rho ** d
                    d += 1
                worst_cut = max(worst_cut, tot / (16 * (1 + s) * rho ** c0))
    need(worst_disc <= 1 and worst_main <= 1 and worst_cut <= 1 and worst_term <= 1 + 1e-12, "label sums")
    return worst_term, worst_disc, worst_main, worst_cut


# ------------------------------------------------------------------ test E
def test_low_totals():
    """Section 5.2 width sum: sum_w F(l_w) <= 24 F(n) 2^{-theta delta} (Decimal, 40 digits)."""
    getcontext().prec = 40
    ln2, ln3 = Decimal(2).ln(), Decimal(3).ln()
    p = ln2 / ln3
    lam = ln3 / ln2
    theta = -(p * p.ln() + (1 - p) * (1 - p).ln()) / ln2
    worst = Decimal(0)
    rows = 0
    for n in (6500, 10 ** 4, 10 ** 5, 10 ** 6):
        for s in sorted({64, 96, 200, n // 100 - 1}):
            if not 64 <= s < n // 100:
                continue
            dl = Decimal(s) / 32
            wlo = int((p * n - p * dl - 8).to_integral_value(rounding="ROUND_FLOOR")) + 1
            whi = p * (n + s - dl)
            total = Decimal(0)
            w = wlo
            while w < whi:
                ell = int((lam * w - s + 1).to_integral_value(rounding="ROUND_CEILING"))
                need(lam * w - s > Decimal("0.9") * n and ell <= n, "width range")
                total += (2 ** (theta * (ell - n))) * ((Decimal(1 + n) / (1 + ell)) ** Decimal("1.5"))
                w += 1
            ratio = total / (24 * 2 ** (-theta * dl))
            worst = max(worst, ratio)
            rows += 1
    need(worst <= 1, "low-total sum")
    return rows, worst


# ------------------------------------------------------------------ test F
def test_valuations():
    """LTE identity, the dependent case of (1), and small empirical valuations."""
    for e in range(1, 3001):
        need(v3(4 ** e - 1) == 1 + v3(e), "LTE")
        need(v3(2 ** e - 1) + v3(2 ** e + 1) == v3(4 ** e - 1), "split")
    worst = {}
    for m in (1, 2, 3):
        lim = 3 ** m
        vals = [x for x in range(-lim, lim + 1) if x]
        for d in range(1, 41):
            for a in vals:
                for b in vals:
                    if (a << d) == b:
                        continue
                    v = v3((a << d) - b)
                    worst[m] = max(worst.get(m, 0), v)
                    # dependent case b/a = +-2^r after removing the common power of 3
                    e = min(v3(a), v3(b))
                    a1, b1 = a // 3 ** e, b // 3 ** e
                    if v3(a) == v3(b):
                        for sign in (1, -1):
                            for r in range(-6, 7):
                                if (r >= 0 and sign * (a1 << r) == b1) or (r < 0 and sign * a1 == b1 << -r):
                                    bound = e + (0 if d == r else 1 + v3(abs(d - r)))
                                    need(v <= bound, "dependent case")
                                    if d == r:
                                        need(sign == -1 and v == e, "d = r gives the minus sign")
    return worst


# ------------------------------------------------------------------ test G
def test_fourier_blocks():
    """Block orthogonality and the harmonic bound used in (8)-(9)."""
    worst = 0.0
    for s in range(1, 7):
        H = 2 ** s
        for _ in range(40):
            A = random.sample(range(H), random.randint(1, H))
            S = [abs(sum(cmath.exp(2j * math.pi * h * g / H) for g in A)) for h in range(1, 3 * H + 1)]
            for m in range(3):
                worst = max(worst, sum(S[m * H:(m + 1) * H]) / (H * math.sqrt(len(A))))
        for R in (2, 3, 5, 10):
            tot = sum(min(2 / H, 1 / h) for h in range(1, 2 * H * R * R - 1))
            need(tot <= 3 + math.log(2 * R * R), "harmonic bound")
    need(worst <= 1 + 1e-9, "block orthogonality")
    return worst


def test_atom():
    """Paper 2 section 3.1 atom bound used in Fact 2 (float, lgamma)."""
    p = math.log(2) / math.log(3)
    worst = 0.0
    for l in range(0, 4001):
        k = math.floor((l + 1) * p)
        best = 0.0
        for kk in (k - 1, k, k + 1):
            if 0 <= kk <= l:
                lp = math.lgamma(l + 1) - math.lgamma(kk + 1) - math.lgamma(l - kk + 1) + kk * math.log(p) + (l - kk) * math.log(1 - p)
                best = max(best, math.exp(lp))
        worst = max(worst, best * math.sqrt(1 + l) / 2)
    need(worst <= 1, "atom")
    return worst


if __name__ == "__main__":
    for name, fn in (("A crossings, (3), overshoot pieces, carries", test_crossings),
                     ("B orientation flips and Fourier modulus", test_orientation_fourier),
                     ("C block tilt for one outer block", test_block_tilt),
                     ("D section 5.1 label and lattice sums", test_label_sums),
                     ("E section 5.2 low-total width sum", test_low_totals),
                     ("F valuations: LTE, dependent case, small maxima", test_valuations),
                     ("G block orthogonality and harmonic bound", test_fourier_blocks),
                     ("H binomial atom", test_atom)):
        t = time.time()
        out = fn()
        print(f"{name}: {out}  [{time.time() - t:.1f} s]", flush=True)
    print(f"total {time.time() - T0:.1f} s;", "ALL PASSED" if not FAILS else FAILS)
