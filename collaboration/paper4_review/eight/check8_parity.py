"""Claude's independent check of eight.md §2 and §5 (31 Dec 2026). Integers only, except
fractional parts of gamma*a, which use 60-digit Decimal arithmetic.

  P1  my own DP for P_{m,a} mod 2 (positive words, length m, a ones) against brute-force
      enumeration of all words of length <= 20;
  P2  DG = E coefficientwise for a + b <= 3000, and the logarithmic-derivative identity
      X/D = dG/G + dE/E as truncated power series over F_2 (total degree <= 60), with dG/G
      supported at positive heights and dE/E at negative heights;
  P3  the indices i <= IMAX satisfying (1): P_{f_i,i} odd and 0 < x_i < delta = 2 - 3 beta;
      each gives a tied date n = f_i + 2 with k = i + 2 = c_n;
  P4  the Proposition of §5: for every N in [38000, IMAX] whose next qualifying index is
      known, that index is <= 2 lambda R_N + 512; plus the 3^9-point cover with gap 160;
  P5  sanity for the binary-tail witnesses: s <= 400 with 1 - beta < {2^s beta} < 3 - 4 beta
      give (a - 1) & b = 0 and 0 < beta a - b < delta for a = 2^s + 1.
Usage: python3 -B check8_parity.py [IMAX]
"""
import sys
from decimal import Decimal, getcontext
from itertools import product

getcontext().prec = 60
GAMMA = Decimal(3).ln() / Decimal(2).ln()
BETA = GAMMA - 1
DELTA = 2 - 3 * BETA


def barrier(t):
    """Least A with 3^A >= 2^t."""
    A, p = 0, 1
    while p < (1 << t):
        p *= 3
        A += 1
    return A


def positive_counts_mod2(mmax):
    """rows[m] = int bitset over a of P_{m,a} mod 2, for m <= mmax."""
    rows = [1]
    cur, A, p3 = 1, 0, 1
    for t in range(1, mmax + 1):
        cur = cur ^ (cur << 1)
        while p3 < (1 << t):
            p3 *= 3
            A += 1
        cur &= ~((1 << A) - 1)
        rows.append(cur)
    return rows


def p1():
    rows = positive_counts_mod2(20)
    for m in range(0, 21):
        cnt = [0] * (m + 1)
        for word in product((0, 1), repeat=m):
            A, ok = 0, True
            for t, b in enumerate(word, 1):
                A += b
                if 3 ** A < 2 ** t:
                    ok = False
                    break
            if ok:
                cnt[A] += 1
        assert all(((rows[m] >> a) & 1) == cnt[a] % 2 for a in range(m + 1)), m
    print("P1 ok: DP parities match brute force for every length <= 20")


def p2():
    T = 3000
    rows = positive_counts_mod2(T)
    P = lambda length, a: (rows[length] >> a) & 1 if 0 <= a <= length else 0
    # f_a = floor(gamma a): the largest length L with 3^a >= 2^L.
    f = [(3 ** a).bit_length() - 1 for a in range(T + 1)]
    floor_beta = [f[a] - a for a in range(T + 1)]
    for a in range(T + 1):
        for b in range(T + 1 - a):
            lhs = P(a + b, a) ^ (P(a + b - 1, a - 1) if a + b >= 1 else 0) ^ (P(a + b - 1, a) if a + b >= 1 else 0)
            if (a, b) == (0, 0):
                lhs = 1
            rhs = 1 if (a, b) == (0, 0) else (P(f[a], a) if b == floor_beta[a] + 1 else 0)
            assert lhs == rhs, ("DG=E", a, b)
    # Truncated series over F_2 as sets of exponent pairs, total degree <= S.
    S = 60
    G = {(a, b) for a in range(S + 1) for b in range(S + 1 - a) if P(a + b, a)}
    E = {(0, 0)} | {(a, floor_beta[a] + 1) for a in range(S + 1)
                    if a + floor_beta[a] + 1 <= S and P(f[a], a)}
    def mul(A, B):
        out = set()
        for (a1, b1) in A:
            for (a2, b2) in B:
                if a1 + a2 + b1 + b2 <= S:
                    out ^= {(a1 + a2, b1 + b2)}
        return out
    def inv(A):
        assert (0, 0) in A
        H = {(0, 0)}
        others = [m for m in A if m != (0, 0)]
        for deg in range(1, S + 1):
            for a in range(deg + 1):
                b = deg - a
                c = 0
                for (a1, b1) in others:
                    if (a - a1, b - b1) in H:
                        c ^= 1
                if c:
                    H.add((a, b))
        return H
    D = {(0, 0), (1, 0), (0, 1)}
    assert mul(D, G) == E, "DG=E as series"
    dG = {(a, b) for (a, b) in G if a % 2}
    dE = {(a, b) for (a, b) in E if a % 2}
    gG, gE = mul(dG, inv(G)), mul(dE, inv(E))
    XoverD = mul({(1, 0)}, inv(D))
    assert gG ^ gE == XoverD, "log-derivative identity"
    height = lambda a, b: BETA * a - b
    assert all(height(a, b) > 0 for (a, b) in gG) and all(height(a, b) < 0 for (a, b) in gE)
    assert all(((a - 1) & b) == 0 for (a, b) in XoverD) and \
        all((a, b) in XoverD for a in range(1, S + 1) for b in range(S + 1 - a) if ((a - 1) & b) == 0)
    print(f"P2 ok: DG = E for a + b <= {T}; X/D = dG/G + dE/E to degree {S}, split by height sign; "
          f"X/D coefficient is [(a-1) & b == 0]")


