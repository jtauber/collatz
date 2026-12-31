"""Continuous-frequency model of all_links.md section 5 (independent code).

Uses the exact type masses mu_t = P_{n-t-2,k-2} / P_{n-1,k-1} at a given tie, the exact
column shifts sigma_r = delta_r / M mod 8d, and the o(1) terms set to zero. For each
width class (w = 1, 3), each R in {3,4,5} and several eps it
  * builds the template eps*U, the forced central derivative (every short family with a
    member in column 0 gets p = (1,1)), and the outer linear joins;
  * solves the outer derivatives with types 1 and 2 only (F1 = X1 + X2,
    F0 = S1 F1 + S2 X2) and then the per-column frequency changes;
  * reports the smallest resulting frequency relative to uniform, the changed mass,
    the target slopes, and checks every sign condition at every knot.
Run: python3 -B profile_sim.py
"""
from fractions import Fraction as Fr

ELL = [1, -1, 1, -1, 1, 1, -1, -1]
TABLE11 = (1, 1)
KNOTS = {4: [1, -1, -1, -1, -1, 1, 1, 1], 3: [1, -1, -3, -1, 1, 1, 1, 1]}


def tie_list(lo, hi):
    out = []
    k, p3 = 0, 1
    for n in range(1, hi + 1):
        while p3 <= (1 << n):
            k += 1
            p3 *= 3
        if n >= lo and (1 << (n + 1)) < p3 and 3 * p3 < (1 << (n + 3)):
            out.append((n, k))
    return out


def pascal_needed(n, k, R):
    cs = [0]
    a, p3 = 0, 1
    for i in range(1, n + 1):
        while p3 <= (1 << i):
            a += 1
            p3 *= 3
        cs.append(a)
    need = {(n - 1, k - 1)} | {(n - t - 2, k - 2) for t in range(R + 1)}
    got = {}
    row = {0: 1}
    for s in range(1, n + 1):
        new = {}
        for a, v in row.items():
            for b in (0, 1):
                if a + b >= cs[s]:
                    new[a + b] = new.get(a + b, 0) + v
        row = new
        for (s2, a2) in need:
            if s2 == s:
                got[(s2, a2)] = row.get(a2, 0)
    N = got[(n - 1, k - 1)]
    return [Fr(got[(n - t - 2, k - 2)], N) for t in range(R + 1)]


