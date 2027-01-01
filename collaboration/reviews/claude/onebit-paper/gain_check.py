"""Second-review check of Part I §1.1 of the one-bit paper (average accuracy gain at date 70), written without
the supplement's margins.py or margins_check.py. The only shared input is the 16 recorded counts (split.txt).

Checks: U_{r+1} <= 2 U_r; the greedy cover against an exact knapsack optimum for budgets to 20,000; the closed
recurrence for partial sums of the radius against direct sums to 200,000; the labels from the map itself;
then the table's four entries, the radii quoted in §1, disjointness of the blocks and the transcript's rounded
gains. Run: python3 -I -B gain_check.py"""
import pathlib, sys
from fractions import Fraction

SUPP = pathlib.Path(__file__).resolve().parents[3] / "onebit-paper/supplement"
line = next(l for l in (SUPP / "split.txt").read_text().splitlines() if l.startswith("bins 70 "))
n, k, _, d, u, *H = map(int, line.split()[1:])
assert (n, k, d, u) == (70, 45, 0, 0) and len(H) == 16
B, ok = 2**n, True

# positive prefixes: P[r][a] words of length r with a ones and 3^(ones) > 2^(length) at every nonempty prefix
P = [{0: 1}]
for r in range(1, n + 1):
    cur = {}
    for a, c in P[-1].items():
        for a2 in (a, a + 1):
            if 3**a2 > 2**r:
                cur[a2] = cur.get(a2, 0) + c
    P.append(cur)
U = [sum(c for a, c in P[r].items() if max(0, k - n + r) <= a <= k) for r in range(n + 1)]
N = U[n]
ok &= N == sum(H) == 315356241137505268 and all(0 < U[r + 1] <= 2 * U[r] for r in range(n))


def radius(z):  # descending greedy
    out = 0
    for r in range(n, -1, -1):
        q, z = divmod(z, U[r])
        out += q << r
    return out


LIM = 20000  # exact optimum of the cover problem by dynamic programming
best = [0] * (LIM + 1)
for z in range(1, LIM + 1):
    best[z] = max((1 << r) + best[z - U[r]] for r in range(n + 1) if U[r] <= z)
ok &= all(best[z] == radius(z) for z in range(LIM + 1))
print("greedy equals the exact optimum for every budget to", LIM, ":", all(best[z] == radius(z) for z in range(LIM + 1)))


def S(z, r=n):  # sum of radius(j), j = 0..z, by the recurrence of §1.1, iteratively on r
    total, mult = 0, [(1, z)]  # pairs (multiplicity, budget) at the current level
    for r in range(n, -1, -1):
        nxt = {}
        for m, zz in mult:
            if zz < 0:
                continue
            q, t = divmod(zz, U[r])
            total += m * ((U[r] * q * (q - 1) // 2 + q * (t + 1)) << r)
            if q:
                nxt[U[r] - 1] = nxt.get(U[r] - 1, 0) + m * q
            nxt[t] = nxt.get(t, 0) + m
        mult = [(m, zz) for zz, m in nxt.items()]
    return total


run, good = 0, True
for z in range(200001):
    run += radius(z)
    if z % 997 == 0 or z < 300:
        good &= S(z) == run
ok &= good
print("recurrence equals direct sums at 500 budgets to 200,000:", good)


def T(y):
    return y // 2 if y % 2 == 0 else (3 * y + 1) // 2


def label(y):  # +1 when at most one of the next three steps is odd (the four labels that drop), from the map itself
    odd, y = 0, y + 8 * 1000  # a large representative of the residue
    for _ in range(3):
        odd += y % 2; y = T(y)
    return 1 if odd <= 1 else -1


ok &= [label(y) for y in range(8)].count(1) == 4
want = {1: (27015423700, 1609071225643166800, 54), 3: (17822500124, 614683189911293144, 6),
        5: (17822500124, 614683189911293144, 4), 7: (27015423700, 1609071225643166800, 7)}
radii = {}
for w in (1, 3, 5, 7):
    ends = score = 0
    for j in range(8):
        D = [sum(H[8 * b + q] * sum(label(3**k * (j - q + i) % 8) for i in range(w)) for q in range(8)) for b in (0, 1)]
        if D[0] * D[1] >= 0:
            continue
        v = min(abs(D[0]), abs(D[1]))
        R = radius((v - 1) // 2)
        radii[(w, j)] = R
        ok &= 4 + 2 * R <= B
        ends += 4 + 2 * R
        score += 4 * v + 2 * S((v - 1) // 2) + 2 * S((v - 2) // 2)   # sum over levels a = 1..v of 4 + 2 R((v-a)//2)
    rounded = Fraction(score, 8 * B * w * N) * 10**23 // 1
    good = (ends, score, rounded) == want[w]
    ok &= good
    print(f"w={w}: endpoints {ends:,}  score {score:,}  floor(1e23 gain) {rounded}  {'matches the table' if good else 'MISMATCH'}")
quoted = radii.get((1, 5)) == 8624149088 and radii.get((3, 6)) == 4756474208 and 4 + 2 * 4756474208 == 9512948420
ok &= quoted
print("radii quoted in §1 (centres 5B at w=1, 6B at w=3) and the 9,512,948,420 block:", quoted)
print("winning centres:", sorted(radii))
print("ALL OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
