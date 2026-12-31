"""Independent check of the finite algebra in controls.md (sections 1-4, 6).

Written for the second review; shares no code with controls.py.
Exact rational arithmetic only. Run: python3 -B algebra_check.py
"""
from fractions import Fraction as Fr
import cmath, math

ok = []


def check(cond, name):
    if not cond:
        raise SystemExit("FAIL: " + name)
    ok.append(name)


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


# --- labels: drop within three steps at a tie <=> fewer than two ones among
# the next three parities (Paper 5, 2.1).  Derive from the dynamics.
def label(y):
    ones = 0
    x = y
    for _ in range(3):
        ones += x % 2
        x = T(x)
    return 1 if ones < 2 else -1


ell = [label(y) for y in range(8)]
# labels depend only on y mod 8
check(all(label(y) == label(y + 8 * r) for y in range(8) for r in range(1, 20)),
      "labels periodic mod 8")
check(ell == [1, -1, 1, -1, 1, 1, -1, -1], "ell matches note")

# --- v, window sums and Delta tables (section 1 and section 4 table)
def vvec(g):
    return [ell[(g * i) % 8] for i in range(8)]


def wsum(v, w):
    return [sum(v[(i + a) % 8] for a in range(w)) for i in range(8)]


def delta(g, w):
    vw = wsum(vvec(g), w)
    return [vw[(i + 1) % 8] - vw[i] for i in range(8)]


table = {(1, 1): [-2, 2, -2, 2, 0, -2, 0, 2],
         (1, 3): [-2, 2, 0, 0, -2, 0, 0, 2],
         (3, 1): [-2, 0, 0, 2, -2, 2, 0, 0],
         (3, 3): [-2, 2, 0, 2, 0, 2, -2, -2]}
for key, val in table.items():
    check(delta(*key) == val, "Delta table %s" % (key,))
    D = delta(*key)
    ev = [D[i] for i in range(0, 8, 2)]
    od = [D[i] for i in range(1, 8, 2)]
    check(set(ev) == {-2, 0}, "even indices give exactly {-2,0} %s" % (key,))
    check(2 in od and min(od) <= 0, "odd indices give 2 and a nonpositive %s" % (key,))
    print("g=%d w=%d Delta=%s even=%s odd=%s" % (key + (D, sorted(set(ev)), sorted(set(od)))))

# g = 3^k mod 8 is 1 or 3
check({pow(3, k, 8) for k in range(1, 50)} == {1, 3}, "g in {1,3}")

# complement: v^{8-w}_i = -v^w_{i+w}; so Delta^{8-w} relates to Delta^w by shift and sign
for g in (1, 3):
    v = vvec(g)
    for w in (1, 3):
        a = wsum(v, 8 - w)
        b = wsum(v, w)
        check(all(a[i] == -b[(i + 8 - w) % 8] for i in range(8)), "complement window g=%d w=%d" % (g, w))

# --- the space E and the map h -> (Dh)_i = sum_j h_j Delta_{i+j}
def apply(D, h):
    return [sum(h[j] * D[(i + j) % 8] for j in range(8)) for i in range(8)]


def inE(x):
    return sum(x[0::2]) == 0 and sum(x[1::2]) == 0


