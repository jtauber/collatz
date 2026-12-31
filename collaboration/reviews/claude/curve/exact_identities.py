"""Exact checks for curve.md (Claude's first review). Integers and fractions only,
except where a high-precision real is marked.  Written independently of the
author's code.

Heights: h(m,b) = gamma*b - m with gamma = log2 3.  Every sign test on a height
is done exactly:  gamma*B - M > 0  iff  3^B > 2^M  (B, M of any sign).

Run:  python3 -B exact_identities.py
"""
from fractions import Fraction
from math import comb
import random
import sys

sys.setrecursionlimit(10000)


def sign(B, M):
    """Sign of gamma*B - M, exactly."""
    lhs = 3 ** max(B, 0) * 2 ** max(-M, 0)
    rhs = 3 ** max(-B, 0) * 2 ** max(M, 0)
    return (lhs > rhs) - (lhs < rhs)


def less(B1, M1, B2, M2):
    """gamma*B1 - M1 < gamma*B2 - M2, exactly."""
    return sign(B2 - B1, M2 - M1) > 0


def table(M):
    """P[m][b] = number of length-m binary words of weight b whose nonempty
    prefixes all have positive height.  Forward Pascal step with exact cut."""
    P = [[1]]
    for m in range(1, M + 1):
        prev = P[-1]
        row = [0] * (m + 1)
        for b in range(m + 1):
            if sign(b, m) > 0:
                v = 0
                if b <= m - 1:
                    v += prev[b]          # last letter 0
                if b >= 1:
                    v += prev[b - 1]      # last letter 1
                row[b] = v
        P.append(row)
    return P


def Pget(P, m, b):
    if m < 0 or b < 0 or b > m:
        return 0
    return P[m][b]


fails = 0


def need(cond, msg):
    global fails
    if not cond:
        fails += 1
        print("FAIL", msg)


# ---------------------------------------------------------------- (8)
M8 = 200
P = table(max(M8, 30))
POW3 = [3 ** i for i in range(M8 + 2)]
POW2 = [2 ** i for i in range(M8 + 2)]
# nodes with nonzero P: the empty word and the positive heights
nodes = [[a for a in range(j + 1) if P[j][a]] for j in range(M8 + 1)]
count8 = 0
for m in range(1, M8 + 1):
    for b in range(0, m + 1):
        if sign(b, m) <= 0:
            continue
        lhs = m * P[m][b]
        rhs = 0
        for j in range(0, m):
            for a in nodes[j]:
                # h(j,a) < h(m,b)  iff  3^a 2^m < 3^b 2^j
                if POW3[a] * POW2[m] < POW3[b] * POW2[j]:
                    d, k = m - j, b - a
                    if 0 <= k <= d:
                        rhs += P[j][a] * comb(d, k)
        need(lhs == rhs, f"(8) at m={m} b={b}")
        count8 += 1
print(f"(8) as the integer identity m*P(m,b) = sum P(j,a)*C(m-j,b-a): "
      f"checked at all {count8} positive heights with m <= {M8}")

# ------------------------------------------- empty word and ones-first word
for m in range(1, M8 + 1):
    for b in range(1, m + 1):
        if sign(b, m) > 0:
            need(P[m][b] >= 1, f"ones-first positivity m={m} b={b}")
print("P(m,b) >= 1 at every positive height with 1 <= b <= m <= %d" % M8)

# ------------------------------------------------ the operator T, exactly
INF = None  # represents +infinity


def T_value(left, right):
    """(1 + r(x+1)) / (1 + 1/r(x-beta)) with the note's conventions."""
    if left is INF:
        return 1 + right
    if left == 0:
        return Fraction(0)
    return (1 + right) / (1 + 1 / left)


def iterate_T(B0, M0, s, init):
    """(T^s r0)(x) at x = gamma*B0 - M0, exactly.  Level-l values live at
    z = x + j - i*beta = gamma*(B0 - i) - (M0 - j - i), i + j = s - l."""
    prev = []
    for i in range(s + 1):
        j = s - i
        prev.append(init(B0 - i, M0 - j - i))
    for lev in range(1, s + 1):
        cur = []
        for i in range(s - lev + 1):
            j = s - lev - i
            B, Mz = B0 - i, M0 - j - i
            if sign(B, Mz) <= 0:
                cur.append(INF)
            else:
                cur.append(T_value(prev[i + 1], prev[i]))
        prev = cur
    return prev[0]


