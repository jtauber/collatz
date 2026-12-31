"""Independent exact finite checks for EffectiveBoundary.md and MomentTransfer.md.

Claude review, 31 December 2026. Standard library only, exact integers and
Fractions except where marked (complex floats, tolerance 1e-9).
Run: nice -n 10 python3 -B finite_checks.py

A  numerator F, maximal cut W, W >= max(2^l,3^q), F <= qW/3 <= lW (MT 1)
B  piece contributions and both phase factorisations on actual integers:
   ternary Z (MT 2-3) and binary source coordinate (EB 1); both arcs
C  the separation proofs (MT 3, EB 1) on every actual sub-onset collision
D  product structure of shapes; exponential sums factorise (MT 2, EB 1)
E  rotation lower bound and positive words halve (M1, B2)
F  a failed count test forces T^j x < x/4 + (3/2)^{a_j} (M1, B2)
G  first-failure groups: image spans (MT 5, EB 3)
"""
from fractions import Fraction as Fr
from itertools import product, combinations
from math import comb, gcd
import cmath
import time

T0 = time.time()
COUNT = {}


def ok(cond, label):
    if not cond:
        raise AssertionError(label)
    COUNT[label] = COUNT.get(label, 0) + 1


def step(y):
    return (3 * y + 1) // 2 if y & 1 else y // 2


def trajectory(x, t):
    bits, y = [], x
    for _ in range(t):
        bits.append(y & 1)
        y = step(y)
    return bits, y


def numerator(bits):
    q, a, F = sum(bits), 0, 0
    for i, b in enumerate(bits):
        if b:
            a += 1
            F += 2**i * 3**(q - a)   # 3^{q - a_{i+1}}
    return F


def cut(bits):
    """Earliest cut before a one or at the end maximising 2^e 3^v."""
    q, a, cands = sum(bits), 0, []
    for i, b in enumerate(bits):
        if b:
            cands.append((2**i * 3**(q - a), i, q - a))
        a += b
    cands.append((2**len(bits), len(bits), 0))
    W = max(c[0] for c in cands)
    best = [c for c in cands if c[0] == W]
    return best[0], len(best)


def lift(bits):
    """Residue x mod 2^l with the given parity word, built bit by bit (Terras)."""
    x = 0
    for i, b in enumerate(bits):
        if trajectory(x, i + 1)[0][i] != b:
            x += 2**i
    return x


def rad(m):
    r = 1
    for pr in (2, 3):
        if m % pr == 0:
            r *= pr
            while m % pr == 0:
                m //= pr
    d = 5
    while d * d <= m:
        if m % d == 0:
            r *= d
            while m % d == 0:
                m //= d
        d += 1
    return r * (m if m > 1 else 1)


def centred(v, mod):
    v %= mod
    return v - mod if 2 * v > mod else v


# ---------------------------------------------------------------- A
def part_A():
    for l in range(1, 15):
        for bits in product((0, 1), repeat=l):
            bits = list(bits)
            q, F = sum(bits), numerator(bits)
            x = lift(bits)
            for m in (0, 1, 12345):
                xs = x + m * 2**l
                bb, y = trajectory(xs, l)
                ok(bb == bits, "A lift has the word")
                ok(2**l * y == 3**q * xs + F, "A affine law 2^l T^l x = 3^q x + F")
            ok(x == (-F * pow(3, -q, 2**l)) % 2**l, "A source residue = [-3^-q F]_{2^l}")
            (W, e, v), nbest = cut(bits)
            ok(nbest == 1, "A maximal cut unique")
            ok(W >= 2**l and W >= 3**q, "A W >= max(2^l,3^q)")
            ok(3 * F <= q * W and F <= l * W, "A 0 <= F <= qW/3 <= lW")
            # c/2^l <= (3/2)^q - 1 (Paper 2 3.2), used for every prefix
            ok(F * 2**q <= 2**l * (3**q - 2**q), "A F/2^l <= (3/2)^q - 1")


