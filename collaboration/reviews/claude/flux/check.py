"""Independent checks for the second review of astra-31/flux.md (Claude, 1 January 2027).

Written from the note's definitions, without reading flux.py. Exact rationals throughout.
Run: python3 -I check.py
"""
from fractions import Fraction as F
from math import log


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def table(B):
    """m_B(x), M_B(x) for x <= B, and the least-ancestor classes, by following every start inside [1, B]."""
    m = {x: x for x in range(1, B + 1)}
    M = {x: F(1) for x in range(1, B + 1)}
    for a in range(1, B + 1):
        x, G, seen = a, F(1), {a}
        while True:
            y = T(x)
            if y > B or y in seen:
                break
            G *= F(1, 2) if x % 2 == 0 else F(3, 2)
            seen.add(y)
            if a < m[y]:
                m[y] = a
            if G > M[y]:
                M[y] = G
            x = y
    return m, M


def r(x):
    return F(1) if x % 2 == 0 else F(3 * x, 3 * x + 1)


def sign(x, Y):
    return (1 if x <= Y else 0) - (1 if T(x) <= Y else 0)


def cells(values):
    return sorted({v for v in values if 0 < v <= 1})


def N_at(t, Y, B, m, M):
    return sum(sign(x, Y) for x in range(1, B + 1) if F(M[x], x) < t <= F(1, m[x]))


ok = True

# 1. The example at Y = 6.
m, M = table(6)
ex1 = (F(M[5], 5), F(1, m[5]))
m, M = table(8)
ex2 = (F(M[8], 8), F(1, m[8]))
print("example Y=6:", ex1, ex2, "expected (3/10, 1/3) and (9/32, 1/3)")
ok &= ex1 == (F(3, 10), F(1, 3)) and ex2 == (F(9, 32), F(1, 3))

# 2. The net at Y = 100, p = 1, for two caps.
for B in (100, 10000):
    m, M = table(B)
    out = sum(F(1, m[x]) - F(M[x], x) for x in range(1, B + 1) if sign(x, 100) == 1)
    back = sum(F(1, m[x]) - F(M[x], x) for x in range(1, B + 1) if sign(x, 100) == -1)
    print(f"Y=100 B={B}: out {float(out):.8f} in {float(back):.8f} net {float(out - back):.8f}")

# 3. (6), (7), |N| <= floor(1/t) and the class bound (12), on every threshold cell, for 1 <= Y <= B <= 40.
worst = 0
for B in range(1, 41):
    m, M = table(B)
    g = {x: F(M[x], x) for x in m}
    w = {x: F(1, m[x]) for x in m}
    ts = cells(list(g.values()) + list(w.values()) + [r(x) * g[x] for x in m])
    classes = {}
    for x in m:
        classes.setdefault(m[x], []).append(x)
    for t in ts:
        d = {x: 1 if g[x] < t <= w[x] else 0 for x in m}
        P = {x: 1 if r(x) * g[x] < t <= g[x] else 0 for x in m}
        A = {z: sum(d[x] + P[x] for x in m if T(x) == z) - d[z] for z in m}
        ok &= all(v >= 0 for v in A.values())
        ok &= sum(P.values()) <= int(1 / t)
        for Y in range(1, B + 1):
            N = sum(sign(x, Y) * d[x] for x in m)
            lhs = sum(P[x] for x in m if T(x) <= Y) - sum(A[z] for z in m if z <= Y)
            ok &= N == lhs                                            # (6)
            ok &= -sum(P[x] for x in m if T(x) > Y) <= N <= sum(P[x] for x in m if T(x) <= Y)   # (7)
            for a, xs in classes.items():
                Na = sum(sign(x, Y) * d[x] for x in xs)
                ok &= abs(Na) <= sum(P[x] for x in xs)                # (12)
                worst = max(worst, abs(Na))
        ok &= all(d[a] == 0 for a in classes)                         # d_B(a, t) = 0 at a class's start
print("(6), (7), (12), A >= 0, total P <= floor(1/t): all cells, 1 <= Y <= B <= 40:", "pass" if ok else "FAIL",
      "| largest |N_a| seen:", worst)

# 4. (2) with no unbounded component below 1/t: N_{Y,B}(t) = 0 for t >= 1/20 once Y >= 80, for several caps.
zero = True
for Y in (80, 200):
    for B in (Y, 2 * Y, 10 * Y, 50 * Y):
        m, M = table(B)
        near = [x for x in range(1, min(B, 2 * Y) + 1) if sign(x, Y) != 0]
        ts = cells([F(M[x], x) for x in near] + [F(1, m[x]) for x in near] + [F(1, 20), F(1)])
        for t in ts:
            if t >= F(1, 20):
                zero &= sum(sign(x, Y) for x in near if F(M[x], x) < t <= F(1, m[x])) == 0
print("(2): N_{Y,B}(t) = 0 for all t >= 1/20 at Y = 80, 200 and B = Y, 2Y, 10Y, 50Y:", "pass" if zero else "FAIL")
ok &= zero

# 5. The one-edge family of section 5 at B = Y.
for Y in (1024, 4096, 65536):
    aa = [a for a in range(Y // 2 + 1, (2 * Y - 1) // 3 + 1) if a % 12 == 3]
    if Y <= 4096:
        m, M = table(Y)
        for a in aa:
            z = (3 * a + 1) // 2
            ok &= m[z] == a and F(M[z], z) == F(3, 3 * a + 1) and sign(z, Y) == 1
    print(f"section 5, Y={Y}: {len(aa)} starts, sum of log(1+1/(3a)) = {sum(log(1 + 1 / (3 * a)) for a in aa):.8f};"
          f" limit {log(4 / 3) / 36:.8f}")

# 6. The family of section 6.3 at B = Y = 16384.
Y = 16384
m, M = table(Y)
counts = []
for k in range(1, 8):
    zs = [z for z in range(3 * Y // 4 + 1, Y + 1) if z % (2 * 3 ** k) == 2 * 3 ** k - 1]
    for z in zs:
        x = (2 * z - 1) // 3
        g, w = F(M[z], z), F(1, m[z])
        ok &= 3 * x + 1 == 2 * z and sign(z, Y) == 1 and g >= F(3, 2) ** k / z and g <= (1 - F(1, 2 * z)) * w
    counts.append(len(zs))
print("section 6.3, Y=16384: counts", counts, "against Y/(8*3^k):", [round(Y / (8 * 3 ** k), 1) for k in range(1, 8)])

# 7. (5): the count of x <= X with a start at most R, against X (R/X)^(1/40).
X = 200000
for R in (10, 100, 1000, 10000):
    seen = set()
    for a in range(1, R + 1):
        x, steps = a, 0
        while x >= a or steps == 0:
            if x <= X:
                seen.add(x)
            x, steps = T(x), steps + 1
            if x == a or steps > 10000:
                break
        # the orbit has fallen below a (or closed up): the rest lies on a smaller start's orbit
    print(f"(5): X={X} R={R}: {len(seen)} values; X (R/X)^(1/40) = {X * (R / X) ** (1 / 40):.0f}")

print("ALL EXACT CHECKS PASS" if ok else "SOME CHECK FAILED")
