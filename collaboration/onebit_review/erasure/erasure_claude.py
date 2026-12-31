"""Claude's independent checks of erasure.md section 3 (written from the text, not from Astra's code).

1. The constants in (3): lambda, d and the log-coefficient 1/(4d).
2. The deterministic obstruction (4): for random visible histograms K and H and the least M allowed by (4),
   the refill G = 21H - K + q1 + r e_0 is a nonnegative integer vector of mass M and leaves no strict win
   at any grid point, for every odd multiplier g and every odd width w.
3. Family counts at ties: type-one and type-two roots are a positive fraction of N; the displacement
   counts A_r obey A_r <= C N (1+r)(1-alpha)^r; and log2(M/sqrt N) - [(1/4) log2 n - d(L - lambda n)] stays
   bounded for L near lambda n.
"""
import math, random

ALPHA = math.log(2) / math.log(3)
ELL = [1, -1, 1, -1, 1, 1, -1, -1]

def H2(x):
    return -x * math.log2(x) - (1 - x) * math.log2(1 - x)

def phi(x):
    return (1 - x) * H2(ALPHA / (1 - x))

# 1. constants
lo, hi = 1e-12, 1 - ALPHA - 1e-12
target = H2(ALPHA) / 2
for _ in range(200):
    mid = (lo + hi) / 2
    if phi(mid) > target:      # phi decreases on (0, 1-alpha)
        lo = mid
    else:
        hi = mid
lam = (lo + hi) / 2
d = -math.log2(1 - ALPHA / (1 - lam))
h = 1e-7
d_numeric = -(phi(lam + h) - phi(lam - h)) / (2 * h)
print(f"1. lambda = {lam:.10f}  d = {d:.10f}  (numerical -phi' = {d_numeric:.8f})  1/(4d) = {1/(4*d):.5f}")
assert abs(lam - 0.2494434671) < 1e-9 and abs(d - 2.6494203581) < 1e-9 and abs(d - d_numeric) < 1e-5

# 2. deterministic obstruction (4)
def F(g, w):
    return [[sum(ELL[(g * (i - j + hh)) % 8] for hh in range(w)) for i in range(8)] for j in range(8)]

def norm_circ(Z):
    mean = sum(Z) / 8
    return max(abs(z - mean) for z in Z)

rng = random.Random(20261231)
trials = 0
for trial in range(20000):
    scale = rng.choice([3, 30, 3000])
    K = [rng.randint(0, scale) for _ in range(8)]
    Hh = [rng.randint(0, scale) for _ in range(8)]
    M = math.ceil(8 * (norm_circ(K) + 21 * norm_circ(Hh)) + 7) + rng.randint(0, 20)
    total = M - 21 * sum(Hh) + sum(K)
    q, r = divmod(total, 8)
    G = [21 * Hh[j] - K[j] + q + (r if j == 0 else 0) for j in range(8)]
    assert sum(G) == M and min(G) >= 0, (K, Hh, M, G)
    for g in (1, 3, 5, 7):
        for w in (1, 3, 5, 7):
            Fm = F(g, w)
            for i in range(8):
                D0 = sum((K[j] + G[j]) * Fm[j][i] for j in range(8))
                D1 = sum(Hh[j] * Fm[j][i] for j in range(8))
                assert D0 * D1 >= 0, (g, w, i, D0, D1)
    trials += 1
print(f"2. obstruction (4): {trials} random grids, all 16 (g, w) pairs, no strict win; G >= 0 with mass M")

# 3. counts at ties
def cbar(i):
    c = max(0, int(i * ALPHA) - 2)
    p, t = 3 ** c, 1 << i
    while p < t:
        p *= 3
        c += 1
    return c

NMAX = 1200
cs = [cbar(j) for j in range(NMAX + 2)]

def lg(v):
    if v == 0:
        return float("-inf")
    s = max(0, v.bit_length() - 60)
    return math.log2(v >> s) + s

rows = {}          # rows[m] = {a: log2 P_{m,a}}
row = {0: 1}
rows[0] = {0: 0.0}
for j in range(NMAX):
    new = {}
    for a, v in row.items():
        for b in (0, 1):
            if a + b >= cs[j + 1]:
                new[a + b] = new.get(a + b, 0) + v
    row = new
    rows[j + 1] = {a: lg(v) for a, v in row.items()}

def P(m, a):
    return rows.get(m, {}).get(a, float("-inf"))

def is_tie(n):
    k = cs[n]
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)

ties = [n for n in range(40, NMAX + 1) if is_tie(n)]
t1, t2, ar, excess = [], [], [], []
for n in ties:
    k = cs[n]
    lN = P(n - 1, k - 1)
    t1.append(2 ** (P(n - 3, k - 2) - lN))
    t2.append(2 ** (P(n - 4, k - 2) - lN))
    ar.append(max(2 ** (P(n - 1 - r, k - 1) - lN) / ((1 + r) * (1 - ALPHA) ** r) for r in range(0, 60)))
    if n >= 200:
        for L in range(int(lam * n) - 15, int(lam * n) + 16):
            lM = P(n - L, k)
            excess.append(lM - lN / 2 - (0.25 * math.log2(n) - d * (L - lam * n)))
print(f"3. {len(ties)} ties in [40, {NMAX}]")
print(f"   type-one roots / N in [{min(t1):.4f}, {max(t1):.4f}];  type-two roots / N in [{min(t2):.4f}, {max(t2):.4f}]")
print(f"   max over r<60 of A_r / (N (1+r)(1-alpha)^r): from {min(ar):.4f} to {max(ar):.4f}")
print(f"   log2(M/sqrt N) - [(1/4)log2 n - d(L - lambda n)] for n >= 200, |L - lambda n| <= 15: [{min(excess):.3f}, {max(excess):.3f}]")
early = [e for e in excess[:31]]
late = [e for e in excess[-31:]]
print(f"   first tie: [{min(early):.3f}, {max(early):.3f}];  last tie: [{min(late):.3f}, {max(late):.3f}]")
print("PASS")

# 4. the O(1) in section 3.3 does not drift: the excess at the L nearest lambda n, by n
centre = []
for n in ties:
    if n >= 100:
        k = cs[n]
        L = round(lam * n)
        e = P(n - L, k) - P(n - 1, k - 1) / 2 - (0.25 * math.log2(n) - d * (L - lam * n))
        centre.append((n, e))
for n, e in centre[::30] + [centre[-1]]:
    print(f"4. n = {n:5d}: excess at L = round(lambda n) is {e:+.3f}")
es = [e for n, e in centre if n >= 400]
print(f"   n >= 400: range [{min(es):.3f}, {max(es):.3f}]")