def r0(B, Mz):
    sg = sign(B, Mz)
    if sg < 0:
        return INF
    return Fraction(0)  # including the exceptional value r0(0) = 0


def r0_wrong(B, Mz):
    sg = sign(B, Mz)
    if sg <= 0:
        return INF  # without the exceptional value at zero
    return Fraction(0)


ST = 40
countT = 0
wrong_differs = 0
for s in range(1, ST + 1):
    for b in range(0, s + 1):
        if sign(b, s) <= 0:
            continue
        want = Fraction(Pget(P, s, b + 1), P[s][b])
        got = iterate_T(b, s, s, r0)
        need(got == want, f"r_s = T^s r_0 at lattice s={s} b={b}: {got} vs {want}")
        countT += 1
        if s <= 12 and iterate_T(b, s, s, r0_wrong) != want:
            wrong_differs += 1
print(f"T^s r_0 equals P(s,b+1)/P(s,b) at all {countT} positive lattice heights, s <= {ST}")
print(f"  without the exceptional value r_0(0)=0 the identity fails at {wrong_differs} of those with s <= 12")

# monotonicity in x and in s at lattice points (sorted by height)
for s in range(1, ST + 1):
    hs = [b for b in range(0, s + 1) if sign(b, s) > 0]
    rat = [Fraction(Pget(P, s, b + 1), P[s][b]) for b in hs]
    need(all(rat[i] >= rat[i + 1] for i in range(len(rat) - 1)), f"monotone in x at s={s}")
print("lattice ratios P(s,b+1)/P(s,b) are nonincreasing in b for every s <= %d" % ST)

# off-lattice: direct path counts f_s at x0 + j - i*beta versus T^s r_0, with
# x0 generic (high-precision real only used for signs; margins printed)
from decimal import Decimal, getcontext
getcontext().prec = 60
LN2 = Decimal(2).ln()
GAMMA = Decimal(3).ln() / LN2
BETA = GAMMA - 1


def f_count(s, x, i, j, memo):
    """f_s at z = x + j - i*beta (paths read backwards from z)."""
    key = (s, i, j)
    if key in memo:
        return memo[key]
    z = x + j - i * BETA
    if s == 0:
        v = 1 if (Decimal(0) <= z < GAMMA) else 0
    elif z <= 0:
        v = 0
    else:
        v = f_count(s - 1, x, i + 1, j, memo) + f_count(s - 1, x, i, j + 1, memo)
    memo[key] = v
    return v


def iterate_T_dec(x, s):
    prev = []
    for i in range(s + 1):
        j = s - i
        z = x + j - i * BETA
        prev.append(INF if z < 0 else Fraction(0))
    for lev in range(1, s + 1):
        cur = []
        for i in range(s - lev + 1):
            j = s - lev - i
            z = x + j - i * BETA
            cur.append(INF if z <= 0 else T_value(prev[i + 1], prev[i]))
        prev = cur
    return prev[0]


offl = 0
for x in [Decimal("0.0731"), Decimal("0.3"), Decimal("0.5123"), Decimal("0.6"),
          Decimal("0.9"), Decimal("1.37"), Decimal("2.2"), Decimal("3.05")]:
    memo = {}
    prev_r = Fraction(0)
    for s in range(1, 23):
        # x + gamma = x + 1 + beta: coordinates i = -1, j = 1
        num = f_count(s, x, -1, 1, memo)
        den = f_count(s, x, 0, 0, memo)
        want = Fraction(num, den) if den else Fraction(0)
        got = iterate_T_dec(x, s)
        need(got == want, f"off-lattice x={x} s={s}")
        need(got >= prev_r, f"monotone in s at x={x} s={s}")
        prev_r = got
        offl += 1
print(f"off-lattice: f_s(x+gamma)/f_s(x) equals T^s r_0 at {offl} (x,s) pairs, 8 values of x, s <= 22;"
      " nondecreasing in s at each x")

# ------------------------------------------------ the tie dictionary
NT = 20000
k = 0
p3 = 1
p2 = 1
ties = 0
bad = 0
for n in range(1, NT + 1):
    p2 *= 2
    while p3 < p2:   # c_n = least k with 3^k >= 2^n
        k += 1
        p3 *= 3
    tied = 2 * p2 < p3 and 3 * p3 < 8 * p2
    b, m = k - 1, n - 1
    x = GAMMA * b - m
    lo, hi = 1 - BETA, 2 - 2 * BETA
    other = (m == int(GAMMA * b)) and lo < x < hi
    if tied:
        ties += 1
    if tied != other:
        bad += 1
