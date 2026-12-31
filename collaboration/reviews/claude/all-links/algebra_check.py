"""Independent exact checks of the finite algebra in all_links.md (sections 2 and 5).

Written for the second review. Shares no code with all_links.py.
Standard library only. Run: python3 -B algebra_check.py
"""
from fractions import Fraction as Fr
from itertools import permutations
import cmath


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def drop_label(y):
    # +1 if the three parities read from state y (mod 8) have fewer than two ones.
    ones = 0
    for _ in range(3):
        ones += y % 2
        y = T(y)
    return 1 if ones < 2 else -1


ELL = [drop_label(y) for y in range(8)]
assert ELL == [1, -1, 1, -1, 1, 1, -1, -1], ELL
print("ell from T:", ELL)

checks = 0


def ok(cond, msg):
    global checks
    if not cond:
        raise SystemExit("FAIL: " + msg)
    checks += 1


# ---------- section 2: the eight vectors p_i and the order (1) ----------
TABLE = {4: [(1, 1), (1, 0), (1, 0), (-1, 1), (-1, 1), (-1, -1), (0, -1), (0, -1)],
         3: [(1, 1), (1, 0), (0, 1), (0, 0), (0, 0), (-1, 0), (0, -1), (-1, -1)]}


def pvecs(g, w, b):
    v = [ELL[(g * i) % 8] for i in range(8)]
    D = [v[(i + w) % 8] - v[i] for i in range(8)]
    return D, [(Fr(-D[i], 2), Fr(D[(i + b) % 8], 2)) for i in range(8)]


def has_good_order(vecs):
    # Is there an order with all partial sums coordinatewise >= 0 (total is then zero)?
    best = None
    for perm in set(permutations(vecs)):
        u = v = 0
        good = True
        for a, c in perm:
            u += a
            v += c
            if u < 0 or v < 0:
                good = False
                break
        if good:
            return perm
    return best


for g in (1, 3):
    for w in (1, 3, 5, 7):
        valid = []
        for b in range(1, 8):
            D, P = pvecs(g, w, b)
            ok(all(x in (-2, 0, 2) for x in D), "Delta values")
            ok(sum(D) == 0, "Delta sums to zero")
            if has_good_order(P) is not None:
                valid.append(b)
        with11 = [b for b in range(1, 8) if pvecs(g, w, b)[1].count((1, 1)) > 0]
        print(f"g={g} w={w}: translates b with a nonnegative-partial-sum order: {valid}; "
              f"with a (1,1) vector: {with11}")
        if w in (1, 3):
            bstar = 4 if w == g else 3
            ok(bstar in valid, "note's b_* admits an order")
            D, P = pvecs(g, w, bstar)
            ok(sorted(P) == sorted((Fr(a), Fr(c)) for a, c in TABLE[bstar]), "multiset of table (1)")
            # the displayed order itself
            u = v = 0
            for a, c in TABLE[bstar]:
                u += a; v += c
                ok(u >= 0 and v >= 0, "displayed partial sums")
            ok(u == 0 and v == 0, "displayed total zero")
            diffs = {(a - c, b2 - d) for (a, b2) in P for (c, d) in P}
            ok({(1, 0), (-1, 0), (0, 1), (0, -1)} <= diffs, "unit differences")
            ok(P.count((1, 1)) == 1, "(1,1) occurs once")
            # every p points 'down here, up at translate' consistently with Delta
            for i in range(8):
                ok(P[i] == (Fr(-D[i], 2), Fr(D[(i + bstar) % 8], 2)), "p_i definition")

# Arms: from the cut outwards, partial sums (u,v) give (-2u, 2v) on the right
# and (2u, -2v) on the left. Simulate a physical walk through one packet on each arm.
for bstar, packet in TABLE.items():
    # right arm: physical order = outward order
    cut = tr = 0
    for a, c in packet:
        cut += -2 * a
        tr += 2 * c
        ok(cut <= 0 <= tr, "right arm signs")
    # left arm: physical increasing order is the reversed list; scores at the cut are
    # D(x*) and at x* - y' they equal D(x*) minus the changes at sites x*-y',...,x*-1.
    phys = packet[::-1]
    for start in range(8):
        passed = phys[start:]        # departures between x*-y' and x*
        cut = -sum(-2 * a for a, c in passed)
        tr = -sum(2 * c for a, c in passed)
        ok(cut >= 0 >= tr, "left arm signs")