# ---------------------------------------------------------------- B
def segments(bits, J, r):
    """Pieces stopping at the r-th one, J of them, then the suffix."""
    t, segs, u, cnt, a = len(bits), [], 0, 0, 0
    for i, b in enumerate(bits):
        a += b
        if b:
            cnt += 1
            if cnt == r and len(segs) < J:
                segs.append((u, i + 1, a))
                u, cnt = i + 1, 0
    if len(segs) < J:
        return None
    segs.append((u, t, a))           # suffix, possibly empty
    return segs


def part_B():
    bases = (0, 1, 777, 2**40 - 5, 10**20 + 7, 3**50)
    for n in range(3, 10):
        for s in (1, 2, 3):
            t = n + s
            for base in bases:
                for x in range(base, base + 2**n):
                    bits, y = trajectory(x, t)
                    k = sum(bits)
                    for J, r in ((2, 1), (3, 1), (2, 2), (3, 2)):
                        segs = segments(bits, J, r)
                        if segs is None:
                            continue
                        C = numerator(bits)
                        ok(2**t * y == 3**k * x + C, "B affine law")
                        parts = []
                        for (u, v, b) in segs:
                            Floc = numerator(bits[u:v])
                            parts.append((u, b, t - u, Floc))
                        ok(C == sum(2**u * 3**(k - b) * Fl for u, b, M, Fl in parts),
                           "B piece contributes 2^u 3^{k-b} F")
                        # ternary coordinate (MomentTransfer)
                        Z = Fr(C * pow(2, -t, 3**k) % 3**k, 3**k)
                        ok((Z - Fr(y, 3**k)) % 1 == 0, "B Z = T^t x / 3^k mod 1")
                        ok((Z - Fr(x, 2**t) - Fr(C, 2**t * 3**k)) % 1 == 0,
                           "B Z = x/2^t + C/(2^t 3^k) mod 1")
                        off = (Z - Fr(base, 2**t)) % 1
                        ok(off < Fr(1, 2**s) + Fr(1, 2**k),
                           "B Z in arc of length 2^-s + 2^-k")
                        if k >= s:                         # as in MT, k >= 12r >= s
                            ok(off < Fr(2, 2**s), "B Z in arc of length 2^{1-s} when k >= s")
                        for h in (1, 2, 3, 2**s - 1, 7, 2**s + 5):
                            rhs = sum(Fr(Fl * (h * pow(2, -M, 3**b) % 3**b), 3**b)
                                      for u, b, M, Fl in parts)
                            ok((h * Z - rhs) % 1 == 0, "B ternary phase factorises")
                        # binary source coordinate (EffectiveBoundary)
                        src = (-C * pow(3, -k, 2**t)) % 2**t
                        ok(src == x % 2**t, "B source residue [-3^-k C]_{2^t}")
                        ok(Fr((x - base) % 2**t, 2**t) < Fr(1, 2**s), "B source arc < 2^-s")
                        for f in (1, 2, 5, 2**s, 2**s + 3):
                            rhs = sum(Fr(Fl * ((-f * pow(3, -b, 2**M)) % 2**M), 2**M)
                                      for u, b, M, Fl in parts if M > 0)
                            ok((Fr(f * x, 2**t) - rhs) % 1 == 0, "B binary phase factorises")