def solver(D):
    # exact inverse of h -> (sum_i h_i D[i+j])_{j<7} on zero-sum h, via K = [rows 0..6; ones]
    K = [[Fr(D[(i + j) % 8]) for i in range(8)] for j in range(7)] + [[Fr(1)] * 8]
    n = 8
    A = [row[:] + [Fr(int(r == c)) for c in range(n)] for r, row in enumerate(K)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        inv = 1 / A[c][c]
        A[c] = [x * inv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    Kinv = [[float(x) for x in row[n:]] for row in A]

    def solve(x):           # x: 8 target values (zero sum); returns zero-sum h
        rhs = list(x[:7]) + [0.0]
        return [sum(Kinv[i][j] * rhs[j] for j in range(8)) for i in range(8)]
    return solve


def run(n, k, w, R, eps, mu):
    g = pow(3, k, 8)
    bstar = 4 if w == g else 3
    d = 2 ** (R + 1)
    L = 8 * d
    v = [ELL[(g * i) % 8] for i in range(8)]
    D = [v[(i + w) % 8] - v[i] for i in range(8)]
    pv = [(-D[i] // 2, D[(i + bstar) % 8] // 2) for i in range(8)]
    istar = pv.index(TABLE11)
    Q = 2 ** (n + 3)
    M = 2 ** n // d
    inv = pow(3, -k, Q)
    sig = [((2 ** (n - 1) - 2 ** (n - 1 - r)) * inv) % Q // M for r in range(R + 1)]
    assert len({s % d for s in sig}) == R + 1
    types = [t for t in range(R + 1) if mu[t] > 0]

    def root_derivative(freq):
        # freq[c][i]: density of roots of a type with base column c and index i
        X = [0.0] * L
        for c in range(d):
            for j in range(8):
                X[c + d * j] = sum(freq[c][i] * D[(i + j) % 8] for i in range(8))
        return X

    def shift(X, r):
        return [X[(l - sig[r]) % L] for l in range(L)]

    def bits_from(freqs):
        F1 = [0.0] * L
        F0 = [0.0] * L
        for t, fr in freqs.items():
            X = root_derivative(fr)
            F1 = [a + b for a, b in zip(F1, X)]
            for r in range(1, t + 1):
                F0 = [a + b for a, b in zip(F0, shift(X, r))]
        return F0, F1

    # template
    def f(x):
        kn = KNOTS[bstar]
        fl = x.numerator // x.denominator
        th = x - fl
        return float((1 - th) * kn[fl % 8] + th * kn[(fl + 1) % 8])
    U0 = [eps * f(Fr(1, 2) + (Fr(l) - Fr(1, 2)) / d) for l in range(L)]
    U1 = [U0[(l + 1) % L] for l in range(L)]
    Uh = [(a + b) / 2 for a, b in zip(U0, U1)]
    # forced central assignment
    forced = {}
    for t in types:
        fr = [[0.0] * 8 for _ in range(d)]       # deviations from uniform are what matter
        for c in range(d):
            for i in range(8):
                fr[c][i] = float(mu[t]) / (8 * d)
        for r in range(t + 1):
            c = (-sig[r]) % d
            jr = ((c + sig[r]) % L) // d           # member's site row is d*jr
            fr[c] = [0.0] * 8
            fr[c][(istar + jr) % 8] = float(mu[t]) / d
        forced[t] = fr
    C0, C1 = bits_from(forced)
    h2 = eps * eps
    res = {"bstar": bstar}
    # target slopes
    res["slopes"] = (C1[0], C0[0], C1[bstar * d], C0[bstar * d])
    assert C1[0] < 0 and C0[0] < 0 and C1[bstar * d] > 0 and C0[bstar * d] > 0
    prof = {}
    for b, C in ((0, C0), (1, C1)):
        lo = [Uh[l] - h2 * C[l] for l in range(L)]
        hi = [Uh[l] + h2 * C[l] for l in range(L)]
        prof[b] = (lo, hi, [(lo[l] - U0[l]) / (0.5 - h2) for l in range(L)],
                   [(U1[l] - hi[l]) / (0.5 - h2) for l in range(L)])
    solve = solver(D)
    minrel = 9.9
    changed = 0.0
    for piece in (2, 3):
        F0, F1 = prof[0][piece], prof[1][piece]
        # columns of F0, F1 sum to zero
        for F in (F0, F1):
            assert all(abs(sum(F[c + d * j] for j in range(8))) < 1e-12 for c in range(d))
        S1F1 = shift(F1, 1)
        Y = [a - b for a, b in zip(F0, S1F1)]
        X2 = [Y[(l + sig[2]) % L] for l in range(L)]
        X1 = [a - b for a, b in zip(F1, X2)]
        freqs = {}
        for t, X in ((1, X1), (2, X2)):
            fr = []
            for c in range(d):
                h = solve([X[c + d * j] for j in range(8)])
                base = float(mu[t]) / (8 * d)
                row = [base + hi for hi in h]
                minrel = min(minrel, min(row) / base)
                changed += sum(max(0.0, -hi) for hi in h)
                fr.append(row)
            freqs[t] = fr
        G0, G1 = bits_from(freqs)
        err = max(max(abs(a - b) for a, b in zip(G0, F0)), max(abs(a - b) for a, b in zip(G1, F1)))
        assert err < 1e-9, err
    res["minrel"] = minrel
    res["changed"] = changed / 2      # per unit s, both outer pieces of length ~1/2 each
    # sign checks at the knots s = 0, 1/2-h2, 1/2, 1/2+h2, 1
    tgt = {0: "down", bstar * d: "up"}
    worst = 9.9
    for l in range(L):
        vals = {}
        for b in (0, 1):
            lo, hi, _, _ = prof[b]
            vals[b] = [U0[l], lo[l], Uh[l], hi[l], U1[l]]
        if l in tgt:
            sgn = 1 if tgt[l] == "down" else -1
            for b in (0, 1):
                a0, a1, a2, a3, a4 = vals[b]
                assert abs(a2) < 1e-15
                assert sgn * a0 > 0 and sgn * a1 > 0 and sgn * a3 < 0 and sgn * a4 < 0
                worst = min(worst, sgn * a1, -sgn * a3)
        else:
            for idx in range(5):
                x, y = vals[0][idx], vals[1][idx]
                assert x * y > 0, (l, idx, x, y)
                worst = min(worst, abs(x), abs(y))
    res["margin"] = worst
    return res


def main():
    out = []
    for n, k in [tie_list(400, 420)[0], tie_list(1262, 1300)[0]]:
        mu = pascal_needed(n, k, 5)
        out.append(f"n={n} k={k} g={pow(3, k, 8)}: type masses T_t/N for t=0..5 = "
                   + ", ".join(f"{float(x):.4f}" for x in mu))
        for w in (1, 3):
            for R in (3, 4, 5):
                for eps in (0.1, 0.03, 0.01):
                    r = run(n, k, w, R, eps, mu[:R + 1])
                    out.append(f"  w={w} b*={r['bstar']} R={R} eps={eps}: min frequency/uniform = {r['minrel']:.4f}; "
                               f"changed type-1,2 mass per unit s = {r['changed']:.5f}; "
                               f"central slopes (bit1 cut, bit0 cut, bit1 tr, bit0 tr) = "
                               + ", ".join(f"{x:+.4f}" for x in r["slopes"])
                               + f"; smallest sign margin at knots = {r['margin']:.2e}")
    out.append("All sign conditions hold at every knot; outer derivatives reproduced exactly by types 1 and 2.")
    out.append("PASS")
    print("\n".join(out))


if __name__ == "__main__":
    main()
