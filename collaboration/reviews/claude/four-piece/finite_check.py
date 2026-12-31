"""Independent finite checks of the exact claims in FourPiece.md §§1-3.

Run: python3 -B finite_check.py
Shares no code with four_piece_audit.py.  Pure Python; Fractions where exact.

  A. Piece algebra (all words up to length 14): 2^l T^l x = 3^q x + F,
     the cut (earliest maximiser of 2^e 3^v over cuts before a one or at the end),
     W >= max(2^l, 3^q), F <= l W, F = 3^v F_L + 2^e F_R, D >= 0, and that every
     shape class (l, q, e, v) of pieces ending in a one is a Cartesian product.
  B. Collision reductions (all shapes with l <= 10): F1 + F2 determines
     x1 + x2 mod 2^l, the left source sum mod 2^e and the right gap sum mod 3^v;
     and the weighted collision sums obey both inequalities in §2 exactly.
  C. Reversed-gap identity and weights for right words.
  D. Angle factorisation of the source over four pieces and a suffix (random words).
  E. End-to-end Fejer test on small translates: count per shape <= Fejer/Hoelder bound
     under both weightings; sampling inequality whenever separation >= 1/W.
  F. Affine offset bound C/2^j < (3/2)^w and the restart interval length.
"""
import cmath
import math
import random
import time
from fractions import Fraction
from itertools import combinations, product

T0 = time.time()
random.seed(20261231)
LOG2_3 = math.log2(3)
P_LOG = math.log(2) / math.log(3)
checks = {}


def tally(name, ok):
    checks.setdefault(name, [0, 0])
    checks[name][0 if ok else 1] += 1
    if not ok and checks[name][1] <= 3:
        print("FAIL", name)


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def parities(x, n):
    out = []
    for _ in range(n):
        out.append(x & 1)
        x = T(x)
    return out


def source(word):
    """Unique x mod 2^len with the given parity word (solve bit by bit)."""
    x, l = 0, len(word)
    for k in range(l):          # fix bit k of x so that the first k+1 parities match
        if parities(x, k + 1) != list(word[:k + 1]):
            x += 1 << k
    assert parities(x, l) == list(word)
    return x


def offset(word):               # F with 2^l T^l x = 3^q x + F
    total, after = 0, 0
    for i in range(len(word) - 1, -1, -1):
        if word[i]:
            total += 2 ** i * 3 ** after
            after += 1
    return total


def cut(word):
    l = len(word)
    best = None
    for e in range(l + 1):
        if e == l or word[e]:
            v = sum(word[e:])
            Wc = 2 ** e * 3 ** v
            if best is None or Wc > best[0]:
                best = (Wc, e, v)
    return best


# ---- A. piece algebra -------------------------------------------------------
classes = {}
for l in range(1, 15):
    for word in product((0, 1), repeat=l):
        q = sum(word)
        x = source(word) if l <= 10 else None
        if x is not None:
            y = x
            for _ in range(l):
                y = T(y)
            tally("A affine identity 2^l T^l x = 3^q x + F", 2 ** l * y == 3 ** q * x + offset(word))
        W, e, v = cut(word)
        F = offset(word)
        r = l - e
        tally("A W >= max(2^l, 3^q)", W >= max(2 ** l, 3 ** q))
        tally("A F <= l W", F <= l * W)
        tally("A F = 3^v F_L + 2^e F_R", F == 3 ** v * offset(word[:e]) + 2 ** e * offset(word[e:]))
        tally("A D = lambda v - r >= 0", v * LOG2_3 - r >= -1e-12)
        tally("A right part starts with a one (or is empty)", r == 0 or word[e] == 1)
        if q >= 1 and word[-1] == 1:
            classes.setdefault((l, q, e, v), set()).add(word)
for (l, q, e, v), S in classes.items():
    lefts = {w[:e] for w in S}
    rights = {w[e:] for w in S}
    tally("A shape class is a Cartesian product", len(S) == len(lefts) * len(rights))