# ---------------------------------------------------------------- C
def part_C():
    # MomentTransfer section 3 (ternary samples)
    for s in range(2, 8):
        r0 = next(r for r in range(1, 50) if 3**r > 2**s)
        for r in (r0, r0 + 1):
            for b in range(r, r + 4):
                for M in range(s, s + 6):
                    inv = pow(2, -M, 3**b)
                    Ns = [h * inv % 3**b for h in range(2**s)]
                    ok(len(set(Ns)) == 2**s, "C MT samples distinct")
                    for h1, h2 in combinations(range(2**s), 2):
                        dist = abs(Ns[h1] - Ns[h2])
                        dist = min(dist, 3**b - dist)
                        if dist * 3**r >= 3**b:
                            continue                       # separated by 3^-r
                        g = h1 - h2
                        a = centred(g * inv, 3**b)
                        ok(abs(a) * 3**r < 3**b, "C MT |a| < 3^{b-r}")
                        U = 2**M * a
                        V = U - g
                        ok(V % 3**b == 0, "C MT V = 3^b d")
                        d = V // 3**b
                        ok(U != 0 and V != 0 and (U > 0) == (V > 0), "C MT U,V nonzero same sign")
                        ok(abs(d) * 3**r < 2**(M + 1), "C MT |d| < 2^{M+1} 3^-r")
                        g0 = gcd(abs(U), abs(V))
                        A, B, G = abs(U) // g0, abs(V) // g0, abs(g) // g0
                        ok(abs(g) % g0 == 0 and (A == B + G or B == A + G), "C MT primitive sum")
                        cs = max(A, B)
                        ok(gcd(A, B) == gcd(A, G) == gcd(B, G) == 1, "C MT pairwise coprime")
                        R = rad(A) * rad(B) * rad(G)
                        ok(R * g0 <= 6 * abs(a) * abs(d) * abs(g), "C MT rad <= 6|a d g|/g0")
                        ok(g0 * cs >= 2**M * abs(a), "C MT g0 c* >= 2^M |a|")
                        ok(R * 3**r <= 12 * 2**s * cs, "C MT rad/c* <= 12 2^s 3^-r")
                        ok(cs * 3**r < 2**(M + 1) * 3**b, "C MT c* < 2^{M+1} 3^{b-r}")
    # EffectiveBoundary section 1 (binary samples)
    for h in range(2, 9):
        q0 = next(q for q in range(1, 50) if 3**q > 2**h)
        for q in (q0, q0 + 1):
            for b in range(q, q + 4):
                for M in range(h, h + 6):
                    inv = pow(3, -b, 2**M)
                    Ns = [(-f * inv) % 2**M for f in range(2**h)]
                    ok(len(set(Ns)) == 2**h, "C EB samples distinct")
                    for f1, f2 in combinations(range(2**h), 2):
                        dist = abs(Ns[f1] - Ns[f2])
                        dist = min(dist, 2**M - dist)
                        if dist * 3**q >= 2**M:
                            continue
                        g = f1 - f2
                        a = centred(-g * inv, 2**M)
                        ok(a != 0 and abs(a) * 3**q < 2**M, "C EB 0 < |a| < 2^M 3^-q")
                        X = 3**b * a + g
                        ok(X % 2**M == 0, "C EB 3^b a + g = 2^M d")
                        d = X // 2**M
                        Y = 3**b * a
                        ok(Y != 0 and X != 0 and (Y > 0) == (X > 0), "C EB nonzero same sign")
                        ok(abs(d) < 2 * 3**(b - q), "C EB |d| < 2 3^{b-q}")
                        g0 = gcd(abs(Y), abs(X))
                        A, B, G = abs(Y) // g0, abs(X) // g0, abs(g) // g0
                        ok(abs(g) % g0 == 0 and (A == B + G or B == A + G), "C EB primitive sum")
                        cs = max(A, B)
                        ok(gcd(A, B) == gcd(A, G) == gcd(B, G) == 1, "C EB pairwise coprime")
                        R = rad(A) * rad(B) * rad(G)
                        ok(R * g0 <= 6 * abs(a) * abs(d) * abs(g), "C EB rad <= 6|a d g|/g0")
                        ok(R * abs(Y) <= 6 * abs(a * d * g) * cs, "C EB rad/c* <= 6|adg|/|3^b a|")
                        ok(R * 3**q < 12 * 2**h * cs, "C EB rad/c* < 12 2^h 3^-q")
                        ok(cs * 3**q < 2**(M + 1) * 3**b, "C EB c* < 2^{M+1} 3^{b-q}")