# Interleaving: several sublists, each a run of packets in order (1) followed by fewer
# than eight (1,1), merged in any order that keeps each sublist's outward order.
import random as _r
_rng = _r.Random(5)
for bstar, packet in TABLE.items():
    for trial in range(2000):
        subs = []
        for _ in range(_rng.randint(1, 6)):
            seq = packet * _rng.randint(0, 3) + [(1, 1)] * _rng.randint(0, 7)
            subs.append(seq)
        ptr = [0] * len(subs)
        u = v = 0
        while any(ptr[i] < len(subs[i]) for i in range(len(subs))):
            i = _rng.choice([i for i in range(len(subs)) if ptr[i] < len(subs[i])])
            a, c = subs[i][ptr[i]]
            ptr[i] += 1
            u += a; v += c
            ok(u >= 0 and v >= 0, "interleaved partial sums")
print("interleaved packets: 4000 random merges keep both outward partial sums nonnegative")

# ---------- autocorrelation, Fourier, invertibility of the derivative map ----------
auto = [sum(ELL[i] * ELL[(i + j) % 8] for i in range(8)) for j in range(8)]
ok(auto == [8, -4, 0, 0, 0, 0, 0, -4], "autocorrelation")
for f in range(1, 8):
    lhat = sum(ELL[i] * cmath.exp(-2j * cmath.pi * i * f / 8) for i in range(8))
    ok(abs(lhat) ** 2 > 1e-9, "nonzero Fourier coefficient")
    ok(abs(abs(lhat) ** 2 - (8 - 8 * cmath.cos(2 * cmath.pi * f / 8).real)) < 1e-9, "|lhat|^2 formula")