def p3_p4(imax):
    # Stream the DP (storing every row would need gigabytes); read P_{f_i,i} at t = f_i.
    fs, p3i = {}, 1
    for i in range(1, imax + 1):
        p3i *= 3
        fs[p3i.bit_length() - 1] = i
    mmax = max(fs)
    qual = []
    cur, A, p3, pi, last_i = 1, 0, 1, 1, 0
    for t in range(1, mmax + 1):
        cur = cur ^ (cur << 1)
        while p3 < (1 << t):
            p3 *= 3
            A += 1
        cur &= ~((1 << A) - 1)
        i = fs.get(t)
        if i is None:
            continue
        assert i == last_i + 1
        pi, last_i = pi * 3, i
        small = 27 * pi < (1 << (t + 5))             # 3^(i+3) < 2^(f_i+5)  <=>  x_i < delta
        if small and (cur >> i) & 1:
            n, k = t + 2, i + 2
            assert (1 << (n + 1)) < 9 * pi and 27 * pi < (1 << (n + 3)), ("tie", i)
            qual.append(i)
    print(f"P3 ok: {len(qual)} indices i <= {imax} satisfy (1); each gives a tied date; "
          f"{sum(1 for q in qual if q >= 38000)} of them are >= 38000; largest gap "
          f"{max(b - a for a, b in zip(qual, qual[1:]))}")
    lam = Decimal(161) / 665
    assert lam < DELTA
    R, worst, checked, nxt = Decimal(0), None, 0, 0
    for N in range(1, imax + 1):
        x = (GAMMA * N) % 1
        R = max(R, N / x)
        if N < 38000:
            continue
        while nxt < len(qual) and qual[nxt] <= N:
            nxt += 1
        if nxt == len(qual):
            break
        bound = 2 * lam * R + 512
        assert qual[nxt] <= bound, ("Proposition", N, qual[nxt], bound)
        ratio = (qual[nxt] - N) / (bound - N)
        worst = ratio if worst is None else max(worst, ratio)
        checked += 1
    worst = worst if worst is not None else Decimal(0)
    M = 512
    pts = sorted((665 * r - 389 * (c + 1)) % (665 * M) for c in range(M) for r in range(M) if c & r == 0)
    gap = max(b - a for a, b in zip(pts, pts[1:] + [pts[0] + 665 * M]))
    assert len(pts) == 3 ** 9 and gap == 160
    assert Decimal(389) / 665 < BETA < Decimal(389) / 665 + Decimal(1) / (971 * 665)
    print(f"P4 ok: Proposition holds at all {checked} N in [38000, {imax}) with a known next index "
          f"(largest used fraction of the allowed range {float(worst):.4f}); cover: {len(pts)} points, gap {gap}")


def p5():
    getcontext().prec = 200
    beta = Decimal(3).ln() / Decimal(2).ln() - 1
    lo, hi = 1 - beta, 3 - 4 * beta
    hits = 0
    for s in range(1, 400):
        z = (beta * (2 ** s)) % 1
        if lo < z < hi:
            a = 2 ** s + 1
            b = int(beta * a)
            h = beta * a - b
            assert 0 < h < 2 - 3 * beta and (s < 3 or ((a - 1) & b) == 0), s
            hits += 1
    getcontext().prec = 60
    print(f"P5 ok: {hits} of s < 400 give strip witnesses a = 2^s + 1 with (a-1) & b = 0")


if __name__ == "__main__":
    imax = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    p1()
    p2()
    p3_p4(imax)
    p5()
    print("ALL PARITY CHECKS PASSED")
