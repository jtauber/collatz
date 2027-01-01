#!/usr/bin/env python3
"""Claude's independent checks of the constants, tail bounds and list lemmas
in two-scale.md.  Shares no code with Astra's verify_exits.py.

B1  constants: theta, delta, tilt, gamma, eta, and the coefficient 4.015 in §4;
B2  the §2 tail: P_k = sum_{s < alpha k} C(s-1,k-1) 2^-s <= 3^(-delta k)
    exactly in rational arithmetic (logs of exact big integers), k <= 700,
    and the resulting sum over k <= n against 3^(theta n);
B3  (3) for the ENLARGED eligible set: exact survival counts, a brute-force
    comparison of shell counts for m <= 21, p_j <= 2^(-delta j) for j <= 1200,
    and the constants in #(K cap [1,Z]) << Z^theta, sum_{x>Z} 1/x << Z^-delta;
B4  list lemmas used in §1 and §3, by exhaustive small and random exact tests;
B5  §4: S(u)+1 <= (3/2)(u+1), and the odd-step lower bound from a to its exit;
B6  §4: the choice of Z gives the exponents delta/(1+delta) and delta/40;
B7  §5: the clock bookkeeping with the condition on H.

Run from the repository root:
  python3 -I -B collaboration/reviews/claude/two-scale/ts_bounds.py
"""
from fractions import Fraction as Fr
from itertools import zip_longest
from math import comb, log2, log, sqrt, ceil, floor
import random

ALPHA = log2(3)
P1 = 1 / ALPHA


def H2(p):
    return -p * log2(p) - (1 - p) * log2(1 - p)


THETA = H2(P1)
DELTA = 1 - THETA


def lg(fr):
    """log2 of a positive Fraction, accurate for huge numerators/denominators."""
    a, b = fr.numerator, fr.denominator
    sa, sb = max(0, a.bit_length() - 60), max(0, b.bit_length() - 60)
    return log2(a >> sa) + sa - log2(b >> sb) - sb


def B1():
    mu = 2 - ALPHA
    gamma = 1 / mu + 1 / (ALPHA - 1)
    eta = 2 / mu + 1 / (ALPHA - 1)
    tilt = P1 / (1 - P1)
    coef = gamma * 39 / 40
    print(f"B1 alpha={ALPHA:.12f} theta={THETA:.12f} delta={DELTA:.12f}")
    print(f"   tilt (1/alpha)/(1-1/alpha) = {tilt:.6f} = 1/(alpha-1) = {1/(ALPHA-1):.6f} > 1")
    print(f"   gamma = 1/log2(4/3)+1/log2(3/2) = {gamma:.8f}, eta = {eta:.8f}")
    print(f"   gamma*39/40 = {coef:.6f} (> 4.015: {coef > 4.015})")
    assert tilt > 1 and coef > 4.015 and abs(tilt - 1 / (ALPHA - 1)) < 1e-12
    # Markov value at the tilt equals 2^(-alpha*delta) per unit of k
    z = tilt
    val = ALPHA * log2((1 + z) / 2) - log2(z)
    assert abs(val + ALPHA * DELTA) < 1e-12
    print(f"   Markov exponent at the tilt: {val:.12f} = -alpha*delta = {-ALPHA*DELTA:.12f}")
    return gamma, eta


def B2():
    worst = None
    wk = None
    rows = []
    for k in range(1, 701):
        smax = k
        while 2 ** (smax + 1) < 3 ** k:
            smax += 1
        # s < alpha k  <=>  2^s < 3^k; smax = floor(alpha k)
        assert 2 ** smax < 3 ** k <= 2 ** (smax + 1)
        P = sum((Fr(comb(s - 1, k - 1), 2 ** s) for s in range(k, smax + 1)), Fr(0))
        margin = -ALPHA * DELTA * k - lg(P)    # log2(3^(-delta k) / P_k)
        assert margin > 0, k
        if worst is None or margin < worst:
            worst, wk = margin, k
        if k in (1, 2, 5, 10, 50, 100, 300, 700):
            rows.append((k, margin, margin - 0.5 * log2(k)))
    print("B2 P_k <= 3^(-delta k) for every k <= 700 (exact sums).")
    print("   k   log2(bound/P_k)   minus (1/2)log2 k")
    for k, m, r in rows:
        print(f"   {k:3d}  {m:12.6f}   {r:10.6f}")
    print(f"   smallest margin {worst:.6f} (at k={wk})")
    # the full double sum against 3^(theta n)
    for n in (5, 10, 20, 40):
        s = 0.0
        for k in range(1, n + 1):
            smax = floor(ALPHA * k)
            s += sum(comb(t - 1, k - 1) * 3.0 ** k / 2.0 ** t for t in range(k, smax + 1))
        print(f"   n={n:2d}: sum_k sum_s 3^k 2^-s C = {s:.4e},  3^(theta n) = {3 ** (THETA * n):.4e}, "
              f"ratio {s / 3 ** (THETA * n):.4f}")


