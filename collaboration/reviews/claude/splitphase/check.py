"""SplitPhase: independent checks (Claude, 1 Jan 2027).
1. c_k = E min(1, A_k) from exact binomial sums (integers), k <= 1600; sum of c_k.
2. U_j by the recursion (2) in floats (all terms positive); B_inf,d as the tail sum / U(1); the budget table.
3. V_j and (4).
4. (5): sqrt(k) rho^-k c_k against psi(k kappa).
5. (8)-(9): Fourier coefficients of F_inf, summed, and the maximum deviation on a grid.
6. Theorem 1 at n = 12 by Monte Carlo (independent of the identity's proof)."""
import math, cmath, random
from fractions import Fraction
K = 1600; kappa = math.log2(3)
c = [0.0] * (K + 1)
for k in range(1, K + 1):
    s = math.floor(k * kappa)
    assert 2**s < 3**k < 2**(s + 1)
    b = 1; hi = 0; lo = 0          # b = C(s, i)
    for i in range(0, s + 1):
        if i >= k: hi += b
        else: lo += b * 3**i
        b = b * (s - i) // (i + 1)
    c[k] = float(Fraction(hi, 2**s) + Fraction(lo, 4**s))
print("c_1..c_5 =", [round(x, 10) for x in c[1:6]], " sum c_k (k<=1600) = %.11f" % sum(c[1:]))
# direct check of c_1: E min(1, 3 * 2^-e) = 1/2 * 1 + sum_{e>=2} 2^-e * 3 * 2^-e = 1/2 + 3/12 = 3/4
print("c_1 = 3/4 directly:", abs(c[1] - 0.75) < 1e-15)
U = [1.0] + [0.0] * K
for k in range(1, K + 1):
    U[k] = sum(U[m] * c[k - m] for m in range(k)) / k
U1 = sum(U)
print("U(1) = %.15f   max_j U_j/0.95^j = %.4f" % (U1, max(U[j] / 0.95**j for j in range(K + 1))))
tail = [0.0] * (K + 2)
for j in range(K, -1, -1): tail[j] = tail[j + 1] + U[j]
B = lambda d: tail[d] / U1
print("B_inf,d for d = 1,2,3,10,20,50,100:", ["%.12g" % B(d) for d in (1, 2, 3, 10, 20, 50, 100)])
print("B_inf,53 = %.8f   B_inf,54 = %.8f" % (B(53), B(54)))
for tgt, name in ((0.5, "1/2"), (0.1, "1/10"), (0.05, "1/20"), (0.01, "1/100"), (0.001, "1/1000"),
                  (2.0**-20, "2^-20"), (2.0**-32, "2^-32"), (2.0**-64, "2^-64"), (2.0**-100, "2^-100")):
    d = next(d for d in range(1, K) if B(d) <= tgt)
    print("target %-7s least d = %4d   B(d-1)/target = %.6f   B(d)/target = %.6f" % (name, d, B(d - 1) / tgt, B(d) / tgt))
V = [1.0] + [0.0] * K
for k in range(1, K + 1):
    V[k] = sum(V[m] * (2 - c[k - m]) for m in range(k)) / k
dU1 = sum(j * U[j] for j in range(K + 1))
print("(4): V_j - (j+1)/U(1) - U'(1)/U(1)^2 at j = 10, 50, 200:", ["%.2e" % (V[j] - (j + 1) / U1 - dU1 / U1**2) for j in (10, 50, 200)])
q0 = math.log2(kappa / (kappa - 1)); rho = 3**(q0 - 1) / (2**q0 - 1)
a = (q0 - 1) * math.log(2); b_ = (2 - q0) * math.log(2); sig = math.sqrt(2 * math.pi * kappa * (kappa - 1))
def psi(x):
    x = x % 1.0
    return (math.exp(-a * x) / (1 - math.exp(-a)) + math.exp(-b_ * (1 - x)) / (1 - math.exp(-b_))) / sig
print("rho = %.14f  a = %.6f  b = %.6f  psi(0)-psi(1-) = %.2e" % (rho, a, b_, psi(0.0) - psi(1 - 1e-15)))
for k in (50, 100, 200, 400, 800, 1600):
    g = math.sqrt(k) * c[k] / rho**k
    print("(5) k=%4d  sqrt(k) rho^-k c_k = %.6f  psi(k kappa) = %.6f  k*(difference) = %.4f" % (k, g, psi(k * kappa), k * (g - psi(k * kappa))))
# (8): log U(z) = sum c_k z^k / k, with c_k for k > K from (5)
def logU(w):
    """log U(w / rho) for |w| <= 1: sum of (rho^-k c_k) w^k / k, with (5) for k > K."""
    s = sum(c[k] / rho**k * w**k / k for k in range(1, K + 1))
    s += sum(psi(k * kappa) / math.sqrt(k) * w**k / k for k in range(K + 1, 40 * K))
    return s
Urho = cmath.exp(logU(1.0)).real
psihat = lambda j: (a + b_) / (sig * (a + 2j * math.pi * j) * (b_ - 2j * math.pi * j))
mean = psihat(0).real * Urho / (U1 * (1 - rho))
J = 400; coef = {}
for j in range(1, J + 1):
    z = cmath.exp(-2j * math.pi * j * kappa)
    coef[j] = psihat(j) * cmath.exp(logU(z)) / (U1 * (1 - rho * cmath.exp(2j * math.pi * j * kappa)))
rel = 2 * sum(abs(v) for v in coef.values()) / mean
print("F_inf mean = %.8f;  2*sum_{j<=%d} |coef_j| / mean = %.1f ppb (program's certified bound 45404)" % (mean, J, rel * 1e9))
grid = [i / 4000 for i in range(4000)]
dev = max(abs(2 * sum((v * cmath.exp(2j * math.pi * j * x)).real for j, v in coef.items() if j <= 200)) for x in grid[::4]) / mean
print("max_x |F_inf(x)/mean - 1| (harmonics <= 200, grid 1/1000) = %.1f ppb" % (dev * 1e9))
# Theorem 1 by simulation at n = 12
random.seed(20270101); n = 12; T = 400000; counts = [0] * (n + 1)
def geo(p):
    e = 1
    while random.random() >= p: e += 1
    return e
for _ in range(T):
    i = random.randrange(n + 1)
    x = 0.0; X = [0.0]
    for j in range(1, n + 1):
        x += kappa - geo(0.75 if j <= i else 0.5); X.append(x)
    counts[sum(1 for y in X if y > X[i])] += 1
Vn = V
print("Theorem 1 at n=12 (simulation, %d samples) vs U_j V_{n-j}/(n+1):" % T)
for j in range(0, 6):
    ex = U[j] * Vn[n - j] / (n + 1); sd = math.sqrt(ex * (1 - ex) / T)
    print("  j=%d  simulated %.5f  exact %.5f  (z = %+.2f)" % (j, counts[j] / T, ex, (counts[j] / T - ex) / sd))