# ---------------------------------------------------------------- D
def part_D():
    p = 0.6309297535714574
    for t in range(6, 15):
        for J, r in ((2, 1), (3, 1), (2, 2), (3, 2)):
            shapes = {}
            for bits in product((0, 1), repeat=t):
                bits = list(bits)
                segs = segments(bits, J, r)
                if segs is None:
                    continue
                k = sum(bits)
                key, words = [k], []
                for idx, (u, v, b) in enumerate(segs):
                    w = tuple(bits[u:v])
                    words.append(w)
                    if idx < J:
                        (W, e, vv), _ = cut(list(w))
                        ok(w[-1] == 1 and sum(w) == r, "D piece ends at its r-th one")
                        key.append((len(w), e, vv))
                    else:
                        key.append((len(w), sum(w)))
                shapes.setdefault(tuple(key), []).append(tuple(words))
                # the last piece starts before n whenever k-(J-1)r > s (MT 2)
                for s in range(0, t):
                    if k - (J - 1) * r > s:
                        ok(segs[J - 1][0] < t - s, "D last piece starts before n")
                # EB: prefix count a_n > (J-1) r puts the (J-1)-th stop by n
                for n in range(1, t + 1):
                    if sum(bits[:n]) > (J - 1) * r:
                        ok(segs[J - 2][1] <= n, "D penultimate stop by n")
            ok(len(shapes) <= (t + 1)**(1 + 3 * J), "D shape count")
            for key, ws in shapes.items():
                proj = [sorted(set(w[i] for w in ws)) for i in range(J + 1)]
                size = 1
                for pr in proj:
                    size *= len(pr)
                ok(size == len(ws) == len(set(ws)), "D shape is a product set")
            # exponential sums factorise (complex floats), a few shapes
            for key, ws in list(shapes.items())[:6]:
                k = key[0]
                ex = ws[0]
                lens = [len(w) for w in ex]
                starts = [sum(lens[:i]) for i in range(J + 1)]
                cum = [sum(sum(w) for w in ex[:i + 1]) for i in range(J + 1)]
                for hfreq in (1, 3, 10):
                    total = 0
                    for w in ws:
                        bits = [bit for piece in w for bit in piece]
                        C = numerator(bits)
                        Z = Fr(C * pow(2, -t, 3**k) % 3**k, 3**k)
                        P = p**k * (1 - p)**(t - k)
                        total += P * cmath.exp(2j * cmath.pi * float(hfreq * Z % 1))
                    prod_ = 1
                    for i in range(J + 1):
                        u, b, M = starts[i], cum[i], t - starts[i]
                        y = Fr(hfreq * pow(2, -M, 3**b) % 3**b, 3**b)
                        Bi = 0
                        for piece in proj_of(ws, i):
                            qq = sum(piece)
                            Bi += p**qq * (1 - p)**(len(piece) - qq) * \
                                cmath.exp(2j * cmath.pi * float(numerator(list(piece)) * y % 1))
                        prod_ *= Bi
                    ok(abs(total - prod_) < 1e-9, "D sum over shape = product of piece sums")


def proj_of(ws, i):
    return sorted(set(w[i] for w in ws))


