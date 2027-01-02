"""Independent check of the steps behind the second reply on rStation post 245 (saving 0.03304).

Exact integers for the structure; floating point for the exponent and the Chernoff bounds.
Run: python3 -I split245.py
"""
import random
from fractions import Fraction
from math import ceil, comb, log2

random.seed(245)
ALPHA = log2(3)


def shortcut(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def odd_count(x, d):
    c = 0
    for _ in range(d):
        c += x & 1
        x = shortcut(x)
    return c


def tail(d, a):
    return Fraction(sum(comb(d, i) for i in range(max(a, 0), d + 1)), 2 ** d)


def params(L):
    d = (3 ** L).bit_length() - 1 - L           # floor(alpha L) - L
    R = ceil(d / ALPHA)
    while 3 ** R < 2 ** d:                       # guard against rounding
        R += 1
    return d, R


# 1. The decomposition at the checkpoint, for every odd start below 2^L.
for L in range(10, 17):
    d, R = params(L)
    assert 3 ** R >= 2 ** d and 3 ** (R - 1) < 2 ** d
    seen = 0
    for n in range(1, 2 ** L, 2):
        x, pos = n, []
        for t in range(L):
            if x & 1:
                pos.append(t)
            x = shortcut(x)
        j = len(pos)
        h = j - R
        if j < L - d or h < 1:
            continue
        D = [L - t for t in reversed(pos)]       # reversed partial sums, D[-1] = L
        b = D[h - 1]
        inv = lambda m: pow(2, -1, m)
        Zh = sum(3 ** i * pow(inv(3 ** j), D[i], 3 ** j) for i in range(h)) % 3 ** j
        z0 = Zh % 3 ** h
        assert x % 3 ** h == z0 and x < 3 ** j
        y = (x - z0) // 3 ** h
        assert 0 <= y < 3 ** R
        Zp = sum(3 ** i * pow(inv(3 ** R), D[h + i] - b, 3 ** R) for i in range(R)) % 3 ** R
        w = (Zh - z0) // 3 ** h
        assert y == (w + pow(inv(3 ** R), b, 3 ** R) * Zp) % 3 ** R      # affine permutation of Z'
        assert D[-1] - b == L - b and len(D) - h == R
        seen += 1
    print(f"1. L = {L}: d = {d}, R = {R}; checkpoint = z0 + 3^h y with y the stated affine image of Z', {seen} starts")

# 2. Eligible y: at most twice the binomial tail in proportion, whatever z0 is.
worst = Fraction(0)
for L in range(10, 17):
    d, R = params(L)
    for j in range(max(L - d, R + 1), L + 1):
        h = j - R
        bound = 2 * tail(d, L - j)
        for z0 in ([*range(3 ** h)] if h <= 3 else random.sample(range(3 ** h), 12)):
            ok = sum(odd_count(z0 + 3 ** h * y, d) >= L - j for y in range(3 ** R))
            assert Fraction(ok, 3 ** R) <= bound
            if bound:
                worst = max(worst, Fraction(ok, 3 ** R) / bound)
print(f"2. eligible y for L = 10..16: within twice the binomial tail for every z0 tried; largest ratio to the bound {float(worst):.4f}")

# 3. The elementary bounds used for the certificate.
u = lambda x: log2(x / (1 - x))
v = lambda x: log2(2 * (1 - x))
H = lambda x, k, m: k * u(x) + m * v(x)
G = lambda k, m: comb(m - 1, k - 1) / 2 ** m
for x in (0.51, 0.557, 0.6305, 0.683, 0.9):
    for m in range(1, 60):
        for k in range(1, m + 1):
            assert G(k, m) <= 2 ** (-H(x, k, m)) * (1 + 1e-12)
            assert float(tail(m, k)) <= 2 ** (-H(x, k, m)) * (1 + 1e-12)
print("3. G(k,m) and the fair upper tail are at most 2^(-H_x(k,m)) for all 1 <= k <= m < 60 at five values of x > 1/2")

# 4. The parameters and the constant.
lam, q = 201 / 500, 1261 / 2000
p = 1 - 2 ** (lam * v(q)) / 2                   # v(p) = lam v(q)
t = 2 ** (2 * u(p) / (1 - lam)); f = t / (1 + t)  # u(p) = (1 - lam) u(f) / 2
assert abs(v(p) - lam * v(q)) < 1e-13 and abs(u(p) - (1 - lam) * u(f) / 2) < 1e-13 and min(p, q, f) > 0.5
s = ALPHA - 1; r = s / (1 + s)
c = (1 - r) * u(p) + r * lam * u(q) + lam * v(q) + (1 - lam) / 2 * s * v(f)
print(f"4. p = {p:.6f}, f = {f:.6f}, r = {r:.6f}, c = {c:.10f}")
assert 0.0330415824 < c < 0.0330415825
for L in (10 ** 3, 10 ** 5):
    d, R = params(L)
    vals = []
    for _ in range(2000):
        j = random.randint(L - d, L); h = j - R
        b = random.randint(h, L - R)
        vals.append(H(p, h, b) + lam * H(q, R, L - b) + (1 - lam) / 2 * H(f, L - j, d) - c * L)
    print(f"   L = {L}: exponent minus cL over 2000 random (j, b) lies in [{min(vals):.4f}, {max(vals):.4f}]")
    assert max(vals) - min(vals) < 1e-6 and abs(vals[0]) < 3