def survival_counts(J):
    """c[j] = # binary words of length j with 3^(ones in prefix i) > 2^i, i=1..j."""
    c = [1]
    row = {0: 1}
    for i in range(1, J + 1):
        new = {}
        for k, v in row.items():
            for kk in (k, k + 1):
                if 3 ** kk > 2 ** i:
                    new[kk] = new.get(kk, 0) + v
        row = new
        c.append(sum(row.values()))
    return c


def in_K_enlarged(x):
    steps = max(0, x.bit_length() - 2)
    k, z = 0, x
    for j in range(1, steps + 1):
        if z % 2:
            z = (3 * z + 1) // 2
            k += 1
        else:
            z //= 2
        if not 3 ** k > 2 ** j:
            return False
    return True


def B3():
    J = 1200
    c = survival_counts(J)
    # brute-force shells
    for m in range(2, 22):
        lo, hi = 2 ** m, 2 ** (m + 1)
        cnt = sum(1 for x in range(lo + 1, hi, 2) if in_K_enlarged(x))
        assert cnt == 2 * c[m - 1], (m, cnt, c[m - 1])
    print("B3 odd members of the enlarged K in [2^m,2^(m+1)) = 2 c_(m-1) for 2 <= m <= 21 (brute force)")
    # exact check p_j <= 2^(-delta j) using lg on exact fractions
    mins = None
    for j in range(1, J + 1):
        m_ = -DELTA * j - lg(Fr(c[j], 2 ** j))
        assert m_ > 0, j
        mins = m_ if mins is None else min(mins, m_)
    print(f"   p_j <= 2^(-delta j) for 1 <= j <= {J}; smallest log2 margin {mins:.6f}")
    # constants in (3): Z = 2^m
    cum = 1  # x = 1
    rmax_count = 0.0
    shell = [1] + [0] * (J + 1)   # shell[m] = # odd K in [2^m, 2^(m+1))
    shell[1] = 1                  # x = 3
    for m in range(2, J + 1):
        shell[m] = 2 * c[m - 1]
    for m in range(1, J):
        cum += shell[m]
        rmax_count = max(rmax_count, 2 ** (lg(Fr(cum)) - THETA * (m + 1)))
    # tail sum_{x >= 2^m} 1/x <= sum_{m' >= m} shell[m']/2^m'
    dens = [2 ** lg(Fr(shell[mm], 2 ** mm)) for mm in range(J)]
    rmax_tail = 0.0
    for m in range(1, 900):
        t = sum(dens[m:J])
        # geometric remainder beyond J is below 2^(-delta J)/(1-2^-delta) * 2
        t += 2 * 2 ** (-DELTA * (J - 1)) / (1 - 2 ** (-DELTA))
        rmax_tail = max(rmax_tail, t * 2 ** (DELTA * m))
    print(f"   #(K cap [1,2^(m+1))) <= {rmax_count:.3f} * 2^(theta (m+1)) for m < {J}")
    print(f"   sum_(x in K, x >= 2^m) 1/x <= {rmax_tail:.3f} * 2^(-delta m) for m < 900")


def l1(p, q):
    return sum((abs(a - b) for a, b in zip_longest(p, q, fillvalue=Fr(0))), Fr(0))


def P(w):
    out = []
    for t in w:
        out += [t / 2, t / 2]
    return out


def dec(w):
    return sorted(w, reverse=True)


def rand_list(rng, n, den=97):
    return [Fr(rng.randint(0, den), den) for _ in range(n)]


def B4():
    rng = random.Random(20270101)
    trials = 0
    for _ in range(4000):
        n = rng.randint(0, 9)
        lam = dec(rand_list(rng, n))
        lam = [t for t in lam if t > 0]
        val = l1(lam, P(lam))
        lam1 = lam[0] if lam else Fr(0)
        assert val >= lam1
        # signed sum zero and first coordinate lam1/2
        if lam:
            assert lam[0] - P(lam)[0] == lam1 / 2
        # sorting contracts l1
        p, q = rand_list(rng, n), rand_list(rng, n)
        assert l1(dec(p), dec(q)) <= l1(p, q)
        # sorted union identity
        a, d = rand_list(rng, n), rand_list(rng, n)
        e = [max(x, y) for x, y in zip(a, d)]
        assert l1(dec(e), dec(a + d)) == sum((min(x, y) for x, y in zip(a, d)), Fr(0))
        # removing a sub-multiset B costs exactly sum B
        A, B = rand_list(rng, n), rand_list(rng, rng.randint(0, 5))
        assert l1(dec(A + B), dec(A)) == sum(B, Fr(0))
        # shift of a decreasing list by J zeros
        J = rng.randint(0, 5)
        aa = dec(A)
        assert l1(aa, [Fr(0)] * J + aa) == 2 * sum(aa[:J], Fr(0)) <= 2 * J * (max(aa) if aa else 0)
        # alignment used for (1): first J large entries, J zeros, then short list
        big = dec([Fr(rng.randint(60, 100), 97) for _ in range(J)])
        big2 = dec([Fr(rng.randint(60, 100), 97) for _ in range(J)])
        sh = dec([Fr(rng.randint(0, 20), 97) for _ in range(rng.randint(0, 6))])
        sh2 = dec([Fr(rng.randint(0, 40), 97) for _ in range(rng.randint(0, 6))])
        left = dec(big + sh)            # 2Y side, sorted union after truncation
        right = P(dec(big2 + sh2))      # split Y side
        if not big or min(big) > (max(sh) if sh else 0):
            shifted = big + [Fr(0)] * J + sh
            assert l1(shifted, right) == l1(big + [Fr(0)] * J, P(big2)) + l1(sh, P(sh2))
            assert l1(left, shifted) == 2 * sum(sh[:J], Fr(0))
        trials += 1
    print(f"B4 list lemmas (||lam-P lam|| >= lam_1, sorting contraction, sorted union,"
          f" truncation, shift, alignment): {trials} exact random trials pass")


