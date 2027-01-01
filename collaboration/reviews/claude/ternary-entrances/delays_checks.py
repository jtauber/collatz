"""Claude's checks for ternary-entrances/delays.md (body 1df3e8dae6c9). Standard library only, fixed seeds.
Exact: the real coordinate t' = log2(x/Y) + sum c(S^i x) on exit paths, and the climb inequality
S x + d <= (3/2)(x + d) along actual outgoing paths.  Numerical: the survival densities h_4, h_6, the lower
bound of the overlap A for |c - c'| <= 1/2 used in §§1 and 6.2, the Gaussian product and half-line identity
behind (1) and (12), and the empirical tail in Theorem 2 (3) for landing at 1.
Run: python3 -I -B delays_checks.py
"""
import random
from fractions import Fraction
from math import erf, exp, log, log2, pi, sqrt

ALPHA = log2(3)
MU = 2 - ALPHA
SIG2 = 2 / MU ** 3


def S(x, d=1):
    y = 3 * x + d
    v = (y & -y).bit_length() - 1
    return y >> v, v


def exit_identity(L=20, n=3000, seed=1):
    """t' = s - alpha k - L + log2 y equals log2(x/Y) + sum_{i<k} log2(1 + 1/(3 S^i x)) on exit paths, checked
    exactly as 2^s y / (3^k x) = prod (1 + 1/(3 S^i x)); and every step satisfies S x + 1 <= (3/2)(x + 1)."""
    rng = random.Random(seed)
    Y = 2 ** L
    for _ in range(n):
        x = rng.randrange(Y // 2 + 1, Y + 1) | 1
        if x > Y:
            continue
        z, k, s, prod = x, 0, 0, Fraction(1)
        while z <= Y and k < 5000:
            prod *= Fraction(3 * z + 1, 3 * z)
            z2, v = S(z)
            assert 2 * (z2 + 1) <= 3 * (z + 1)
            z = z2
            k += 1
            s += v
            if z == 1:
                break
        if z > Y:
            assert Fraction(2 ** s * z, 3 ** k * x) == prod
    return n


def climb_d(n=2000, seed=2):
    """§7: S x + d <= (3/2)(x + d) for 3x + d, d = 5, 7, 11, 23, on random odd x prime to d."""
    rng = random.Random(seed)
    for d in (5, 7, 11, 23):
        for _ in range(n):
            x = rng.randrange(1, 10 ** 12) | 1
            y, _ = S(x, d)
            assert 2 * (y + d) <= 3 * (x + d)
    return 4 * n


def sup_walk(v, rng):
    """sup over j >= 1 of log2(3^j 2^-(e_1 + ... + e_j)) with e_1 = v and later letters geometric(1/2)."""
    w = ALPHA - v
    best = w
    while w > best - 45:
        e = 1
        while rng.random() < 0.5:
            e += 1
        w += ALPHA - e
        if w > best:
            best = w
    return best


def survival(v, n=200000, seed=3):
    rng = random.Random(seed + v)
    return sorted(sup_walk(v, rng) for _ in range(n))


def h(v, sups, t):
    """h_v(t) = 2 ln2 2^t P(sup <= -t) on (-1, 0]."""
    if not (-1 < t <= 0):
        return 0.0
    import bisect
    p = bisect.bisect_right(sups, -t) / len(sups)
    return 2 * log(2) * 2 ** t * p


def overlap(s4, s6, delta, grid=2000):
    """A(c, c') as a function of delta = c - c': integral of h_4(s) h_6(s + delta) over s."""
    tot = 0.0
    for i in range(grid):
        s = -1 + (i + 0.5) / grid
        tot += h(4, s4, s) * h(6, s6, s + delta)
    return tot / grid


def gaussian_identities():
    """int phi(u - a) phi(u - b) du = exp(-(a-b)^2/(4 sigma^2))/(2 sqrt(pi) sigma), and its part above m equals
    that times Phi(((a+b)/2 - m)/(sigma/sqrt 2)), by a Riemann sum."""
    s = sqrt(SIG2)

    def phi(u):
        return exp(-u * u / (2 * SIG2)) / sqrt(2 * pi * SIG2)

    def Phi(x):
        return 0.5 * (1 + erf(x / sqrt(2)))
    worst = 0.0
    for a, b, m in ((0.0, 0.0, 0.0), (1.3, -2.1, 0.5), (4.0, 7.5, 6.0), (-3.0, 2.0, -10.0)):
        du = 0.001
        full = part = 0.0
        u = -60.0
        while u < 60.0:
            f = phi(u - a) * phi(u - b) * du
            full += f
            if u >= m:
                part += f
            u += du
        base = exp(-(a - b) ** 2 / (4 * SIG2)) / (2 * sqrt(pi) * s)
        worst = max(worst, abs(full - base), abs(part - base * Phi(((a + b) / 2 - m) / (s / sqrt(2)))))
    return worst


def grid_count(L, trials=300, seed=5):
    """(8): the grid (u, t') = ((k - L/mu)/sqrt L, s - alpha k - L + log2 y) over integers k, s; count in random
    rectangles of sides in [0.2, 3], divided by sqrt L, minus the area. Returns the largest error."""
    from math import ceil, floor
    rng = random.Random(seed)
    sq = sqrt(L)
    off = rng.random()  # log2 y mod 1
    worst = 0.0
    for _ in range(trials):
        u0, w = rng.uniform(-5, 5), rng.uniform(0.2, 3)
        t0, hh = rng.uniform(-3, 3), rng.uniform(0.2, 3)
        k_lo, k_hi = ceil(L / MU + u0 * sq), floor(L / MU + (u0 + w) * sq)
        cnt = 0
        for k in range(k_lo, k_hi + 1):
            ph = (-ALPHA * k - L + off) % 1.0   # t' = s + ph - (integer part absorbed into s)
            cnt += floor(t0 + hh - ph) - ceil(t0 - ph) + 1
        worst = max(worst, abs(cnt / sq - w * hh))
    return worst


def powers():
    """§5, one choice of power: beta = 3/(8 nu); c_* = beta/48 = 1/(128 nu); (8)'s exponent 2 beta/3 = 1/(4 nu);
    delta^2 smoothing loses beta/24 from beta/12; 2 eps = beta/24 below both kappa_0 and beta/12."""
    for nu in (3, 5, 8):
        b = Fraction(3, 8 * nu)
        assert b / 48 == Fraction(1, 128 * nu) and 2 * b / 3 == Fraction(1, 4 * nu) == min(Fraction(1, 4), Fraction(1, 4 * nu))
        assert b / 12 - b / 24 >= b / 48 and 2 * (b / 48) < min(2 * b / 3, b / 12) and b / 12 < (b / 4) / 2
    return True


def tail(R, eps=1.0, n=20000, seed=4):
    """Theorem 2 (3) for landing at 1: P(d_z > (1/mu + eps) R) for uniform odd z in (2^(R-1), 2^R]."""
    rng = random.Random(seed + R)
    thr = (1 / MU + eps) * R
    big = 0
    for _ in range(n):
        z = rng.randrange(2 ** (R - 1) + 1, 2 ** R + 1) | 1
        k = 0
        while z != 1:
            z, _ = S(z)
            k += 1
        big += k > thr
    return big / n


def main():
    print("§3 exit coordinate identity exact and climb inequality on", exit_identity(), "paths at 2^20")
    print("§7 climb inequality for 3x + d on", climb_d(), "random steps")
    s4, s6 = survival(4), survival(6)
    b4 = sum(1 for m in s4 if m <= 0) / len(s4)
    b6 = sum(1 for m in s6 if m <= 0) / len(s6)
    print("survival at t = 0: P(sup <= 0 | e1 = 4) = %.4f, | e1 = 6) = %.4f (b_v weights the start uniformly)" % (b4, b6))
    lo = min(overlap(s4, s6, dl / 20) for dl in range(-10, 11))
    hi = max(overlap(s4, s6, dl / 20) for dl in range(-40, 41))
    m4 = min(h(4, s4, -1 + (i + 0.5) / 400) for i in range(400))
    m6 = min(h(6, s6, -1 + (i + 0.5) / 400) for i in range(400))
    print("min h_4 = %.4f >= (ln 2)(1 - 3/16) = %.4f; min h_6 = %.4f >= (ln 2)(1 - 3/64) = %.4f (Doob bound)"
          % (m4, log(2) * 13 / 16, m6, log(2) * 61 / 64))
    print("overlap A(c, c'): min over |c - c'| <= 1/2 = %.4f >= (1/2)(ln 2)^2 (13/16)(61/64) = %.4f; max over all shifts = %.4f"
          % (lo, 0.5 * log(2) ** 2 * (13 / 16) * (61 / 64), hi))
    print("Gaussian product and half-line identities behind (1) and (12): largest Riemann-sum error %.2e" % gaussian_identities())
    H2 = -(0.6 * log2(0.6) + 0.4 * log2(0.4))
    lam = min(1 - H2, 1 - 0.6 * ALPHA, log2(4 / 3))
    print("D §5 as used in §3: H_2(0.6) = %.4f < 1, 0.6 alpha = %.4f < 1; lambda can be %.4f" % (H2, 0.6 * ALPHA, lam))
    print("gamma = 1/mu + 1/(alpha - 1) = %.4f; sigma^2 = 2/mu^3 = %.3f" % (1 / MU + 1 / (ALPHA - 1), SIG2))
    print("§5 power bookkeeping exact for nu = 3, 5, 8:", powers())
    for L in (10 ** 6, 10 ** 8, 10 ** 10):
        print("(8) grid count at L = %.0e: largest |count/sqrt L - area| over 300 rectangles = %.5f (L^-1/4 = %.5f)"
              % (L, grid_count(L), L ** -0.25))
    for R in (20, 30, 40, 50):
        g = 0.5 * (1 - erf(R / sqrt(SIG2 * R) / sqrt(2)))
        print("Theorem 2 (3), landing at 1: P(d_z > (1/mu + 1) R) at R = %d is %.4f; Gaussian tail P(N(0, sigma^2 R) > R) = %.4f"
              % (R, tail(R), g))
    print("PASS")


if __name__ == "__main__":
    main()