# converse: every b with {gamma b} in I gives a tie at n = floor(gamma b)+1
conv_bad = 0
conv = 0
for b in range(1, int(NT / 1.6)):
    m = int(GAMMA * b)
    x = GAMMA * b - m
    if 1 - BETA < x < 2 - 2 * BETA:
        conv += 1
        n, kk = m + 1, b + 1
        ok = 2 ** (n + 1) < 3 ** kk and 3 ** (kk + 1) < 2 ** (n + 3)
        ok = ok and 3 ** (kk - 1) < 2 ** n <= 3 ** kk  # kk = c_n
        if not ok:
            conv_bad += 1
need(bad == 0 and conv_bad == 0, "tie dictionary")
print(f"tie dictionary: {ties} tied dates n <= {NT}; mismatches {bad}; "
      f"converse checked for {conv} values of b, mismatches {conv_bad}")

# ------------------------------------------------ algebraic identities
rnd = random.Random(20261231)


def rq():
    return Fraction(rnd.randint(1, 10 ** 6), rnd.randint(1, 10 ** 6))


ok_alg = True
for _ in range(300):
    beta = rq()
    g = 1 + beta
    C = rq()
    x = beta + rq()
    V = lambda t: beta + C / t
    lhs = V(x) * (1 + V(x - beta)) - V(x - beta) * (1 + V(x + 1))
    rhs = C * (C - beta * g) / (x * (x + 1) * (x - beta))
    ok_alg &= lhs == rhs
    # (6): R0=R(x), R1=R(x+gamma), A mass at x, rho the finite ratio
    R0, R1, A, rho = 1 + rq(), 1 + rq(), rq(), rq()
    Fx = beta * R1 / R0
    Fplus = beta * (R1 + A * rho / beta) / (R0 + A)
    ok_alg &= (Fx - Fplus) == A / (R0 + A) * (Fx - rho)
    # fixed point: R(x)=pRa+qRb, R(x+gamma)=pRb+qRc with q = p*beta
    p_ = rq()
    q_ = p_ * beta
    Ra, Rb, Rc = rq(), rq(), rq()
    Rx, Rxg = p_ * Ra + q_ * Rb, p_ * Rb + q_ * Rc
    F_x = beta * Rxg / Rx
    F_r = beta * Rc / Rb          # F(x+1)
    F_l = beta * Rb / Ra          # F(x-beta)
    ok_alg &= F_x == (1 + F_r) / (1 + 1 / F_l)
    # x <= beta: R(x-beta)=0
    Rx0 = q_ * Rb
    ok_alg &= beta * Rxg / Rx0 == 1 + F_r
    # Delta recursion: TU - Tr = d*(U''-r'') + a*(U'-r')
    U1, r1, U2, r2 = rq() + 1, rq(), rq() + 1, rq()
    TU = (1 + U2) / (1 + 1 / U1)
    Tr = (1 + r2) / (1 + 1 / r1)
    d = U1 / (1 + U1)
    a = (1 + r2) / ((1 + r1) * (1 + U1))
    ok_alg &= TU - Tr == a * (U1 - r1) + d * (U2 - r2)
need(ok_alg, "algebraic identities")
print("algebra, 300 random rational instances each: V-identity in Sec. 3, "
      "jump identity (6), T F = F from (3) (both cases), Delta recursion: all exact")

# constants (high precision)
p = 1 / GAMMA
q = 1 - p
print("beta =", +BETA)
print("p*beta - q =", p * BETA - q, "(mean step)")
print("q + p*beta^2 - beta =", q + p * BETA ** 2 - BETA)
print("q/p - beta =", q / p - BETA)
print("I = (1-beta, 2-2beta) = (%s, %s), |I| = %s" % (
    str(1 - BETA)[:12], str(2 - 2 * BETA)[:12], str(1 - BETA)[:12]))
print("fraction of I below beta = (2beta-1)/(1-beta) =", str((2 * BETA - 1) / (1 - BETA))[:12])
print("1/(50 beta) =", str(1 / (50 * BETA))[:10], "< 1/10")
print("3 - gamma < gamma:", 3 - GAMMA < GAMMA)

print("FAILURES:", fails)