# ---- C. reversed gap identity -------------------------------------------------
for r in range(1, 13):
    for word in product((0, 1), repeat=r):
        if word[0] != 1:
            continue
        v = sum(word)
        s = [k for k, bit in enumerate(reversed(word), 1) if bit]     # success positions from the right
        tally("C F_R = 2^r sum 3^(m-1) 2^(-s_m) exactly",
              Fraction(offset(word)) == 2 ** r * sum(Fraction(3 ** m, 2 ** sm) for m, sm in enumerate(s)))
        tally("C last success at position r (no trailing zeros)", s[-1] == r)


# ---- exact laws for B ---------------------------------------------------------
def binary_law(d, b):
    mu = [Fraction(0)] * (2 ** d)
    for word in product((0, 1), repeat=d):
        k = sum(word)
        mu[source(word) if d else 0] += b ** k * (1 - b) ** (d - k)
    return mu


def gap_law(d, a):
    """Exact law of sum_{i<=d} 3^(i-1) 2^(-s_i) mod 3^d via X_d = 2^-g (1 + 3 X_{d-1})."""
    mu = [Fraction(1)]
    for dd in range(1, d + 1):
        m = 3 ** dd
        N = 2 * 3 ** (dd - 1)
        inv2 = pow(2, -1, m)
        geo = [Fraction(0)] * N                      # P(g = k mod N), k in 1..N
        norm = 1 - (1 - a) ** N
        for k in range(1, N + 1):
            geo[k % N] += a * (1 - a) ** (k - 1) / norm
        new = [Fraction(0)] * m
        for y, wy in enumerate(mu):
            if wy:
                z = (1 + 3 * y) % m
                for k in range(N):
                    if geo[k]:
                        new[z * pow(inv2, k, m) % m] += wy * geo[k]
        assert sum(new) == 1
        mu = new
    return mu


def collision(mu, mod, mult=1):
    """P(X1 + X2 = X3 + X4 mod mod) for iid X with law mu (indexed mod 'mod')."""
    conv = {}
    for i, wi in enumerate(mu):
        if wi:
            for j, wj in enumerate(mu):
                if wj:
                    k = (i + j) % mod
                    conv[k] = conv.get(k, 0) + wi * wj
    return sum(c * c for c in conv.values())


# ---- B. collision reductions --------------------------------------------------
b, a = Fraction(605, 1000), Fraction(615, 1000)
bin_coll = {d: collision(binary_law(d, b), 2 ** d) for d in range(0, 11)}
gap_coll = {d: collision(gap_law(d, a), 3 ** d) for d in range(0, 5)}
nb = 0
for (l, q, e, v), S in classes.items():
    if l > 10 or v > 4:
        continue
    S = sorted(S)
    data = []
    for w in S:
        L, R = w[:e], w[e:]
        gap = 0
        if v:
            s = [k for k, bit in enumerate(reversed(R), 1) if bit]
            gap = sum(3 ** m * pow(2, -sm, 3 ** v) for m, sm in enumerate(s)) % 3 ** v
        xl = source(L) if e else 0
        w1 = b ** q * (1 - b) ** (l - q)                                  # bias b throughout
        w2 = b ** (q - v) * (1 - b) ** (e - q + v) * a ** v * (1 - a) ** (l - e - v)  # b left, a right
        data.append((offset(w), source(w), xl, gap, w1, w2))
    sums = {}
    for (F1, x1, l1, g1, p1, r1), (F2, x2, l2, g2, p2, r2) in product(data, repeat=2):
        key = F1 + F2
        val = ((x1 + x2) % 2 ** l, (l1 + l2) % 2 ** e if e else 0, (g1 + g2) % 3 ** v if v else 0)
        old = sums.setdefault(key, [val, 0, 0])
        tally("B F1+F2 determines source, left and gap sums", old[0] == val)
        old[1] += p1 * p2
        old[2] += r1 * r2
    I1 = sum(c[1] ** 2 for c in sums.values())     # weighted collision sum, law 1
    I2 = sum(c[2] ** 2 for c in sums.values())     # weighted collision sum, law 2
    tally("B law 1: collisions <= binary source collision mod 2^l", I1 <= bin_coll[l])
    tally("B law 2: collisions <= left mod 2^e times gap mod 3^v", I2 <= bin_coll[e] * gap_coll[v])
    nb += 1
