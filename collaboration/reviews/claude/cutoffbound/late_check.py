"""Independent checks for CutoffBound/atoms.md sections 5-7 (body 08d6df2a33b4). Standard library only.

1. The product formula behind (12), exactly in rationals, and (12)-(13) modulo alpha, on merging pairs.
2. The clock relation behind (10)-(11): with a cut after n odd steps and xi = (j + V_n - 2n)/sqrt(L), L = c m,
   R = xi + gamma (tau - c m)/sqrt(L) should have spread sqrt(rho), rho = (L - 2n)/L, and be uncorrelated with xi.
   The note's cut has rho = L^(-1/3), which needs far larger sizes than can be sampled, so rho is fixed here.
3. The constants, and the normalisation of (14) against the earlier first-visit law for one target.
Run: python3 -I -B late_check.py > late_check.txt   (about one minute)
"""
import math, random
from fractions import Fraction

AL = math.log2(3); MU = 2 - AL; C = 2 / MU; GA = MU / AL
def T(x): return x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1
def walk(x, steps):
    """Return the endpoint, the number of odd departures, the exact product and the float correction W."""
    prod, odd, w = Fraction(1), 0, 0.0
    for _ in range(steps):
        if x & 1:
            prod *= Fraction(3 * x + 1, 3 * x); odd += 1; w += math.log2(1 + 1 / (3 * x))
        x = T(x)
    return x, odd, prod, w
def circ(d): return abs((d + AL / 2) % AL - AL / 2)

rng = random.Random(20270101)
print("1. Merging pairs: exact product formula, then (12) and (13) modulo alpha")
worst12 = worst13 = 0.0; n_pairs = 0
for v in (27, 703, 6171, 837799):
    for _ in range(100):
        jv = rng.randrange(5, 40); y, ov, pv, wv = walk(v, jv)
        z, i = y, rng.randrange(20, 90)
        for _ in range(i):                       # random inverse steps
            z = (2 * z - 1) // 3 if (z % 3 == 2 and rng.random() < 0.5) else 2 * z
        y2, oz, pz, wz = walk(z, i)
        assert y2 == y
        assert Fraction(z) * 3 ** oz * pz / 2 ** i == y == Fraction(v) * 3 ** ov * pv / 2 ** jv
        ell = i - jv; m = rng.randrange(40, 400); t = rng.randrange(100, 4000); d = jv + rng.randrange(0, 50)
        lz = math.log2(z) - m
        worst12 = max(worst12, circ(lz + wz - (ell - m + math.log2(v) + wv)))
        s = d + ell - t
        worst13 = max(worst13, circ((lz - s) - (t - m + math.log2(v) + wv - d - wz)))
        n_pairs += 1
print(f"   {n_pairs} pairs, exact identity holds on all; largest circular error (12) {worst12:.1e}, (13) {worst13:.1e}")

print("2. Clock relation: R = xi + gamma (tau - c m)/sqrt(L) at cuts leaving a fraction rho of the time")
print("   m samples rho  mean(R)  sd(R)  sqrt(rho)  corr(R,xi)  sd(xi)  cut past 1")
for m, count in ((2000, 600), (8000, 300), (32000, 80)):
    L = C * m; rhos = (0.2, 0.1, 0.05)
    cuts = [int((L - r * L) / 2) for r in rhos]
    data = {r: [] for r in rhos}; late = {r: 0 for r in rhos}
    for _ in range(count):
        z = (int(3 ** (-rng.random()) * 2 ** 60) << (m - 60)) | rng.getrandbits(m - 60)
        j = (z & -z).bit_length() - 1; x = z >> j
        V = 0; k = 0; xi = {}
        while x != 1:
            y = 3 * x + 1; e = (y & -y).bit_length() - 1; x = y >> e; V += e; k += 1
            for r, n in zip(rhos, cuts):
                if k == n: xi[r] = (j + V - 2 * n) / math.sqrt(L)
        tau = j + V
        for r in rhos:
            if r in xi: data[r].append((xi[r] + GA * (tau - L) / math.sqrt(L), xi[r]))
            else: late[r] += 1
    for r in rhos:
        R = [a for a, _ in data[r]]; X = [b for _, b in data[r]]; q = len(R)
        mr, mx = sum(R) / q, sum(X) / q
        sr = math.sqrt(sum((a - mr) ** 2 for a in R) / q); sx = math.sqrt(sum((b - mx) ** 2 for b in X) / q)
        co = sum((a - mr) * (b - mx) for a, b in data[r]) / (q * sr * sx)
        print(f"   {m:5d} {q:4d} {r:4.2f} {mr:+7.3f} {sr:6.3f} {math.sqrt(r):8.3f} {co:+9.3f} {sx:8.3f} {late[r]:6d}")

print("3. Constants")
P = 1.5 * math.log(2); phi0 = 1 / math.sqrt(2 * math.pi)
print(f"   c - 1 = {C - 1:.9f}, 1/gamma = {1 / GA:.9f}; mu P phi(0) = {MU * P * phi0:.7f}")
# atoms (14) against the earlier law for one target and the shortcut clock: mu p = gamma f, A = c, B_v = sqrt(c v)/gamma
gp = 1 - AL / 2                                   # the earlier paper's gamma
f = lambda zz: AL * math.log(2) / 2 * 2 ** (zz % AL)
p = lambda zz: 1.5 * math.log(2) * 2 ** ((zz % AL) - AL)      # density of log2(X/N) mod alpha on (-alpha, 0], uniform starts
err = max(abs(MU * p(zz) - GA * f(zz)) for zz in [i * AL / 97 for i in range(97)])
v = 1000.0
print(f"   max |mu p - gamma f| = {err:.1e}; A - c = {2 / (2 * gp) - C:.1e}; B_v gamma / sqrt(c v) - 1 = {AL / (2 * gp) * math.sqrt(v / gp) * GA / math.sqrt(C * v) - 1:.1e}")