# ---------------------------------------------------------------- E
def part_E():
    for t in range(1, 41):
        k = next(k for k in range(t + 1) if 3**k >= 2**t)      # ceil(p t)
        # DP over prefixes staying positive: 3^{a_i} >= 2^i for all i <= t
        ways = {0: 1}
        for i in range(1, t + 1):
            new = {}
            for a, c in ways.items():
                for b in (0, 1):
                    if 3**(a + b) >= 2**i:
                        new[a + b] = new.get(a + b, 0) + c
            ways = new
        pos = ways.get(k, 0)
        ok(pos * t >= comb(t, k), "E positive words >= C(t,k)/t")
    # cycle lemma map, exhaustively
    for t in range(1, 17):
        k = next(k for k in range(t + 1) if 3**k >= 2**t)
        for ones in combinations(range(t), k):
            w = [1 if i in ones else 0 for i in range(t)]
            # running sum lambda a_i - i compared exactly via 3^{a_i} 2^{-i}
            vals = [Fr(1)]
            a = 0
            for i, b in enumerate(w):
                a += b
                vals.append(Fr(3**a, 2**(i + 1)))
            m = min(range(t + 1), key=lambda i: vals[i])
            rot = w[m:] + w[:m]
            aa, good = 0, True
            for i, b in enumerate(rot):
                aa += b
                good &= 3**aa >= 2**(i + 1)
            ok(good, "E rotation at a minimum is positive")
    # positive words halve, and best-translate H_t >= 2^-s C(t,k)/t
    for n, s in ((12, 1), (13, 1), (14, 1), (12, 0), (10, 0)):
        t = n + s
        k = next(k for k in range(t + 1) if 3**k >= 2**t)
        top = 2**t + 2**n
        halv, posw, term = [0] * (top + 1), [0] * (top + 1), [0] * (top + 1)
        for x in range(1, top + 1):
            y, a, h, pw = x, 0, True, True
            for i in range(1, t + 1):
                a += y & 1
                y = step(y)
                h &= 2 * y >= x
                pw &= 3**a >= 2**i
            ok(not pw or y >= x, "E positive word keeps T^t x >= x")
            halv[x], posw[x], term[x] = int(h), int(pw and a == k), int(2 * y >= x)
            ok(halv[x] >= posw[x] and term[x] >= halv[x], "E positive => halving => terminal")
        best, sw, sp, tot = 0, sum(halv[1:2**n + 1]), sum(posw[1:2**n + 1]), 0
        for start in range(1, 2**t + 1):
            if start > 1:
                sw += halv[start + 2**n - 1] - halv[start - 1]
                sp += posw[start + 2**n - 1] - posw[start - 1]
            best = max(best, sw)
            tot += sp
        ok(Fr(tot, 2**t) * 2**s * t >= comb(t, k), "E average positive-word count >= 2^-s C/t")
        ok(best * 2**s * t >= comb(t, k), "E best translate H_t >= 2^-s C(t,k)/t")


# ---------------------------------------------------------------- F
def part_F():
    xs = list(range(1, 4000)) + [10**15 + 37 * i for i in range(300)] + [3**60 + i for i in range(100)]
    for x in xs:
        y, a = x, 0
        for j in range(1, 41):
            a += y & 1
            y = step(y)
            c = 2**j * y - 3**a * x
            ok(0 <= c and c * 2**a <= 2**j * (3**a - 2**a), "F 0 <= c/2^j <= (3/2)^a - 1")
            for delta in (1, 2):
                if 3**a < 2**(j - delta):            # a_j < p(j - delta)
                    ok(Fr(y) < Fr(x, 2**delta) + Fr(3**a, 2**a), "F failed test: T^j x < x/2^delta + (3/2)^a")


# ---------------------------------------------------------------- G
def part_G():
    for n in range(5, 13):
        for s in (1, 2, 3):
            t = n + s
            for delta in (1, 2):
                for base in (0, 3, 2**t - 1, 10**18 + 11):
                    groups = {}
                    for x in range(base, base + 2**n):
                        y, a, fail = x, 0, None
                        for j in range(1, t + 1):
                            a += y & 1
                            y = step(y)
                            if j in (n, t) and fail is None and 3**a < 2**(j - delta):
                                fail = (j, a, y)
                        if fail:
                            groups.setdefault(fail[:2], []).append(fail[2])
                    ok(len(groups) <= 3 * n, "G at most 3n groups")
                    for (j, w), ys in groups.items():
                        span = max(ys) - min(ys)
                        # real span <= 3^w (2^n - 1)/2^j + (3/2)^w - 1
                        ok(span * 2**j * 2**w <= 3**w * (2**n - 1) * 2**w + 2**j * (3**w - 2**w),
                           "G image span (exact affine)")
                        ok((span + 1) * 2**j <= 3**w * 2**n + 3**j + 2**(j + 1),
                           "G at most 2^{n+lambda w-j} + (3/2)^j + 2 integers")
                        ok(3**w * 2**n * 2**delta < 2**n * 2**j, "G 2^{n+lambda w-j} < 2^{n-delta}")


for name, fn in (("A", part_A), ("B", part_B), ("C", part_C), ("D", part_D),
                 ("E", part_E), ("F", part_F), ("G", part_G)):
    t1 = time.time()
    fn()
    print(f"part {name} done in {time.time() - t1:.1f} s")
print()
for label in sorted(COUNT):
    print(f"{COUNT[label]:>9}  {label}")
print(f"\nAll {sum(COUNT.values())} assertions passed in {time.time() - T0:.1f} s.")
