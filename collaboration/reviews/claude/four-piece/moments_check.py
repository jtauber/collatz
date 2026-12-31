"""Independent recomputation of the primitive fourth moments in FourPiece.md §1.

Run: uv run --offline --with numpy python -B moments_check.py
Shares no code with four_piece_audit.py.

Construction (different from the author's):
  * binary source law at depth d: enumerate every x mod 2^d, read its first d
    parities by iterating T, weight b^k (1-b)^(d-k);
  * ternary gap law at depth d: X_d = 2^(-g) (1 + 3 X_{d-1}) with g geometric,
    computed as a cyclic correlation in discrete-log coordinates (2 generates
    the units mod 3^d) using the closed form P(g = k mod N);
  * fourth moments by a float64 FFT; K_d = sum |phi|^4, R_d = sum over
    primitive characters.  Small cases are compared with exact arithmetic.
Also tests the lemma R_{m+j} <= K_m R_j (448 (24), re-proved in FourPiece §1)
and the consequence K_d <= P^j L^d for every computed depth.
"""
import time
from fractions import Fraction
import numpy as np

T0 = time.time()


def binary_law(d, b):
    x = np.arange(2 ** d, dtype=np.int64)
    y = x.copy()
    ones = np.zeros_like(x)
    for _ in range(d):
        bit = y & 1
        ones += bit
        y = np.where(bit == 1, (3 * y + 1) // 2, y // 2)
    return b ** ones * (1 - b) ** (d - ones)


def ternary_laws(dmax, a):
    """Return [mu_0, ..., mu_dmax]; mu_d is an array indexed by residues mod 3^d."""
    laws = [np.array([1.0])]
    for d in range(1, dmax + 1):
        m = 3 ** d
        N = 2 * 3 ** (d - 1)
        units = np.empty(N, dtype=np.int64)
        u = 1
        for i in range(N):              # units[i] = 2^i mod 3^d
            units[i] = u
            u = 2 * u % m
        assert u == 1 and len(set(units.tolist())) == N
        prev = laws[-1]
        # nu on units in log coordinates: nu(1 + 3y) = mu_{d-1}(y), zero elsewhere
        nu = np.where(units % 3 == 1, prev[(units // 3) % (m // 3)], 0.0)
        k = np.arange(N)
        kk = np.where(k == 0, N, k)       # representative in [1, N]
        G = a * (1 - a) ** (kk - 1.0) / (1 - (1 - a) ** N)
        # mu_log[i] = sum_k G[k] nu[i + k]   (X = 2^{-g} z  =>  log X = log z - g)
        mu_log = np.real(np.fft.ifft(np.conj(np.fft.fft(G)) * np.fft.fft(nu)))
        mu = np.zeros(m)
        mu[units] = mu_log
        laws.append(mu)
    return laws


def moments(mu, P):
    phi = np.fft.fft(mu)
    a4 = np.abs(phi) ** 4
    k = np.arange(len(mu))
    return a4.sum(), a4[k % P != 0].sum(), np.abs(phi[1:]).max() if len(mu) > 1 else 0.0


def exact_binary_K(d, b):
    """Exact K_d = P^d * P(x1+x2 = x3+x4 mod P^d) with Fractions (small d)."""
    m = 2 ** d
    mu = [Fraction(0)] * m
    for x in range(m):
        y, ones = x, 0
        for _ in range(d):
            bit = y & 1
            ones += bit
            y = (3 * y + 1) // 2 if bit else y // 2
        mu[x] = b ** ones * (1 - b) ** (d - ones)
    conv = [Fraction(0)] * m
    for i, wi in enumerate(mu):
        if wi:
            for j, wj in enumerate(mu):
                conv[(i + j) % m] += wi * wj
    return m * sum(c * c for c in conv)


def exact_ternary_K(d, a):
    """Exact K_d for the gap law by solving the halving recursion exactly."""
    laws = [[Fraction(1)]]
    for dd in range(1, d + 1):
        m = 3 ** dd
        N = 2 * 3 ** (dd - 1)
        prev = laws[-1]
        # mu(x) = (1-a) mu(2x) + a [2x = 1 mod 3] mu_{dd-1}((2x-1)/3), solved on the cycle
        src = lambda x: a * prev[((2 * x) % m) // 3 % (m // 3)] if (2 * x) % m % 3 == 1 else Fraction(0)
        mu = [Fraction(0)] * m
        # value at 1: going around the cycle x -> 2x
        total, coef, x = Fraction(0), Fraction(1), 1
        for _ in range(N):
            total += coef * src(x)
            coef *= (1 - a)
            x = 2 * x % m
        mu[1] = total / (1 - coef)
        # propagate backwards: mu(x) from mu(2x)
        order, x = [], 1
        for _ in range(N):
            order.append(x)
            x = 2 * x % m
        for x in reversed(order[1:]):
            mu[x] = (1 - a) * mu[2 * x % m] + src(x)
        assert sum(mu) == 1
        laws.append(mu)
    mu = laws[d]
    m = 3 ** d
    conv = [Fraction(0)] * m
    for i, wi in enumerate(mu):
        if wi:
            for j, wj in enumerate(mu):
                if wj:
                    conv[(i + j) % m] += wi * wj
    return m * sum(c * c for c in conv)


print("# Calibration of the float FFT against exact arithmetic")
for d in (6, 9):
    Kx = exact_binary_K(d, Fraction(605, 1000))
    Kf = moments(binary_law(d, 0.605), 2)[0]
    print(f"binary b=0.605 d={d}: exact K = {float(Kx):.17g}, float K = {Kf:.17g}, diff {abs(float(Kx) - Kf):.2e}")
for d in (3, 5):
    Kx = exact_ternary_K(d, Fraction(615, 1000))
    Kf = moments(ternary_laws(d, 0.615)[d], 3)[0]
    print(f"ternary a=0.615 d={d}: exact K = {float(Kx):.17g}, float K = {Kf:.17g}, diff {abs(float(Kx) - Kf):.2e}")

rows = [  # P, bias, j, table R_j, L, dmax
    (2, 0.605, 9, 0.000044635365, 1.00004462, 20),
    (2, 0.627, 16, 0.000015891804, 1.000015888018, 20),
    (3, 0.615, 9, 0.015353682232, 1.013764, 13),
    (3, 0.615, 11, 0.008023040369, 1.0074492, 13),
    (3, 0.630, 25, 0.000556631919, 1.000549343306, 14),
]
cache = {}
for P, bias, j, Rtab, L, dmax in rows:
    key = (P, bias)
    if key not in cache:
        if P == 2:
            laws = [np.array([1.0])] + [binary_law(d, bias) for d in range(1, dmax + 1)]
        else:
            laws = ternary_laws(dmax, bias)
        for d, mu in enumerate(laws):
            assert abs(mu.sum() - 1) < 1e-12 and mu.min() >= 0
        K, R = [1.0], [None]
        for d in range(1, dmax + 1):
            k4, r4, _ = moments(laws[d], P)
            K.append(k4)
            R.append(r4)
            assert abs((K[d] - K[d - 1]) - R[d]) < 1e-11 * max(1, K[d])   # R_d = K_d - K_{d-1}
        cache[key] = (K, R)
    K, R = cache[key]
    print(f"\n# P={P} bias={bias} (table depth j={j})")
    for d in range(1, dmax + 1):
        print(f"  d={d:2d}  K_d={K[d]:.15f}  R_d={R[d]:.15e}")
    if j <= dmax:
        print(f"  R_{j} float = {R[j]:.15e}; table upper bound {Rtab:.12e}; "
              f"table - float = {Rtab - R[j]:.3e}  ({'OK' if R[j] <= Rtab + 1e-14 else 'FAIL'})")
    else:
        ratios = [R[d + 1] / R[d] for d in range(dmax - 4, dmax)]
        print("  R_{d+1}/R_d for the last depths:", " ".join(f"{r:.6f}" for r in ratios))
        guess = R[dmax] * ratios[-1] ** (j - dmax)
        print(f"  geometric extrapolation of R_{j}: {guess:.6e}  (table, from 448 (26): {Rtab:.6e})")
    # lemma R_{m+r} <= K_m R_r for all computed m, r >= 1
    worst = max(R[m + r] / (K[m] * R[r])
                for r in range(1, dmax + 1) for m in range(1, dmax + 1 - r))
    print(f"  lemma R_(m+r) <= K_m R_r (m >= 1): max of R_(m+r)/(K_m R_r) = {worst:.6f} ({'OK' if worst <= 1 + 1e-12 else 'FAIL'})")
    # consequence K_d <= P^j L^d
    worst = max(K[d] / (P ** j * L ** d) for d in range(dmax + 1))
    print(f"  K_d <= P^j L^d: max ratio {worst:.3e} ({'OK' if worst <= 1 else 'FAIL'})")
    # collision probability P^-d K_d against (F1) P^j P^{-(1-eps)d}
print(f"\nElapsed {time.time() - T0:.1f} s")