print("B: shape classes tested", nb)

# ---- D. angle factorisation ----------------------------------------------------
for trial in range(300):
    q = random.randint(1, 4)
    t = random.randint(4 * q + 1, 40)
    while True:
        word = [1 if random.random() < 0.63 else 0 for _ in range(t)]
        if sum(word) >= 4 * q:
            break
    k = sum(word)
    x = source(word)
    theta = Fraction(x, 2 ** t)
    pieces, start, ones = [], 0, 0
    for i, bit in enumerate(word):
        ones += bit
        if bit and ones % q == 0 and len(pieces) < 4:
            pieces.append((start, i + 1))
            start = i + 1
    total = Fraction(0)
    j = 0
    for (u, end) in pieces:
        j += q
        M = t - u
        total += Fraction((-pow(3, -j, 2 ** M) * offset(word[u:end])) % 2 ** M, 2 ** M)
    M = t - start
    if M:
        total += Fraction((-pow(3, -k, 2 ** M) * offset(word[start:])) % 2 ** M, 2 ** M)
    tally("D source angle = sum of piece angles + suffix angle (mod 1)", (theta - total).denominator == 1)


# ---- E. end-to-end Fejer test -------------------------------------------------
def e1(z):
    return cmath.exp(2j * math.pi * z)


def piece_set(l, q, e, v):
    out = []
    for ones in combinations(range(l - 1), q - 1):
        w = [0] * l
        for i in ones:
            w[i] = 1
        w[-1] = 1
        w = tuple(w)
        W, ee, vv = cut(w)
        if (ee, vv) == (e, v):
            out.append(w)
    return out


def fejer_test(n, s, q, delta, x0, bf, af):
    t = n + s
    K = 2 ** (s - 2)
    groups = {}
    for x in range(x0, x0 + 2 ** n):
        w = parities(x, t)
        if not (sum(w[:n]) >= P_LOG * (n - delta) and sum(w) >= P_LOG * (t - delta)):
            continue
        stops, ones = [], 0
        for i, bit in enumerate(w):
            ones += bit
            if bit and ones % q == 0 and len(stops) < 4:
                stops.append(i + 1)
        if len(stops) < 4 or stops[2] > n:
            tally("E passing start has four stops, third by n", False)
            continue
        bounds = [0] + stops
        shape = tuple((bounds[i + 1] - bounds[i],) + cut(tuple(w[bounds[i]:bounds[i + 1]]))[1:]
                      for i in range(4)) + (sum(w),)
        groups[shape] = groups.get(shape, 0) + 1
    centre = (x0 + 2 ** (n - 1)) / 2 ** t
    worst = 0.0
    for shape, count in groups.items():
        k = shape[-1]
        us, u = [], 0
        for (l, e, v) in shape[:4]:
            us.append(u)
            u += l
        lsuf, ksuf = t - u, k - 4 * q
        sufs = []
        for ones in combinations(range(lsuf), ksuf):
            sw = [0] * lsuf
            for i in ones:
                sw[i] = 1
            sufs.append(tuple(sw))
        for law in (1, 2):
            sets, logw = [], 0.0
            for (l, e, v) in shape[:4]:
                S = piece_set(l, q, e, v)
                if law == 1:
                    pw = bf ** q * (1 - bf) ** (l - q)
                else:
                    pw = bf ** (q - v) * (1 - bf) ** (e - q + v) * af ** v * (1 - af) ** (l - e - v)
                sets.append((S, pw))
                logw += math.log(pw)
            ps = bf ** ksuf * (1 - bf) ** (lsuf - ksuf)
            logw += math.log(ps)
            total = 0.0
            absum = 0.0
            for f in range(-K + 1, K):
                term = (1 - abs(f) / K) * e1(-f * centre)
                for i, (S, pw) in enumerate(sets):
                    j, M = q * (i + 1), t - us[i]
                    y = ((-pow(3, -j, 2 ** M) * f) % 2 ** M) / 2 ** M
                    term *= sum(pw * e1(offset(w) * y) for w in S)
                M = lsuf
                if M:
                    y = ((-pow(3, -k, 2 ** M) * f) % 2 ** M) / 2 ** M
                    term *= sum(ps * e1(offset(w) * y) for w in sufs)
                total += term
                absum += abs(term)
            fejer = math.pi ** 2 / 2 ** s / math.exp(logw)
            tally("E Fejer real part is real", abs(total.imag) < 1e-9 * max(1, abs(total)))
            tally(f"E law {law}: count <= Fejer majorant (signed)", count <= fejer * total.real * (1 + 1e-9))
            tally(f"E law {law}: count <= Fejer majorant (absolute)", count <= fejer * absum * (1 + 1e-9))
            worst = max(worst, count / (fejer * total.real))
        # sampling inequality on each piece polynomial, law 1
        for i, (l, e, v) in enumerate(shape[:4]):
            S = piece_set(l, q, e, v)
            W = cut(S[0])[0]
            j, M = q * (i + 1), t - us[i]
            ys = sorted(((-pow(3, -j, 2 ** M) * f) % 2 ** M) / 2 ** M for f in range(2 ** s))
            sep = min(min(ys[m + 1] - ys[m] for m in range(len(ys) - 1)), 1 - ys[-1] + ys[0])
            coeff = {}
            for w in S:
                coeff[offset(w)] = coeff.get(offset(w), 0) + 1.0
            pairs = {}
            for F1, c1 in coeff.items():
                for F2, c2 in coeff.items():
                    pairs[F1 + F2] = pairs.get(F1 + F2, 0) + c1 * c2
            integral = sum(c * c for c in pairs.values())          # int |B|^4 with unit weights
            lhs = sum(abs(sum(c * e1(F * y) for F, c in coeff.items())) ** 4 for y in ys)
            if sep >= 1 / W:
                tally("E sampling inequality (separation >= 1/W)",
                      lhs <= (1 + 8 * math.pi * l) * W * integral * (1 + 1e-9))
            else:
                tally("E sampling inequality with 1/separation in place of W",
                      lhs <= (1 / sep + 8 * math.pi * l * W) * integral * (1 + 1e-9))
    return len(groups), worst


