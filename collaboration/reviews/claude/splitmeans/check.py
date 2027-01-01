"""SplitMeans second review (Claude, 1 January 2027): independent checks. Standard library only; my own code.
T is applied exactly (rationals) to finite-depth vectors by summing the gaps in classes modulo the order of 2."""
from fractions import Fraction as Fr
import math

def T(g, d):
    """g on Z/3^d (zero off units allowed) -> T g on Z/3^(d+1)."""
    M = 3**(d + 1); L = 2 * 3**d  # order of 2 modulo 3^(d+1)
    tail = 1 - Fr(1, 4**L)
    out = []
    for y in range(M):
        s = Fr(0)
        if y % 3:
            for c in range(1, L + 1):
                if pow(2, c, 3) * y % 3 == 1:
                    s += Fr(9, 4**c) * g[((pow(2, c, M) * y % M) - 1) // 3 % 3**d]
        out.append(s / tail)
    return out

def t_rows(n):
    rows = [[Fr(1)]]
    for j in range(n):
        rows.append(T(rows[-1], j))
    return rows  # rows[j] = t_j on Z/3^j

def pmean(vals, u):
    vals = [float(v) for v in vals]
    if u == '-inf': return min(vals)
    if u == 0: return math.exp(sum(math.log(v) for v in vals) / len(vals))
    return (sum(v**u for v in vals) / len(vals))**(1 / u)

def G(h, r, u):
    """G_{r,u} h = P_{r,u} T h on units mod 3^r (floats out, exact T inside when h is rational)."""
    th = T(h, r); M = 3**r
    return [pmean([th[z + a * M] for a in range(3)], u) if z % 3 else 0.0 for z in range(M)]

# 1. constants
H = lambda y: y * math.log2(y) - (y - 1) * math.log2(y - 1)
kappa = math.log2(3)
lo, hi = 1.5, 2.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if H(mid) < kappa else (lo, mid)
ystar = (lo + hi) / 2; alpha = 2 * (ystar - kappa)
qstar = math.log2(ystar / (ystar - 1)); ustar = qstar / 2
lam = lambda q: 3**(q - 1) / (2**q - 1)
print(f"y* = {ystar:.10f}  alpha = {alpha:.10f}  alpha/2 = {alpha / 2:.10f}  1/(2 alpha) = {1 / (2 * alpha):.8f}")
print(f"q* = {qstar:.8f}  u* = {ustar:.8f}  log2 lambda_q* + alpha u* = {math.log2(lam(qstar)) + alpha * ustar:.2e}")

# 2. the variational expression of §2 (corrected body): (u-1)k + sup_a { u(H(a)+k-2a) + (1-u) min(H(a),k) }
def var(u):
    best = -1e9
    for i in range(1, 400001):
        a = 1 + i * 1e-5
        best = max(best, u * (H(a) + kappa - 2 * a) + (1 - u) * min(H(a), kappa))
    return (u - 1) * kappa + best
worst = 0.0
for u in (0.1, 0.3, 0.5, ustar, 0.7, 0.8, 0.9, 1.0):
    want = -alpha * u if u <= ustar else math.log2(lam(2 * u))
    worst = max(worst, abs(var(u) - want))
    print(f"  u = {u:.4f}: sup = {var(u):+.8f}, formula = {want:+.8f}")
print(f"variational expression vs (4): largest difference {worst:.1e} (grid step 1e-5 in a)")

# 3. (1)-(2) at small depth: min t_j on units against 2^(-alpha j); the u*-moment against lambda_q*^j
rows = t_rows(8)
for j in (2, 4, 6, 8):
    tj = rows[j]; units = [float(v) for y, v in enumerate(tj) if y % 3]
    mom = sum(v**ustar for v in units) / 3**j
    print(f"  j = {j}: -log2(min t_j)/j = {-math.log2(min(units)) / j:.4f} (limit alpha = {alpha:.4f}, from above);"
          f"  int t_j^u* = {mom:.6f} <= lambda^j = {lam(qstar)**j:.6f}: {mom <= lam(qstar)**j}")

# 4. the witness of (6): v = t_{s+1}, c = M_u(t_{s+1}/t_1), h = sum_{j<s} c^(-j/s) G^j v, and G h >= c^(1/s) h
print("witness of (6): least value of (G h)/(c^(1/s) h) over the unit cells mod 3^(s+1) (must be >= 1)")
for s in (1, 2, 3, 4):
    r = s + 1; v = rows[r]; t1 = rows[1]
    line = []
    for u in ('-inf', -1, 0, 0.5, ustar, 1):
        units = [z for z in range(3**r) if z % 3]
        c = pmean([v[z] / t1[z % 3] for z in units], u)
        Gj = [float(x) for x in v]; h = [0.0] * 3**r
        for j in range(s):
            h = [a + c**(-j / s) * b for a, b in zip(h, Gj)]
            Gj = G(Gj, r, u)
        # G^s v >= c v, the step before (6)
        step = min(Gj[z] / (c * float(v[z])) for z in units)
        gh = G(h, r, u)
        least = min(gh[z] / (c**(1 / s) * h[z]) for z in units)
        line.append(f"u={u if isinstance(u, str) else round(u, 3)}: {least:.6f} (G^s v / c v >= {step:.6f})")
    print(f"  s = {s}: " + "; ".join(line))

# 5. (5) itself: P_{b+k,u}(T^k v) >= T^k(P_{b,u} v), on random positive v of depth b+1, k = 1, 2
import random
random.seed(20270101)
def P(vec, d_from, d_to, u):
    """conditional power mean from depth d_from down to depth d_to on unit cells (zero elsewhere)."""
    M = 3**d_to
    return [pmean([vec[z + a * M] for a in range(3**(d_from - d_to))], u) if z % 3 else 0.0 for z in range(M)]
least5 = 1e9; cases = 0
for b in (1, 2):
    for k in (1, 2):
        for u in ('-inf', -1, 0, 0.5, 1):
            for trial in range(4):
                d = b + 1
                v = [Fr(random.randint(1, 50), random.randint(1, 50)) if z % 3 else Fr(0) for z in range(3**d)]
                left = v
                for i in range(k): left = T(left, d + i)            # depth d + k
                left = P(left, d + k, b + k, u)
                right = [Fr(x).limit_denominator(10**12) for x in P(v, d, b, u)]
                for i in range(k): right = T(right, b + i)          # depth b + k
                for z in range(3**(b + k)):
                    if z % 3:
                        least5 = min(least5, left[z] / float(right[z])); cases += 1
print(f"(5): least ratio left/right over {cases} unit cells and 80 random vectors: {least5:.6f} (must be >= 1)")