def rank(rows):
    rows = [list(r) for r in rows]
    r = 0
    ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                fac = Fr(rows[i][c], 1) / rows[r][c]
                rows[i] = [x - fac * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


for g in (1, 3):
    for w in (1, 3, 5, 7):
        D, _ = pvecs(g, w, 1)
        # map h -> (sum_i h_i D_{i+j})_j restricted to zero-sum h: basis e_i - e_7
        images = []
        for i in range(7):
            h = [0] * 8
            h[i] = 1
            h[7] = -1
            images.append([sum(h[a] * D[(a + j) % 8] for a in range(8)) for j in range(8)])
        ok(rank(images) == 7, f"rank 7 on zero-sum space g={g} w={w}")
        ok(all(sum(im) == 0 for im in images), "image has zero sum")
print("derivative map has rank 7 on the zero-sum space for g in {1,3}, w in {1,3,5,7}")

# ---------- section 5: the template ----------
KNOTS = {4: [1, -1, -1, -1, -1, 1, 1, 1], 3: [1, -1, -3, -1, 1, 1, 1, 1]}


def f_val(bstar, x):
    k = KNOTS[bstar]
    fl = x.numerator // x.denominator
    th = x - fl
    return (1 - th) * k[fl % 8] + th * k[(fl + 1) % 8]


for bstar in (3, 4):
    ok(sum(KNOTS[bstar]) == 0, "knots sum to zero")
    for R in range(0, 11):
        d = 2 ** (R + 1)
        U0 = [f_val(bstar, Fr(1, 2) + (Fr(l) - Fr(1, 2)) / d) for l in range(8 * d)]
        U1 = [U0[(l + 1) % (8 * d)] for l in range(8 * d)]
        ok(all(sum(U0[c + d * i] for i in range(8)) == 0 for c in range(d)), "column sums")
        ok(all(x != 0 for x in U0), "no zero at s=0")
        cross = []
        margin = None
        for l in range(8 * d):
            a, b = U0[l], U1[l]
            if a * b < 0:
                s0 = a / (a - b)
                cross.append((l, s0, "down" if a > 0 else "up"))
            else:
                m = min(abs(a), abs(b))
                margin = m if margin is None else min(margin, m)
        ok(cross == [(0, Fr(1, 2), "down"), (bstar * d, Fr(1, 2), "up")], f"crossings {cross}")
        ok(margin >= Fr(1, d), "nontarget margin at least 1/d")
        ok(U0[0] == Fr(1, d) and U1[0] == Fr(-1, d), "target row 0 values")
    print(f"b*={bstar}: template crossings only at (l,s)=(0,1/2) down and ({bstar}d,1/2) up "
          f"for d=2..2048; nontarget margin >= eps/d")

# Complements and periods: votes for w and 8-w are related by negation after a
# shift of (8-w)B (checked on literal votes in brute_check.py). Here: the window sums
# V^w_i = sum_{a<w} v_{i+a} satisfy V^{8-w}_i = -V^w_{i+8-w}.
for g in (1, 3):
    v = [ELL[(g * i) % 8] for i in range(8)]
    for w in (1, 3):
        for i in range(8):
            Vw = sum(v[(i + 8 - w + a) % 8] for a in range(w))
            V8w = sum(v[(i + a) % 8] for a in range(8 - w))
            ok(V8w == -Vw, "complement window sums")

# ---------- displacements delta_r (section 2) and columns (section 5) ----------
for n, k in [(5, 4), (10, 7), (13, 9), (18, 12), (21, 14), (24, 16), (29, 19), (59, 38), (70, 45)]:
    B, Q = 2 ** n, 2 ** (n + 3)
    inv = pow(3, -k, Q)
    deltas = [((2 ** (n - 1) - 2 ** (n - 1 - r)) * inv) % Q for r in range(n - k + 1)]
    ok(len({x % B for x in deltas}) == len(deltas), "distinct mod B")
    ok(all(x % 2 ** (k - 1) == 0 for x in deltas), "multiples of 2^(k-1)")
    for R in range(0, min(n - k, 8) + 1):
        M = B // 2 ** (R + 1)
        dd = 2 ** (R + 1)
        cols = [deltas[r] // M % dd for r in range(R + 1)]
        ok(all(deltas[r] % M == 0 for r in range(R + 1)), "short shifts multiples of M")
        ok(len(set(cols)) == R + 1, "distinct columns")
print("delta_r: distinct mod B, multiples of 2^(k-1), short ones multiples of M in distinct columns")

# ---------- the two-type inversion F1 = X1 + X2, F0 = S1 F1 + S2 X2 ----------
import random
rng = random.Random(7)
for (n, k) in [(59, 38), (70, 45), (400, 253)]:
    Q = 2 ** (n + 3)
    inv = pow(3, -k, Q)
    for R in (3, 4, 5):
        d = 2 ** (R + 1)
        L8 = 8 * d
        M = 2 ** n // d
        sig = [((2 ** (n - 1) - 2 ** (n - 1 - r)) * inv) % Q // M % L8 for r in range(3)]

        def S(r, X):
            return [X[(l - sig[r]) % L8] for l in range(L8)]

        def colsum_zero(X):
            return all(sum(X[c + d * i] for i in range(8)) == 0 for c in range(d))

        def rand_zero_cols():
            X = [Fr(0)] * L8
            for c in range(d):
                vals = [Fr(rng.randint(-50, 50), 7) for _ in range(7)]
                vals.append(-sum(vals))
                for i in range(8):
                    X[c + d * i] = vals[i]
            return X

        for _ in range(3):
            F1, F0 = rand_zero_cols(), rand_zero_cols()
            S1F1 = S(1, F1)
            Y = [F0[l] - S1F1[l] for l in range(L8)]
            X2 = [Y[(l + sig[2]) % L8] for l in range(L8)]  # S2^{-1}
            X1 = [F1[l] - X2[l] for l in range(L8)]
            ok(colsum_zero(X1) and colsum_zero(X2), "solutions have zero column sums")
            ok([X1[l] + X2[l] for l in range(L8)] == F1, "bit one")
            S1X1, S1X2, S2X2 = S(1, X1), S(1, X2), S(2, X2)
            ok([S1X1[l] + S1X2[l] + S2X2[l] for l in range(L8)] == F0, "bit zero")
print("two-type inversion exact for n in {59,70,400}, R in {3,4,5}")

# ---------- tail words of section 3 ----------
def word(x, s):
    out = []
    for _ in range(s):
        out.append(x % 2)
        x = T(x)
    return out, x


for res, wd, t, bit in [(4, [0, 0, 1, 0, 1], 1, 1), (13, [1, 0, 0, 1, 0], 3, 0)]:
    for lift in range(0, 32 * 50, 32):
        ok(word(res + lift, 5)[0] == wd, "five letters fixed by residue mod 32")
    ok(sum(wd) == 2, "weight two")
    for j in range(1, 6):
        suf = wd[-j:]
        ok(Fr(3 ** sum(suf), 2 ** j) < 2, "suffix slope below two")
    ok(wd[-1] == bit, "last bit")
# family parameter: position of the second-to-last one (the (k-1)th) counted from the end
# 00101: ones at -3 and -1 -> root P 1 0 1, t = 1.  10010: ones at -5 and -2 -> root P 1 000 1, t = 3.
ok([i for i in range(5) if [0, 0, 1, 0, 1][i]] == [2, 4], "00101 ones")
ok([i for i in range(5) if [1, 0, 0, 1, 0][i]] == [0, 3], "10010 ones")
print("tails 00101 (bit 1, t=1) and 10010 (bit 0, member r=1 of t=3) confirmed; 4+9=13")
ok(Fr(64, 9) > 6, "64/9 > 6")
print("TOTAL exact checks passed:", checks)
