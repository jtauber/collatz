"""Independent check of the steps behind the reply on rStation 545 (first Syracuse jump).

Exact integer arithmetic for the counts; floating point only for the two exponents.
Run: python3 -I jump545.py
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, log2


def floor_mul_log2_3(k, extra=0):
    """floor(k*log2(3)) + extra*... : largest a with 2^a <= 3^k."""
    return (3 ** k).bit_length() - 1


def shortcut(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def syracuse_jump(n, L):
    """Endpoint after L Syracuse steps and the number S of shortcut steps used."""
    S = 0
    for _ in range(L):
        n = 3 * n + 1
        while n % 2 == 0:
            n //= 2
            S += 1
    return n, S


def tail(d, k):
    """Pr(Bin(d, 1/2) >= k) as a fraction."""
    return Fraction(sum(comb(d, i) for i in range(max(k, 0), d + 1)), 2 ** d)


# 1. The table m_L(j, x): direct iteration against compositions, and x < 3^j.
for L in range(1, 15):
    direct = Counter()
    for n in range(1, 2 ** L, 2):
        x, j = n, 0
        for _ in range(L):
            j += x & 1
            x = shortcut(x)
        assert x < 3 ** j
        direct[(j, x)] += 1
    model = Counter()
    for j in range(1, L + 1):
        mod = 3 ** j
        inv2 = pow(2, -1, mod)
        for cut in combinations(range(1, L), j - 1):  # partial sums D_1 < ... < D_j = L
            D = list(cut) + [L]
            z = sum(3 ** i * pow(inv2, D[i], mod) for i in range(j)) % mod
            model[(j, z)] += 1
    assert direct == model, L
print("1. m_L(j,x) from odd starts below 2^L equals the count of compositions with the stated residue, L = 1..14; every endpoint is below 3^j")

# 2. Survival and the necessary test, by direct iteration.
print("2. L: odd L-bit starts whose first Syracuse jump does not descend / passing the test 'at least L odd steps in the first floor(alpha L)'")
for L in range(3, 19):
    aL = floor_mul_log2_3(L)          # floor(alpha L)
    d = aL - L
    surv = test = 0
    for n in range(2 ** (L - 1) + 1, 2 ** L, 2):
        end, S = syracuse_jump(n, L)
        s = end >= n
        assert s == (S <= aL), (L, n)  # Theorem 2(1) of 545 as used
        x, odd = n, 0
        for _ in range(L + d):
            odd += x & 1
            x = shortcut(x)
        t = odd >= L
        assert (not s) or t            # the test is necessary
        surv += s
        test += t
    print(f"   {L:2d}: {surv:5d} / {test:5d}")

# 3. Eligible endpoints: |S_j| / 3^j <= 2 Pr(Bin(d,1/2) >= L-j) for feasible j.
worst = Fraction(0)
for L in range(3, 15):
    d = floor_mul_log2_3(L) - L
    for j in range(max(1, L - d), L + 1):
        assert 3 ** j >= 2 ** d
        ok = 0
        for x in range(3 ** j):
            y, odd = x, 0
            for _ in range(d):
                odd += y & 1
                y = shortcut(y)
            ok += odd >= L - j
        bound = 2 * tail(d, L - j)
        assert Fraction(ok, 3 ** j) <= bound
        worst = max(worst, Fraction(ok, 3 ** j) / bound)
print(f"3. eligible endpoints: fraction is at most twice the binomial tail for all feasible j, L = 3..14; largest ratio to the bound {float(worst):.4f}")

# 4. The union bound itself: survivors <= sum over j of m_L mass on eligible endpoints.
for L in range(3, 15):
    d = floor_mul_log2_3(L) - L
    total = 0
    for n in range(1, 2 ** L, 2):
        x, j = n, 0
        for _ in range(L):
            j += x & 1
            x = shortcut(x)
        y, odd = x, 0
        for _ in range(d):
            odd += y & 1
            y = shortcut(y)
        total += odd >= L - j
    surv = sum(syracuse_jump(n, L)[0] >= n for n in range(2 ** (L - 1) + 1, 2 ** L, 2))
    assert surv <= total
print("4. survivors are at most the number of odd starts below 2^L whose checkpoint endpoint is eligible, L = 3..14")

# 5. The two exponents.
H = lambda p: -p * log2(p) - (1 - p) * log2(1 - p)
I = lambda p: 1 - H(p)
s = log2(3) - 1
A = lambda t: I(t)
B = lambda t: s / 2 * I((1 - t) / s)
for t in (0.600124, 0.6):
    print(f"5. t = {t}: prefix saving {A(t):.9f}, suffix saving {B(t):.9f}, suffix fraction {(1 - t) / s:.6f}")
assert min(A(0.600124), B(0.600124)) > 0.0291218 and min(A(0.6), B(0.6)) > 0.02904
lo, hi = 0.55, 0.70
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if A(mid) < B(mid) else (lo, mid)
x, y = log2(lo / (1 - lo)), log2(((1 - lo) / s) / (1 - (1 - lo) / s)) / 2
print(f"   crossing at t = {lo:.10f}, common saving {A(lo):.9f}, power of the length {0.5 - x / (4 * (x + y)):.5f}")