for trial, (n, s, q, delta) in enumerate([(10, 3, 2, 1.0), (12, 3, 2, 1.0), (12, 4, 2, 1.5),
                                         (13, 4, 2, 2.0), (14, 4, 2, 2.0), (12, 4, 1, 1.0)]):
    x0 = random.randrange(2 ** 30)
    ng, worst = fejer_test(n, s, q, delta, x0, 0.605, 0.615)
    print(f"E: n={n} s={s} q={q} delta={delta} x0={x0}: {ng} shapes, max count/majorant {worst:.4f}")

# ---- F. affine offset bound and restart intervals ----------------------------
for l in range(1, 17):
    best = {}
    for word in product((0, 1), repeat=l):
        w = sum(word)
        best[w] = max(best.get(w, 0), offset(word))
    for w, C in best.items():
        tally("F C <= 2^j ((3/2)^w - 1)", C * 2 ** w <= 2 ** l * (3 ** w - 2 ** w))
for trial in range(40):
    n = random.randint(6, 12)
    j = random.randint(1, 2 * n)
    x0 = random.randrange(2 ** 32)
    groups = {}
    for x in range(x0, x0 + 2 ** n):
        y, w = x, 0
        for _ in range(j):
            w += y & 1
            y = T(y)
        lo, hi = groups.get(w, (y, y))
        groups[w] = (min(lo, y), max(hi, y))
    for w, (lo, hi) in groups.items():
        tally("F images at time j fit in 2^(n+lambda w-j) + (3/2)^j + 2 integers",
              hi - lo + 1 <= 2 ** (n + LOG2_3 * w - j) + 1.5 ** j + 2)

print()
for name, (good, bad) in checks.items():
    print(f"{'PASS' if bad == 0 else 'FAIL'}  {good:7d} ok {bad:3d} bad  {name}")
print(f"\nElapsed {time.time() - T0:.1f} s")
