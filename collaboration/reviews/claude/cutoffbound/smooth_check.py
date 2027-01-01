"""Independent checks for CutoffBound/smooth.md (body 805610c79d36). Standard library only.

1. Kernel (9): with exact negative binomial masses p_a, the signed clock mass
     K(v,z) = sum_l (-1)^(r-l) C(r,l) sum_d alpha g(z+l-alpha d) p_{a+d}(v+l)
   against a_r(z) (2a)^(-(r+1)/2) H_r(x) phi(x), x = (v-2a)/sqrt(2a), where
     a_r(z) = gamma^r + ((-2/alpha)^r / r!) sum_l (-1)^(r-l) C(r,l) P_r(z+l).
   Cases: box r=1 (a_1 = 2d-1), triangle r=1 (a_1 = gamma), triangle r=2 (a_2 varies with z).
2. Early and late distances D(t) = (1/2)||nu_{t+1} - nu_t||_1 for the box and triangle samples,
   by propagating the weighted histogram from every integer start.
"""
from math import log, log2, sqrt, pi, exp, lgamma, comb, factorial, floor, ceil

ALPHA = log2(3); MU = 2 - ALPHA; GAMMA = MU / ALPHA
phi = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
HERM = {0: lambda x: 1.0, 1: lambda x: x, 2: lambda x: x * x - 1, 3: lambda x: x ** 3 - 3 * x}
box = lambda w: 1 / ALPHA if -ALPHA < w <= 0 else 0.0
tri = lambda w: max(ALPHA - abs(w + ALPHA), 0.0) / ALPHA ** 2

def p(a, v):                                     # mass of a sum of a letters, P(e) = 2^-e
    if v < a or a < 1: return 0.0
    return exp(lgamma(v) - lgamma(a) - lgamma(v - a + 1) - v * log(2))

def Pj(g, j, z):                                 # periodised moment
    z = z - ALPHA * ceil(z / ALPHA)              # representative in (-alpha, 0]
    return ALPHA * sum((z - ALPHA * d) ** j * g(z - ALPHA * d) for d in range(0, 4))

def a_r(g, r, z):
    return GAMMA ** r + (-2 / ALPHA) ** r / factorial(r) * sum((-1) ** (r - l) * comb(r, l) * Pj(g, r, z + l) for l in range(r + 1))

def kernel(g, r, z, a):
    s = sqrt(2 * a); main = err = 0.0; ar = a_r(g, r, z)
    for v in range(int(2 * a - 8 * s), int(2 * a + 8 * s) + 1):
        K = 0.0
        for l in range(r + 1):
            for d in range(-1, 5):
                w = z + l - ALPHA * d
                gw = g(w)
                if gw: K += (-1) ** (r - l) * comb(r, l) * ALPHA * gw * p(a + d, v + l)
        x = (v - 2 * a) / s
        main += abs(K); err += abs(K - ar * s ** -(r + 1) * HERM[r](x) * phi(x))
    return ar, s ** r * main, s ** r * err

A = {1: 2 * phi(0), 2: 4 * phi(1)}
print("constancy of moments (max-min over 200 phases): box P0 %.1e; triangle P0 %.1e, P1 %.1e, P2 %.3f" % tuple(
    max(v) - min(v) for v in ([Pj(box, 0, -ALPHA * (i + .5) / 200) for i in range(200)],
                              [Pj(tri, 0, -ALPHA * (i + .5) / 200) for i in range(200)],
                              [Pj(tri, 1, -ALPHA * (i + .5) / 200) for i in range(200)],
                              [Pj(tri, 2, -ALPHA * (i + .5) / 200) for i in range(200)])))
print("\ncase        z/alpha     a    a_r(z)   scaled L1   |a_r|A_r   L1 error")
for name, g, r in (("box r=1", box, 1), ("tri r=1", tri, 1), ("tri r=2", tri, 2)):
    for zf in (-0.13, -0.37, -0.81):
        for a in (1024, 16384):
            ar, main, err = kernel(g, r, zf * ALPHA, a)
            print(f"{name:10s} {zf:6.2f} {a:7d} {ar:9.5f} {main:10.5f} {abs(ar) * A[r]:10.5f} {err:10.5f}")

def T(x): return x >> 1 if x % 2 == 0 else (3 * x + 1) >> 1

def D_at(m, g, lo, dates):
    N = 1 << m; h = {}
    for x in range(N // lo, N + 1):
        w = g(log2(x / N)) / x
        if w: h[x] = w
    tot = sum(h.values()); h = {x: w / tot for x, w in h.items()}
    out = {}; t = 0; last = max(dates) + 1
    while t <= last:
        nh = {}
        for x, w in h.items():
            y = T(x); nh[y] = nh.get(y, 0.0) + w
        if t in dates:
            out[t] = 0.5 * sum(abs(nh.get(k, 0.0) - h.get(k, 0.0)) for k in set(h) | set(nh))
        h = nh; t += 1
    return out

print("\nm  sample    sqrt(t)*D(t) at t=floor(m/2)   D(5m)       D(10m)")
for m in (12, 15, 18):
    for name, g, lo in (("box", box, 3), ("triangle", tri, 9)):
        t0 = m // 2; d = D_at(m, g, lo + 1, {t0, 5 * m, 10 * m})
        print(f"{m:2d} {name:9s} {sqrt(t0) * d[t0]:.8f}                    {d[5 * m]:.8f}  {d[10 * m]:.8f}")
print(f"\nearly limits: box {phi(0):.8f}, triangle {GAMMA * phi(0):.8f}")
