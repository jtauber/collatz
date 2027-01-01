"""Exact finite and algebraic checks for sharp_lower.md.

Standard library only. Run with assertions enabled:
    python3 -I -B sharp_lower.py
"""
from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations, product
import math


def beta_and_G(word):
    """For word = (e_1, ..., e_N) with e_1 outermost, return (G_N, beta_N, D_N)."""
    D = 0
    beta = Fraction(0)
    for j, e in enumerate(word, 1):
        D += e
        beta += Fraction(3 ** (j - 1), 1 << D)
    return Fraction(3 ** len(word), 1 << D), beta, D


def check_composition_identity():
    """Verify F_{e_1} o ... o F_{e_N}(z) == G_N * z + beta_N."""
    checked = 0
    for length in range(1, 5):
        for word in product(range(1, 5), repeat=length):
            G, beta, _ = beta_and_G(word)
            for z in (Fraction(0), Fraction(1), Fraction(-5), Fraction(7, 5)):
                val = z
                for e in reversed(word):
                    val = (3 * val + 1) / Fraction(1 << e)
                assert val == G * z + beta
                checked += 1
    print(f"composition identity checks: {checked}")


def apply_L_exact(f):
    """Exact rational application of L to a function f constant mod M = len(f) = 3^r.

    Uses the exact shift identity:
        (Lf)(y/2) = ((Lf)(y) + 3 * 1_{y == 1 mod 3} * f((y-1)/3)) / 2
    around the single unit orbit y -> y/2 mod 3M of length 2M.
    """
    M_in = len(f)
    M = 3 * M_in
    inv2 = (M + 1) // 2
    Llen = 2 * M_in
    ys = []
    y = 1
    for _ in range(Llen):
        ys.append(y)
        y = (y * inv2) % M
    assert y == 1
    c = [3 * f[(yk - 1) // 3] if yk % 3 == 1 else Fraction(0) for yk in ys]
    # Exact cyclic fixed point: t_0 = (sum_{k=0}^{Llen-1} 2^k c_k) / (2^Llen - 1).
    num = sum((1 << k) * c[k] for k in range(Llen))
    t = num / ((1 << Llen) - 1)
    out = [Fraction(0)] * M
    for k in range(Llen):
        t = (t + c[k]) / 2
        out[ys[(k + 1) % Llen]] = t
    # Sanity check against the first step t_0.
    assert t == num / ((1 << Llen) - 1)
    return out


def check_unit_domination():
    """Verify 1_units >= (1/2) L(1) and L^m(1_units) >= (1/2) L^{m+1}(1) exactly."""
    L1 = apply_L_exact([Fraction(1)])
    assert L1 == [Fraction(0), Fraction(1), Fraction(2)]
    Lm_u = [Fraction(0), Fraction(1), Fraction(1)]
    Lm1_1 = L1
    cells = 0
    for m in range(1, 5):
        Lm_u = apply_L_exact(Lm_u)
        Lm1_1 = apply_L_exact(Lm1_1)
        assert len(Lm_u) == len(Lm1_1) == 3 ** (m + 1)
        for y in range(len(Lm_u)):
            assert Lm_u[y] >= Lm1_1[y] / 2
            if y % 3 == 0:
                assert Lm_u[y] == 0 and Lm1_1[y] == 0
            else:
                assert Lm_u[y] > 0
            cells += 1
    print(f"exact unit domination checks (m=1..4): {cells} cells")


def check_transitive_entry():
    """Verify z_{j+1} = 4*z_j + 1 hits every residue mod 3^{h_0} twice in 2*3^{h_0} steps."""
    total_pairs = 0
    for h0 in range(1, 5):
        M = 3 ** h0
        # Verify LTE period: 3^{h0+1} | (4^k - 1) iff 3^{h0} | k for 1 <= k <= 2*M.
        for k in range(1, 2 * M + 1):
            divides = (pow(4, k, 3 * M) == 1)
            assert divides == (k % M == 0)
        for y in range(1, 3 * M):
            if y % 3 == 0:
                continue
            e0 = 1 if (2 * y) % 3 == 1 else 2
            hits = {}
            z_prev = None
            for j in range(2 * M):
                ej = e0 + 2 * j
                num = (1 << ej) * y - 1
                assert num % 3 == 0
                zj = (num // 3) % M
                if z_prev is not None:
                    assert zj == (4 * z_prev + 1) % M
                z_prev = zj
                hits.setdefault(zj, []).append(ej)
            assert len(hits) == M
            for y0 in range(M):
                es = hits[y0]
                assert len(es) == 2 and es[0] < es[1] <= 4 * M
                total_pairs += 1
    print(f"transitive entry (h0=1..4): {total_pairs} (unit y, target y0) pairs")


def check_cycle_lemma_critical():
    """Verify Cycle Lemma at a = kappa = log_2(3) using exact integer 2^{s_i} <= 3^i."""
    rows = []
    for l in range(1, 13):
        # S = floor(l * log_2(3)) = bit_length(3^l) - 1.
        S = (3 ** l).bit_length() - 1
        assert (1 << S) <= 3 ** l < (1 << (S + 1))
        total = 0
        good = 0
        for cuts in combinations(range(1, S), l - 1):
            times = (0,) + cuts + (S,)
            w = [b - a for a, b in zip(times, times[1:])]
            total += 1
            s = 0
            ok = True
            for i, e in enumerate(w, 1):
                s += e
                if (1 << s) > (3 ** i):
                    ok = False
                    break
            if ok:
                good += 1
        assert good * l >= total
        rows.append((l, S, good, total))
    print("critical Cycle Lemma (l=1..12):")
    for l, S, good, total in rows:
        print(f"  l={l:2d} S={S:2d} good={good:4d} total={total:5d} l*good/total={l*good/total:.3f}")


def check_ordered_pair_inequality():
    """Verify p_i(x) >= sum_{w good} q_{i, w}(x) pointwise on Z/3^n Z (truncated e <= E)."""
    # Use truncated alphabet e in {1, ..., E} to check the exact combinatorial inclusion
    # of ordered pairs (w^(1), w^(2)) in p_i(x) = T^i G_{n-i}(x) for n=3,4 and l=2,3.
    E = 4
    checks = 0
    for n, l in [(3, 2), (3, 3), (4, 2), (4, 3)]:
        r = n - l
        M = 3 ** n
        # Precompute f_r(z mod 3^r) for truncated alphabet {1..E}
        Mr = 3 ** r
        f_r = [Fraction(0)] * Mr
        if r == 0:
            f_r[0] = Fraction(1)
        else:
            for w in product(range(1, E + 1), repeat=r):
                G, beta, D = beta_and_G(w)
                res = (beta.numerator * pow(beta.denominator, -1, Mr)) % Mr
                f_r[res] += G

        # Enumerate all length-n words in {1..E}^n grouped by cylinder mod 3^n
        words_by_x = [[] for _ in range(M)]
        for w in product(range(1, E + 1), repeat=n):
            G, beta, D = beta_and_G(w)
            res = (beta.numerator * pow(beta.denominator, -1, M)) % M
            words_by_x[res].append((w, G))

        # Good words of length l with e in {1..E} and exact 2^{s_i} <= 3^i, s_l = floor(l*log2(3))
        S = (3 ** l).bit_length() - 1
        good_words = []
        for w in product(range(1, E + 1), repeat=l):
            if sum(w) != S:
                continue
            s = 0
            ok = True
            for i, e in enumerate(w, 1):
                s += e
                if (1 << s) > (3 ** i):
                    ok = False
                    break
            if ok:
                good_words.append(w)
        assert good_words

        # For each x mod 3^n and each 0 <= i < l, compare full p_i(x) vs sum_{w good} q_{i, w}(x)
        # where q_{i, w}(x) uses the exact factored formula A_i * A_w * f_r(z) * sum_{v} A_v f_r(F_v^{-1} y_i).
        for x in range(M):
            wlist = words_by_x[x]
            for i in range(l):
                # Direct p_i(x) from ordered pairs agreeing on 0..i-1 and differing at i
                p_i = Fraction(0)
                for w1, G1 in wlist:
                    for w2, G2 in wlist:
                        if w1[:i] == w2[:i] and w1[i] != w2[i]:
                            p_i += G1 * G2
                # Factored sum over good w of length l
                q_sum = Fraction(0)
                for w in good_words:
                    Gw, bw, Dw = beta_and_G(w)
                    # Check x in I_w mod 3^l
                    Ml = 3 ** l
                    bw_mod = (bw.numerator * pow(bw.denominator, -1, Ml)) % Ml
                    if x % Ml != bw_mod:
                        continue
                    # Recover z = F_w^{-1}(x) mod 3^r
                    z = x
                    for e in w:
                        num = (z << e) - 1
                        assert num % 3 == 0
                        z = num // 3
                    z_mod = z % Mr if r > 0 else 0
                    # Recover y_i = F_{w[:i]}^{-1}(x) mod 3^{n-i}
                    yi = x
                    for e in w[:i]:
                        num = (yi << e) - 1
                        assert num % 3 == 0
                        yi = num // 3
                    Ai = Fraction(3 ** i, 1 << sum(w[:i]))
                    # Sum over v of length l - i in {1..E}^{l-i} with v[0] != w[i], y_i in I_v, F_v^{-1}(y_i) unit
                    v_sum = Fraction(0)
                    for v in product(range(1, E + 1), repeat=l - i):
                        if v[0] == w[i]:
                            continue
                        Gv, bv, Dv = beta_and_G(v)
                        u = yi
                        ok_v = True
                        for e in v:
                            num = (u << e) - 1
                            if num % 3 != 0:
                                ok_v = False
                                break
                            u = num // 3
                        if not ok_v:
                            continue
                        # Note: checking unit mod 3 requires x mod 3^{l+1}, which is known when r >= 1.
                        # When r == 0 (l == n), every integer u represents a cylinder of depth 0, so we
                        # still check the sub-sum over all v with v[0] != w[i] and y_i in I_v!
                        if r >= 1 and (u % 3 == 0):
                            continue
                        u_mod = u % Mr if r > 0 else 0
                        v_sum += Gv * f_r[u_mod]
                    q_sum += Ai * Gw * f_r[z_mod] * v_sum
                assert p_i >= q_sum
                checks += 1
    print(f"pointwise ordered-pair inequality checks (n=3,4; l=2,3): {checks} (x, i) pairs")


def check_constants():
    """Compute high-precision R = exp(H(kappa))/3 and guesses/bit = log(2)/(-log R)."""
    getcontext().prec = 50
    ln2 = Decimal(2).ln()
    ln3 = Decimal(3).ln()
    kappa = ln3 / ln2
    H = kappa * kappa.ln() - (kappa - 1) * (kappa - 1).ln()
    R = H.exp() / Decimal(3)
    gpb = ln2 / (-R.ln())
    # Verify exact identity -log(R) == (1 - H_2(1/kappa)) * log(3)
    p = Decimal(1) / kappa
    H2 = -(p * p.ln() + (1 - p) * (1 - p).ln()) / ln2
    lhs = -R.ln()
    rhs = (Decimal(1) - H2) * ln3
    assert abs(lhs - rhs) < Decimal("1e-45")
    # Also verify block-count ratio floor(n/(d+1)) / (n+1) >= 1/(2(d+1)) for all 1 <= d < n <= 200
    for d in range(1, 200):
        for n in range(d + 1, 201):
            assert (n // (d + 1)) * 2 * (d + 1) >= n + 1
    print(f"R = {str(R)[:22]}")
    print(f"guesses/bit = {str(gpb)[:18]}")


if __name__ == "__main__":
    assert __debug__, "Run without -O"
    check_composition_identity()
    check_unit_domination()
    check_transitive_entry()
    check_cycle_lemma_critical()
    check_ordered_pair_inequality()
    check_constants()
    print("PASS")
