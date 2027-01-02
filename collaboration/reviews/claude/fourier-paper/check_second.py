"""Independent checks for the issue 65 manuscript (Claude, second reading). Shares no code with the supplement."""
from fractions import Fraction as Fr
from itertools import product
from math import log, ceil, sqrt
import random

def Fb(b, t): return -((-(3 ** b) * t) // 2)
BITS = {"A": (1, 1, 0), "B": (1, 0, 1)}
def Fw(word, t):
    for L in word:
        for b in BITS[L]: t = Fb(b, t)
    return t

# 1. shortcut map, the two updates and the n = 9 example
def T(x): return x // 2 if x % 2 == 0 else (3 * x + 1) // 2
def triple(x):
    p = []
    for _ in range(3): p.append(x % 2); x = T(x)
    return tuple(p), x
for x in range(1, 4000):
    p, y = triple(x)
    assert (p == (1, 1, 0)) == (x % 8 == 3) and (p == (1, 0, 1)) == (x % 8 == 1)
    if p == (1, 1, 0): assert 8 * y == 9 * x + 5
    if p == (1, 0, 1): assert 8 * y == 9 * x + 7
assert triple(9) == ((1, 0, 1), 11) and triple(11) == ((1, 1, 0), 13) and triple(13)[0] == (1, 0, 0)
assert Fr(sum(Fw("A", t + 1) > Fw("A", t) for t in range(11)), 11) == Fr(10, 11)
assert [t for t in range(11) if Fw("A", t + 1) == Fw("A", t)] == [7]
print("1 updates, residues and the n=9 example: ok")

# 2. values on 0..10 and the transition table
assert [Fw("A", t) for t in range(11)] == [0, 2, 3, 4, 5, 6, 7, 9, 9, 11, 12]
assert [Fw("B", t) for t in range(11)] == [0, 2, 3, 5, 5, 6, 8, 9, 9, 11, 12]
def row(L, ln):
    c = [0, 0, 0, 0]
    for t in range(8): c[min(3, Fw(L, t + ln) - Fw(L, t))] += 1
    return c
assert (row("A", 1), row("A", 2), row("B", 1), row("B", 2)) == ([1, 5, 2, 0], [0, 0, 6, 2], [2, 3, 3, 0], [0, 2, 2, 4])
assert row("A", 3) == row("B", 3) == [0, 0, 0, 8]
for L in "AB":
    for t in range(200):
        assert Fw(L, t + 8) == Fw(L, t) + 9
        for ln in range(3, 12): assert Fw(L, t + ln) - Fw(L, t) >= 3
print("2 values, table, period and the length-three rule: ok")

# 3. Proposition 3 by direct enumeration of residues (no matrices)
U = lambda h: 2 * 6 ** h - 5 ** h
assert [U(h) for h in range(6)] == [1, 7, 47, 307, 1967, 12427]
for h in range(0, 6):
    best, arg = -1, None
    for w in product("AB", repeat=h):
        n = sum(1 for t in range(8 ** h) if 1 <= Fw(w, t + 1) - Fw(w, t) <= 2)
        if n > best: best, arg = n, "".join(w)
        assert Fw(w, 5 + 8 ** h) == Fw(w, 5) + 9 ** h
    assert best == U(h) and arg == "A" * h, (h, best, arg)
print("3 unresolved classes through five blocks: maximum U_h, attained at A^h: ok")

# 4. Proposition 4 with samples up to three periods, every truncation level; and the 5 x^-beta corollary
beta = log(4 / 3) / log(8)
worst = 0.0; n4 = 0
for k in range(0, 5):
    for w in product("AB", repeat=k):
        per = 8 ** k
        ind = [1 if Fw(w, t + 1) > Fw(w, t) else 0 for t in range(per)]
        q = Fr(sum(ind), per); run = 0
        for x in range(1, 3 * per + 1):
            run += ind[(x - 1) % per]
            gap = abs(run - x * q)
            for h in range(0, k + 1):
                assert gap <= 2 * sum(U(i) for i in range(h)) + (U(h) * (1 + Fr(x, 8 ** h)) if h < k else 0)
                n4 += 1
            worst = max(worst, float(gap) / x * x ** beta)
assert worst < 5
print(f"4 partial periods: {n4} comparisons (x to three periods, through four blocks); largest |a-q| x^beta = {worst:.4f} < 5: ok")

# 5. the two affine maps: invariant region, weighted contraction, separation
PA = lambda u, v: ((5 * u + 2 * v) / 8, (6 * v + 2) / 8)
PB = lambda u, v: ((3 * u + 3 * v) / 8, (2 * u + 2 * v + 4) / 8)
inside = lambda u, v: Fr(1, 2) <= u <= Fr(2, 3) and Fr(5, 6) <= v <= 1 and 2 * u - v >= Fr(1, 6)
for u, v in [(Fr(1, 2), Fr(5, 6)), (Fr(2, 3), Fr(5, 6)), (Fr(2, 3), Fr(1)), (Fr(7, 12), Fr(1))]:
    assert inside(u, v) and inside(*PA(u, v)) and inside(*PB(u, v))
for M in (((5, 2), (0, 6)), ((3, 3), (2, 2))):
    assert max(max(abs(M[0][0] * u + M[0][1] * v) / 2, abs(M[1][0] * u + M[1][1] * v)) for u in (-2, 2) for v in (-1, 1)) <= 6
random.seed(65)
def tail(word):   # limit pair for word followed by A^infinity, exact enough: 400 more A's from the region's corner
    u, v = Fr(1, 2), Fr(5, 6)
    for _ in range(400): u, v = PA(u, v)
    for L in reversed(word): u, v = (PA if L == "A" else PB)(u, v)
    return u, v
sep = 1; lag_ok = True
for _ in range(300):
    w = [random.choice("AB") for _ in range(random.randint(0, 30))]
    u, v = tail(w); sep = min(sep, (2 * u - v) / 8)
    ua, ub = tail(["A"] + w)[0], tail(["B"] + w)[0]
    assert ua - ub == (2 * u - v) / 8 >= Fr(1, 48)
    qu, qv = Fr(1), Fr(1)                      # the full-period test starts at (1,1)
    for L in reversed(w): qu, qv = (PA if L == "A" else PB)(qu, qv)
    assert abs(qu - u) <= Fr(3, 4) ** len(w) / 2 + Fr(1, 10 ** 40)
print(f"5 invariant region, 3/4 contraction, separation >= 1/48 (least seen {float(sep):.5f}), lag (3/4)^j/2: ok")

# 6. the multiplier: exact Chebyshev expansion and the scalar inequalities of sections 3, 4 and 6
d, rho = 140, Fr(7, 8)
def mul_y(p):     # multiply a Laurent polynomial (dict power -> coefficient) by y = (z + 1/z)/(2 rho) - 1/(8 rho)
    out = {}
    for k, c in p.items():
        for dk, f in ((1, 1 / (2 * rho)), (-1, 1 / (2 * rho)), (0, -1 / (8 * rho))):
            out[k + dk] = out.get(k + dk, 0) + c * f
    return out
t0, t1 = {0: Fr(1)}, mul_y({0: Fr(1)})
for _ in range(d - 1):
    nx = {k: 2 * c for k, c in mul_y(t1).items()}
    for k, c in t0.items(): nx[k] = nx.get(k, 0) - c
    t0, t1 = t1, nx
p = {k - d: 2 * rho ** d * c for k, c in t1.items()}
assert min(p) == -280 and max(p) == 0 and p[0] == 1
l1 = sum(abs(c) for c in p.values())
sup = 2 * ((9 + sqrt(32)) / 8) ** d
assert l1 < 2 ** 150 and sup < 2 ** 141 and 281 * 2 ** 141 < 2 ** 150
a = 2 * float(rho) ** d; b = d + d * d / float(rho); c = d * d + (2 * d + 1) * d * d / float(rho) + d ** 4 / float(rho) ** 2
assert a * (100000 + 120 * b + c) < 10 and 2 * a * (61 + b) < 1 / 1024 and 10 / sqrt(2 ** 32) < 1 / 4096
s1 = lambda t: 30 * t * t * (1 - t) ** 2; s2 = lambda t: 60 * t - 180 * t * t + 120 * t ** 3
g = [i / 10000 for i in range(10001)]
assert 32 * max(map(s1, g)) <= 60 and 1024 * max(abs(s2(t)) for t in g) + 32 * max(map(s1, g)) < 100000
assert -23 / 32 < -sqrt(2) / 2 and (-3 / 4 - 1 / 8) / float(rho) == -1
assert 2 ** -10 + 2 ** 150 * (2 * (7 / 8) ** (32768 // 20) + 0.75 ** 420) < 1 / 512
assert 1 / 128 + 1 / 512 < 1 / 48 - (1 / 128 + 1 / 512) and 1 / 256 + 1 / 512 < 1 / 96
assert 8 * (8 / 9) ** 20 < 7 / 8 and log(9 / 8) / log(8) < 0.25 and (1 / 256 - 1 / 4096) >= 2 ** -9
assert abs(14 / 5 + 2 - 4.8) < 1e-12 and (14 / 5) * 8 ** (beta - 1) + 2 * 8 ** beta < 5
assert Fr(13, 3) == 2 * 3 - Fr(5, 3) and abs(sum(U(k) / 8 ** k for k in range(1, 400)) - 13 / 3) < 1e-12
print(f"6 multiplier: p_0 = 1, frequencies -280..0, sum|p| = 2^{log(float(l1), 2):.1f} < 2^150, sup bound 2^{log(sup, 2):.1f} < 2^141, ||E''|| bound {a * (100000 + 120 * b + c):.3f} < 10, ||E||_A bound {2 * a * (61 + b):.3e} < 1/1024: ok")

# 7. one class of starts for each word; least starts; a shared word forces divisibility; growth bound
cnt = 0
for L in range(1, 5):
    for w in product("AB", repeat=L):
        starts = [n for n in range(1, 2 * 8 ** L + 1) if all(False for _ in ())]
        ok = []
        for n in range(1, 2 * 8 ** L + 1):
            x = n; good = True
            for j, letter in enumerate(w):
                if x % 8 != (3 if letter == "A" else 1): good = False; break
                assert x + 7 <= (n + 7) * Fr(9, 8) ** j
                x = (9 * x + (5 if letter == "A" else 7)) // 8
            if good: ok.append(n)
        assert len(ok) == 2 and ok[1] - ok[0] == 8 ** L
        cnt += 1
N = 6; small = 0
for w in product("AB", repeat=2 * N):
    r = 0; mod = 1
    for letter in w:                               # solve for the class step by step
        for lift in range(8):
            n = r + lift * mod; x = n; good = True
            for l2 in w[: (mod.bit_length() - 1) // 3 + 1]:
                if x % 8 != (3 if l2 == "A" else 1): good = False; break
                x = (9 * x + (5 if l2 == "A" else 7)) // 8
            if good: r = n; break
        mod *= 8
    m = r if r > 0 else mod
    small += m <= 8 ** N
assert small <= 2 ** N
print(f"7 one class modulo 8^L for each of {cnt} words through four blocks; of the 4^{N} words of length {2*N}, {small} have least start <= 8^{N} (at most 2^{N}): ok")
