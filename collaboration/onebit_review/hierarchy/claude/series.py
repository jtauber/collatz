"""Claude's check of hierarchy.md §2-§3 algebra (frozen 89e4654b4ab1d956), stdlib only.
Builds w(t) with E exp(w xi) = 1 + beta t^2/2, the polynomials g_m, and H_n = det[g_{2k+1}(x_i)];
checks harmonicity of H_2 and H_3 for the independent product walk, the top part F, the c_k identities,
and the chi^2_3 orthogonal-polynomial constants used in (2) and (9). Writes gcoef.h for hier_check.c."""
import itertools, math, random

KAPPA = math.log2(3); BETA = KAPPA - 1; P = 1 / KAPPA; Q = 1 - P
ORD = 8

def mul(a, b):
    c = [0.0] * (ORD + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b[:ORD + 1 - i]):
                c[i + j] += x * y
    return c

def power(a, k):
    out = [1.0] + [0.0] * ORD
    for _ in range(k):
        out = mul(out, a)
    return out

mu = [P * BETA**m + Q * (-1)**m for m in range(ORD + 1)]
w = [0.0, 1.0] + [0.0] * (ORD - 1)
def phi_coeffs(w):
    tot = [0.0] * (ORD + 1)
    for m in range(1, ORD + 1):
        pm = power(w, m)
        for i in range(ORD + 1):
            tot[i] += mu[m] * pm[i] / math.factorial(m)
    return tot
for n in range(3, ORD + 1):
    w[n - 1] = 0.0
    c = phi_coeffs(w)[n]
    w[n - 1] = -c / BETA
chk = phi_coeffs(w)
assert abs(chk[2] - BETA / 2) < 1e-13 and all(abs(x) < 1e-12 for x in chk[3:]), chk

def g(m):
    """coefficients (by power of x) of g_m(x) = m! [t^m] exp(x w(t))"""
    co = [0.0] * (m + 1)
    for k in range(1, m + 1):
        co[k] = math.factorial(m) / math.factorial(k) * power(w, k)[m]
    return co

G = {m: g(m) for m in (1, 3, 5, 7)}
for m, co in G.items():
    assert abs(co[m] - 1) < 1e-12 and co[0] == 0
print("w(t) =", " + ".join(f"{x:.6f} t^{i}" for i, x in enumerate(w) if i and i < 6))
print("g_3 =", [round(x, 6) for x in G[3]], " (x^2 coefficient should be -rho =", round(-(BETA - 1), 6), ")")

def ev(co, x):
    return sum(c * x**k for k, c in enumerate(co))

def det(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    return sum((-1)**j * M[0][j] * det([row[:j] + row[j + 1:] for row in M[1:]]) for j in range(n))

def H(xs):
    n = len(xs)
    return det([[ev(G[2 * k + 1], x) for k in range(n)] for x in xs])

def F(xs):
    n = len(xs)
    out = 1.0
    for x in xs:
        out *= x
    for i in range(n):
        for j in range(i + 1, n):
            out *= xs[j]**2 - xs[i]**2
    return out

rng = random.Random(1)
for n in (2, 3):
    worst = 0.0
    for _ in range(300):
        xs = [rng.uniform(-3, 12) for _ in range(n)]
        avg = 0.0
        for steps in itertools.product((BETA, -1.0), repeat=n):
            pr = 1.0
            for s in steps:
                pr *= P if s > 0 else Q
            avg += pr * H([x + s for x, s in zip(xs, steps)])
        worst = max(worst, abs(avg - H(xs)) / (1 + abs(H(xs))))
    big = [1e3 * (i + 1) + 7 * i * i for i in range(n)]
    print(f"n={n}: harmonic H, worst relative one-step defect {worst:.1e};  H/F at a far point {H(big) / F(big):.6f}")

# c_k(y) and chi^2_3
def c(k, y):
    return sum(y**m / math.factorial(2 * m + 1) * (-0.5)**(k - m) / math.factorial(k - m) for m in range(k + 1))
mom = lambda m: math.prod(range(3, 2 * m + 2, 2))  # E chi^2_3^m = (2m+1)!!
for k in range(6):
    co = [(-0.5)**(k - m) / math.factorial(k - m) / math.factorial(2 * m + 1) for m in range(k + 1)]
    integral = sum(co[m] * mom(m) for m in range(k + 1))
    assert abs(integral - (k == 0)) < 1e-12
print("int c_k d chi^2_3 = [k=0] for k<6: ok; leading coeff 1/(2k+1)!: ok by construction")
# generating-function identity: sum c_k(y) h^k = exp(-h/2) sinh(sqrt(yh))/sqrt(yh)
for y, h in ((0.7, 0.3), (3.0, 1.1), (9.0, 0.05)):
    s = sum(c(k, y) * h**k for k in range(40)); e = math.exp(-h / 2) * math.sinh(math.sqrt(y * h)) / math.sqrt(y * h)
    assert abs(s - e) < 1e-12, (s, e)
# monic orthogonal polynomials for chi^2_3 via Gram-Schmidt on moments, and the constants in (2), (9)
def inner(a, b):
    return sum(x * y * mom(i + j) for i, x in enumerate(a) for j, y in enumerate(b))
Ps = []
for k in range(6):
    v = [0.0] * k + [1.0]
    for Pj in Ps:
        cf = inner(v, Pj) / inner(Pj, Pj)
        v = [a - cf * (Pj[i] if i < len(Pj) else 0) for i, a in enumerate(v)]
    Ps.append(v)
for k in range(5):
    assert abs(inner(Ps[k], Ps[k]) - math.factorial(2 * k + 1)) < 1e-6 * math.factorial(2 * k + 1)
print("P_2 =", [round(x, 9) for x in Ps[2]], " norms^2 = (2k+1)!: ok")
for b in (1, 2, 3):
    roots_poly = Ps[b]
    print(f"b={b}: g = -(2b+1)!/(4b+1)! = {-math.factorial(2*b+1)/math.factorial(4*b+1):.6g}")
with open("gcoef.h", "w") as fh:
    for m in (1, 3, 5):
        fh.write(f"static const double G{m}[{m + 1}] = {{" + ", ".join(repr(x) for x in G[m]) + "};\n")
print("wrote gcoef.h")
