"""Claude's check of the numbers stated in the frozen release manuscript of Paper 5
(first-drop/paper5/release/manuscript.md, a77b3b33...). Independent of Astra's checkers."""
from fractions import Fraction as Fr
from itertools import product
import math

ok = []
def check(name, cond):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)

T = lambda x: x // 2 if x % 2 == 0 else (3 * x + 1) // 2
g = math.log2(3)

# Section 1: the opening example
def run(x, steps):
    bits, y = [], x
    for _ in range(steps):
        bits.append(y % 2); y = T(y)
    return bits
def tau(x, cap=60):
    y = x
    for t in range(1, cap):
        y = T(y)
        if y < x: return t
    return math.inf
surv = [x for x in range(232, 1256) if tau(x) > 10]
check("1: 64 of 1,024 starts survive ten steps", len(surv) == 64 and len(range(232, 1256)) == 1024)
def accuracy(key):
    cells = {}
    for x in surv:
        cells.setdefault(key(x), []).append(tau(x) <= 13)
    return sum(max(v.count(True), v.count(False)) for v in cells.values())
cnt = lambda x: sum(run(x, 10))
check("1: count alone 47", accuracy(cnt) == 47)
check("1: count and last bit 47", accuracy(lambda x: (cnt(x), run(x, 10)[-1])) == 47)
check("1: count and last two bits 50", accuracy(lambda x: (cnt(x), tuple(run(x, 10)[-2:]))) == 50)
tab = {s: [0, 0] for s in product((0, 1), repeat=2)}
for x in surv:
    if cnt(x) == 7:
        tab[tuple(run(x, 10)[-2:])][0 if tau(x) <= 13 else 1] += 1
check("1: table at seven odd steps", [tab[s] for s in ((0,0),(0,1),(1,0),(1,1))] == [[4,2],[8,4],[5,7],[0,0]] and sum(sum(v) for v in tab.values()) == 30)
gain = {}
for c in set(map(cnt, surv)):
    sub = [x for x in surv if cnt(x) == c]
    a = sum(tau(x) <= 13 for x in sub); one = max(a, len(sub) - a)
    cells = {}
    for x in sub: cells.setdefault(tuple(run(x, 10)[-2:]), []).append(tau(x) <= 13)
    gain[c] = sum(max(v.count(True), v.count(False)) for v in cells.values()) - one
check("1: gains of two at count 7 and one at count 8", gain.get(7) == 2 and gain.get(8) == 1 and sum(gain.values()) == 3)

# Section 2: labels at a tie, barriers k, k+1, k+2, k+2
def label(y):
    a = run(y, 3)
    return 1 if sum(a) < 2 else -1
check("2: labels (1,-1,1,-1,1,1,-1,-1)", tuple(label(y) for y in range(8)) == (1,-1,1,-1,1,1,-1,-1))
check("2: Q = 32M", all(8 * 2**n == 32 * 2**(n - 2) for n in range(2, 40)))
check("2: theta > 1 gives 3^(k-1) > 2^(n-1) and 3^(k-1)/2^m > 8/3", 2**(2 - g) > 1 and 2**(3 - g) > Fr(8, 3))

# Section 3: stage sizes, offsets and counts
sizes = [33,100,192,64,384,156,164,32,80,80,32,96,112,16,33]
check("3: stage sizes cover -32..1541 (1,574 endpoints)", sum(sizes) == 1541 + 32 + 1 and len(sizes) == 15)
D = (0,100,292,356,740,896,1060,1092,1172,1252,1284,1380,1492,1508)
check("3: 14 offsets in -32..1540, 1,573 starts, 1,559 excluded", len(D) == 14 and len(range(-32, 1541)) == 1573 and 1573 - 14 == 1559)
gaps = [D[i+1] - D[i] for i in range(13)]
check("3: stage sizes between departures match the offsets", sizes[1:14] == gaps)
check("1.1: 32*16^283 = 2^1137", 32 * 16**283 == 2**1137)

# Sections 4-5: constants
H, F = 55818, 35218
check("4: 3^118 > 2^187 and 3^15 < 2^24", 3**118 > 2**187 and 3**15 < 2**24)
check("4: 1053 = 3^4 * 13", 1053 == 81 * 13)
check("5: 126797/80000 < log2 3 < 1539/971 by integer powers", 3**80000 > 2**126797 and 3**971 < 2**1539)
check("5: 9p = 8k - 5n - 2628 - (8f - 5t)", 8*2 + 10 - 8*F + 5*H == -2628)
check("5: 9q = 118n - 187k - 1368 - (118t - 187f)", -118*2 - 118*H - 187*2 + 187*F == -1368)
check("5: 8/gamma - 5 > 73/1539 and 118 - 187/gamma > 2046/126797", Fr(8*971, 1539) - 5 == Fr(73, 1539) and 118 - Fr(187*80000, 126797) == Fr(2046, 126797))
n0 = 110000
check("5: 9p bound exceeds 9*282 at n = 110000", Fr(73, 1539)*n0 - 2673 > 9*282)
lb_q = Fr(2046, 126797)*n0 - 187*(3 - Fr(126797, 80000)) - 1368 - 79
check(f"5: 9q bound exceeds 63 at n = 110000 (it is {float(lb_q):.3f})", lb_q > 63)
check("5: 8 theta / gamma > 5 for theta > 1", 8 / g > 5)
check("5: 118 = 1 mod 9", 118 % 9 == 1)

# Section 7: the phase table and the density
cuts = sorted([0, 2 - g, 4 - 2*g, 1, 3 - g, g])
check("7: cutpoints in increasing order 0, 2-g, 4-2g, 1, 3-g, g", cuts == [0, 2 - g, 4 - 2*g, 1, 3 - g, g])
rows = []
for lo, hi in zip(cuts, cuts[1:]):
    th = (lo + hi) / 2
    beta = [math.ceil((j - th) / g) for j in range(1, 5)]
    def drops(e, h):
        c = 0
        for w in product((0, 1), repeat=h):
            a = 0; d = False
            for j in range(h):
                a += w[j]
                if e + a < beta[j]: d = True; break
            c += d
        return c
    rows.append((tuple(beta), tuple(drops(e, 3) for e in range(3)), tuple(drops(e, 4) for e in range(3)), drops(3, 4)))
want = [((1,2,2,3),(6,2,0),(13,6,1)), ((1,1,2,3),(5,1,0),(12,5,1)), ((1,1,2,2),(5,1,0),(10,2,0)), ((0,1,2,2),(4,1,0),(8,2,0)), ((0,1,1,2),(2,0,0),(6,1,0))]
check("7: the table, rows in theta order", [r[:3] for r in rows] == want)
check("7: higher counts never drop", all(r[3] == 0 for r in rows))
check("7: only the fourth row (theta in (1, 3-g)) is a tie: 4 of 8", [r[1][0] == 4 for r in rows] == [False, False, False, True, False])
check("7: density (2-g)/g = 2 log3 2 - 1 = 0.26186", abs((2 - g)/g - (2*math.log(2)/math.log(3) - 1)) < 1e-15 and round((2 - g)/g, 5) == 0.26186)

print(f"{sum(ok)}/{len(ok)} pass")