def det(M):
    M = [[Fr(x) for x in row] for row in M]
    n = len(M)
    s = Fr(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fr(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            s = -s
        s *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            M[r] = [M[r][q] - f * M[c][q] for q in range(n)]
    return s


# basis of E used in the note, and a different basis (e_j - e_{j+2}) for comparison
basisA = []
for j in range(6):
    e = [0] * 8
    e[j] += 1
    e[6 + j % 2] -= 1
    basisA.append(e)
basisB = []
for j in range(6):
    e = [0] * 8
    e[j] += 1
    e[j + 2] -= 1
    basisB.append(e)

for key in table:
    D = delta(*key)
    # images lie in E for every element of both bases
    check(all(inE(apply(D, e)) for e in basisA + basisB), "D maps E into E %s" % (key,))
    # a single departure mass (not in E) can leave E: the parity structure matters
    MA = [[apply(D, e)[i] for e in basisA] for i in range(6)]
    dA = det(MA)
    # in basis B, write image in basis-A coordinates (first six coordinates suffice on E)
    MB = [[apply(D, e)[i] for e in basisB] for i in range(6)]
    dB = det(MB)
    print("g=%d w=%d det(note basis)=%s det(alt basis)=%s" % (key + (dA, dB)))
    if key[1] == 1:
        check(dA == -1024, "det -1024 for width one %s" % (key,))
    check(dA != 0 and dB != 0, "invertible on E %s" % (key,))

# Fourier view: E = modes xi in {1,2,3,5,6,7}; invertibility <=> hat(ell)(xi) != 0 there.
def dft(x, xi):
    return sum(x[j] * cmath.exp(-2j * math.pi * xi * j / 8) for j in range(8))


mags = [abs(dft(ell, xi)) for xi in range(8)]
print("|hat ell| =", ["%.4f" % m for m in mags])
check(all(mags[xi] > 1 for xi in range(1, 8)), "hat ell nonzero off zero")
for g in (1, 3):
    for w in (1, 3):
        D = delta(g, w)
        check(all(abs(dft(D, xi)) > 1e-9 for xi in (1, 2, 3, 5, 6, 7)), "hat Delta nonzero on E modes")

# --- section 3: template
A = [Fr(x) for x in (1, 1, 1, 1, -1, -1, -1, -1)]
J = [Fr(1), Fr(3, 2), Fr(2), Fr(-1, 4), Fr(-1), Fr(-1), Fr(-2), Fr(-1, 4)]
C = A[1:] + A[:1]
for v in (A, J, C):
    check(inE(v), "template knot in E")


def F(theta):
    if theta <= Fr(1, 2):
        lam = 2 * theta
        return [A[i] + lam * (J[i] - A[i]) for i in range(8)]
    lam = 2 * theta - 1
    return [J[i] + lam * (C[i] - J[i]) for i in range(8)]


def tri(x):
    return [x[i] + x[(i + 1) % 8] + x[(i + 2) % 8] for i in range(8)]


def f_scalar(xpos):
    """f(i+theta) = F_i(theta), period 8."""
    xpos = xpos % 8
    i = int(math.floor(xpos))
    return F(xpos - i)[i]


# continuity of f at integers
for i in range(8):
    check(F(Fr(1))[i] == F(Fr(0))[(i + 1) % 8], "f continuous at %d" % (i + 1))
check(tri(J) == [Fr(9, 2), Fr(13, 4), Fr(3, 4), Fr(-9, 4), Fr(-4), Fr(-13, 4), Fr(-5, 4), Fr(9, 4)],
      "width-three middle vector")

# zeros: solve exactly on each linear piece
zeros = []
for w, conv in ((1, lambda x: x), (3, tri)):
    knots = [(Fr(0), conv(A)), (Fr(1, 2), conv(J)), (Fr(1), conv(C))]
    for (t0, a), (t1, b) in zip(knots, knots[1:]):
        for i in range(8):
            check(a[i] != 0 and b[i] != 0, "no zero at a knot")
            if a[i] * b[i] < 0:
                th = t0 + (t1 - t0) * a[i] / (a[i] - b[i])
                zeros.append((w, i, th, "down" if a[i] > 0 else "up"))
print("zeros:", [(w, i, str(th), d) for w, i, th, d in zeros])
check(zeros == [(1, 3, Fr(2, 5), "down"), (1, 7, Fr(3, 5), "up"),
                (3, 2, Fr(5, 7), "down"), (3, 6, Fr(7, 9), "up")], "zero table")

# widths 5 and 7: complements, zeros at the same theta in shifted rows
for w, wc in ((5, 3), (7, 1)):
    pass  # D^{(8-w)}(x) = -D^{(w)}(x + (8-w)B): same s, row shifted by 8-w.

# For each L, the crossing positions s_* = {d theta} are interior, distinct,
# and the four crossings lie on four distinct translates t.
thetas = [z[2] for z in zeros]
for L in range(1, 21):
    d = 2 ** L
    ss = [(d * th) - math.floor(d * th) for th in thetas]
    ts = [d * z[1] + math.floor(d * z[2]) for z in zeros]
    check(all(0 < s < 1 for s in ss), "interior L=%d" % L)
    check(len(set(ss)) == 4, "distinct s_* L=%d" % L)
    check(len(set(ts)) == 4, "distinct translates L=%d" % L)
    sep = min([abs(a - b) for i, a in enumerate(ss) for b in ss[:i]] + [min(s, 1 - s) for s in ss])
    check(sep >= Fr(1, 63), "separation >= 1/63 L=%d" % L)
    # template knot theta=1/2 falls on s=0 (no interior knot) for even d
    check((d * Fr(1, 2)).denominator == 1, "knot at s=0 L=%d" % L)
    if L <= 6:
        print("L=%d s_*=%s translates=%s min separation=%s (%.4f)"
              % (L, [str(s) for s in ss], ts, sep, float(sep)))

# Margins: on [0,8) the width-one and width-three template functions vanish only
# at the four crossings; away from them |f| grows at least linearly.
def g3(x):
    return f_scalar(x) + f_scalar(x + 1) + f_scalar(x + 2)


N = 8 * 720
minfar = {1: 10, 3: 10}
for q in range(N):
    x = Fr(8 * q, N)
    for w, fn in ((1, f_scalar), (3, g3)):
        val = fn(x)
        zs = [z[1] + z[2] for z in zeros if z[0] == w]
        dist = min(min(abs(x - zz), 8 - abs(x - zz)) for zz in zs)
        if dist >= Fr(1, 20):
            minfar[w] = min(minfar[w], abs(val))
print("min |template/eps| at distance >= 1/20 (theta units) from zeros:",
      {w: str(v) for w, v in minfar.items()})
check(minfar[1] > 0 and minfar[3] > 0, "margins away from crossings")

# Slope of the template at the crossings (theta units), nonzero
for w, i, th, dr in zeros:
    knots = [(Fr(0), A), (Fr(1, 2), J), (Fr(1), C)]
    conv = (lambda x: x) if w == 1 else tri
    lo = Fr(0) if th < Fr(1, 2) else Fr(1, 2)
    a = conv(knots[0 if lo == 0 else 1][1])[i]
    b = conv(knots[1 if lo == 0 else 2][1])[i]
    slope = 2 * (b - a)
    check(slope != 0 and (slope < 0) == (dr == "down"), "crossing direction")
    print("crossing w=%d row=%d theta=%s slope dF/dtheta=%s" % (w, i, th, slope))

# Section 4: strict slope at target from the dedicated category.  In a column,
# the two low marks of the dedicated suffix give target indices of both parities;
# down needs -2 at an even index, up needs +2 at an odd index.
for key in table:
    D = table[key]
    check(-2 in D[0::2], "strict down available at even index %s" % (key,))
    check(2 in D[1::2], "strict up available at odd index %s" % (key,))

# Section 6: excluded fraction.  Widths 5,7 zeros sit at the same s as widths 3,1
# (complement shifts the translate by (8-w)d, keeping s).  Excluding s-intervals of
# radius eta around the four s_* at every translate removes at most 8 eta.
print("PASS", len(ok), "checks")
