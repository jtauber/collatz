"""Independent check of the finite lemma (6) of SplitExponent.md:
L h >= (233/250) h on all of Z_3, for the function h modulo 3^14 built from v.

Method (shares nothing with split_exponent.py). For a unit x the admissible
exponents are e0 + 2j (e0 = 1 if x = 2 mod 3, else 2), with preimages
z_j = (2^(e0+2j) x - 1)/3 = 4^j z_0 + (4^j - 1)/3, so z_(j+1) = 4 z_j + 1, and
weights (3/2^e0) 4^-j. Hence (L h)(x) = (3/2^e0) Phi(z_0) with
    Phi(z) = sum_j 4^-j h(z_j),   Phi(z) = h(z) + Phi(4z+1)/4  on Z/3^14.
z -> 4z+1 is one cycle of length 3^14 (checked). A rigorous integer lower
bound for Phi is obtained by running the recurrence backwards around the
cycle twice from 0 with floor division. Then every unit x mod 3^15 (all
three lifts of every unit mod 3^14) is compared exactly:
    250 * 3 * PhiLow(z_0(x))  >=  233 * 2^e0 * h(x mod 3^14).
Nonunits: h = 0 and L h >= 0.

h is defined from the text of §3: h(2^(-1-2i)) = 2 v_i, h(2^(-2-2i)) = v_i
modulo 3^14. A second run with h scaled by 2^40 gives the slack almost
exactly. A third part compares L h from Phi with a direct truncated exponent
sum (exact fractions) at 300 random points.

Run: nice -n 10 python3 -B check_certificate.py VFILE        (author's v, from gen_author_h.py)
     nice -n 10 python3 -B check_certificate.py HFILE full   (any full table of h mod 3^14)
"""
import sys
import random
from array import array
from fractions import Fraction

K = 14
m = 3 ** K
M = 3 * m

FULL = len(sys.argv) > 2 and sys.argv[2] == "full"
if FULL:
    # a full table of h on Z/3^14 (e.g. the witness from numerics.py)
    hv = array("q")
    with open(sys.argv[1], "rb") as fh:
        hv.fromfile(fh, m)
    h = list(hv)
    del hv
    print("read a full table of", len(h), "values")
else:
    v = array("q")
    with open(sys.argv[1], "rb") as fh:
        v.fromfile(fh, m // 3)
    assert len(v) == m // 3
    print("read", len(v), "entries; min", min(v), "max", max(v))

    # h from the note's text
    h = [0] * m
    inv2 = (m + 1) // 2
    y = 1
    for i in range(m // 3):
        y = y * inv2 % m          # 2^(-1-2i)
        assert h[y] == 0
        h[y] = 2 * v[i]
        y = y * inv2 % m          # 2^(-2-2i)
        assert h[y] == 0
        h[y] = v[i]
    assert y == 1, "2 has order 2*3^13 mod 3^14"
units = sum(1 for z in range(m) if z % 3)
assert sum(1 for t in h if t > 0) == units == 2 * 3 ** (K - 1)
assert all(h[z] == 0 for z in range(0, m, 3))
print("h positive on all", units, "units mod 3^14, zero on 3Z")
hmin = min(t for t in h if t > 0)
hmax = max(h)
print("min_units h =", hmin, " max h =", hmax, " c0 = (3/64) min/max =", 3 * hmin / (64 * hmax))

# the cycle of z -> 4z+1 mod 3^14
cyc = array("l", [0]) * m
z = 0
for k in range(m):
    cyc[k] = z
    z = (4 * z + 1) % m
assert z == 0
seen = bytearray(m)
for z in cyc:
    seen[z] = 1
assert all(seen), "4z+1 is a single cycle of length 3^14"
del seen
print("z -> 4z+1 is a single cycle of length", m)


def phi_lower(scale):
    """Integer lower bound for scale*Phi, indexed by residue."""
    ph = [0] * m
    nxt = 0  # lower bound at cyc[k+1]; start at cyc[0] with 0
    for lap in range(2):
        for k in range(m - 1, -1, -1):
            z = cyc[k]
            cur = scale * h[z] + nxt // 4
            ph[z] = cur
            nxt = cur
    return ph


def compare(ph, scale):
    """Exact comparison on every unit x mod 3^15. Returns min slack of
    250*(L h)_lower - 233*h in units of h (rational), and its location."""
    best = None
    where = None
    count = 0
    for x in range(1, M):
        r = x % 3
        if r == 0:
            continue
        e0 = 1 if r == 2 else 2
        z0 = ((x << e0) - 1) // 3 % m
        lhs = 750 * ph[z0]                    # 250 * 3 * PhiLow * scale
        rhs = 233 * (1 << e0) * scale * h[x % m]
        if lhs < rhs:
            raise SystemExit("FAIL at x=%d" % x)
        d = (lhs - rhs) << (2 - e0)           # = 4 * scale * slack
        if best is None or d < best:
            best, where = d, x
        count += 1
    return Fraction(best, 4 * scale), where, count


ph = phi_lower(1)
best, where, count = compare(ph, 1)
print("all", count, "unit lifts mod 3^15 pass; min 250*Lh_lower - 233*h =", float(best), "at x =", where)
assert count == 2 * 3 ** K

ph = phi_lower(1 << 40)
best2, where2, _ = compare(ph, 1 << 40)
print("with h scaled by 2^40: min slack =", float(best2), "at x =", where2,
      "; that slack divided by 250 h there =", float(best2 / (250 * h[where2 % m])))

# min ratio Lh/h over lifts (from the scaled lower bounds)
ratio = None
for x in range(1, M):
    r = x % 3
    if r == 0:
        continue
    e0 = 1 if r == 2 else 2
    z0 = ((x << e0) - 1) // 3 % m
    q = 3 * ph[z0] / ((1 << e0) * (1 << 40) * h[x % m])
    if ratio is None or q < ratio:
        ratio = q
print("min over all lifts of (Lh)/h >= %.12f" % ratio, " (233/250 =", 233 / 250, ")")
del ph

# cross-check Phi formula against a direct truncated exponent sum
rng = random.Random(20261231)
ph = phi_lower(1 << 40)
worst = 0.0
for _ in range(300):
    x = rng.randrange(M)
    if x % 3 == 0:
        continue
    direct = Fraction(0)
    for e in range(1, 160):
        t = (pow(2, e, M) * x - 1) % M
        if t % 3 == 0:
            direct += Fraction(3, 2 ** e) * h[t // 3]
    e0 = 1 if x % 3 == 2 else 2
    via = Fraction(3 * ph[((x << e0) - 1) // 3 % m], (1 << e0) * (1 << 40))
    rel = abs(float((direct - via) / direct))
    worst = max(worst, rel)
print("Phi route vs direct exponent sum (e < 160) at 300 random units: max relative difference", worst)
assert worst < 1e-12
print("PASS: (6) holds with L h >= (233/250) h on every unit lift; nonunits trivial")