def S(x):
    t = 3 * x + 1
    v = 0
    while t % 2 == 0:
        t //= 2
        v += 1
    return t, v


def B5():
    for u in range(1, 2 * 10 ** 5, 2):
        assert 2 * (S(u)[0] + 1) <= 3 * (u + 1)
        assert S(u)[0] % 3 != 0 and S(u)[0] <= 2 * u
    cnt = 0
    for Y in (2 ** 12, 2 ** 15, 3 ** 10, 2 ** 18):
        for a in range(1, 4000, 2):
            z, k, seen = a, 0, set()
            while z <= Y and z not in seen:
                seen.add(z)
                z, _ = S(z)
                k += 1
            if z > Y:
                assert k >= log((Y + 1) / (a + 1)) / log(1.5) - 1e-9, (Y, a, k)
                cnt += 1
    print(f"B5 S(u)+1 <= (3/2)(u+1), S(u) a unit mod 3, S(u) <= 2u for odd u < 2e5;"
          f" odd steps from a to its exit >= log_(3/2)((Y+1)/(a+1)) in {cnt} cases")


def B6():
    for num in range(1, 50):
        d = Fr(num, 100)
        th = 1 - d
        # Z = q^(-1/(1+d)): exponent of q in Z^(th/2) q^(1/2) and in Z^(-d)
        e1 = -th / (2 * (1 + d)) + Fr(1, 2)
        e2 = d / (1 + d)
        assert e1 == e2
        # Z = Y^(1/40) branch with q <= Y^(-(1+d)/40): exponent of Y
        e3 = th / 80 - (1 + d) / 80
        assert e3 == -d / 40
    print("B6 Z = q^(-1/(1+delta)) gives q^(delta/(1+delta)) in both terms; the Y^(1/40) "
          "branch gives Y^(-delta/40) (exact for 49 rational delta)")


def B7(gamma, eta):
    mu = 2 - ALPHA
    # alpha*n + l with n >= l/mu + H sqrt(l)  equals  2l/mu + alpha H sqrt l + alpha*(slack)
    assert abs(ALPHA / mu + 1 - 2 / mu) < 1e-12
    worst_onset = 0
    for T in (0, 0.5, 2, 5):
        for R in (0.1, 1, 3):
            H = max(T + gamma * R, (T + eta * R) / ALPHA) + 0.05
            C = 20.0   # generous stand-in for every O(1) and O_H(1)
            onset = None
            for e in range(2, 400):
                L = 1.25 ** e
                l = L - R * sqrt(L) - C
                if l <= 1:
                    continue
                out = (L - R * sqrt(L) - C) / (ALPHA - 1)
                k_low = l / mu + H * sqrt(l) + out
                s_low = 2 * l / mu + ALPHA * H * sqrt(l) - C + out
                ok = k_low >= gamma * L + T * sqrt(L) and s_low >= eta * L + T * sqrt(L)
                if ok and onset is None:
                    onset = L
                if not ok:
                    onset = None
            assert onset is not None
            worst_onset = max(worst_onset, onset)
            # and with H just BELOW the threshold the inequality fails for large L
            Hb = max(T + gamma * R, (T + eta * R) / ALPHA) - 0.05
            L = 1e12
            l = L - R * sqrt(L) - C
            out = (L - R * sqrt(L) - C) / (ALPHA - 1)
            kb = l / mu + Hb * sqrt(l) + out >= gamma * L + T * sqrt(L)
            sb = 2 * l / mu + ALPHA * Hb * sqrt(l) - C + out >= eta * L + T * sqrt(L)
            assert not (kb and sb)
    print(f"B7 with H > max(T+gamma R,(T+eta R)/alpha) both clocks in (7) hold for all large L "
          f"(grid of T,R with O(1)=20; largest onset L={worst_onset:.3g});"
          f" with H slightly below, one of them fails")


def main():
    print("python3 -I -B collaboration/reviews/claude/two-scale/ts_bounds.py")
    gamma, eta = B1()
    B2()
    B3()
    B4()
    B5()
    B6()
    B7(gamma, eta)
    for x in range(1, 1 << 12, 2):
        v = S(x)[1]
        assert (v == 4) == (x % 32 == 5) and (v == 6) == (x % 128 == 21)
    print("B8 v_2(3x+1)=4 iff x=5 mod 32, =6 iff x=21 mod 128 (all odd x < 4096)")
    print("All checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    main()
