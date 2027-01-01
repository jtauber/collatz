"""Independent checks of the constants and finite inequalities in confined.md
(Claude review, 1 Jan 2027).  Shares no code with verify_exits.py.

1. Residues of the two first valuations (section 1).
2. Exact survival probability of F_v through odd j <= h (section 4), by a
   letter-by-letter count of compositions (exact integers), and the floors
   p_v = 2^-v (1 - 12/2^v).
3. (7): odd tests R_j >= alpha j + 2 imply 3^j 2^-R_j <= 3/8 for all j, by
   brute force over all letter words of small length.
4. The Markov tail of section 4 and the exponent it gives at h = 200 log n.
5. The numerical margins in sections 2, 5 and 6.
6. Negative-binomial decrement ratios (section 4), exactly, and the size of
   the conditional-probability ratio at moderate sizes.
7. The El Jaouhari block parameters: d_j >= 100 (b_j - b_0), n - d_j < 2 b_j,
   and the first n at which the cut d = floor(0.9 n) satisfies (3).
"""
from fractions import Fraction as Fr
from itertools import product
from math import comb, log, log2, sqrt, ceil, floor
from math import lgamma, exp

ALPHA = log2(3)
MU = 2 - ALPHA


def nstr(x, k):
    return ('%.' + str(k) + 'g') % x


def section(t):
    print("\n== " + t)


# 1 -------------------------------------------------------------------------
section("1. first-valuation residues")
for v, mod in ((4, 32), (6, 128)):
    res = [x for x in range(1, 2 * mod, 2) if ((3 * x + 1) & -(3 * x + 1)) == 1 << v]
    print("v=%d: odd x < %d with v2(3x+1)=v:" % (v, 2 * mod), res)

# 2 -------------------------------------------------------------------------
section("2. exact barrier survival Pr(F_v) through odd j <= h")


def survival(v, h):
    """Pr(e_first = v and R_j >= alpha j + 2 for all odd j <= h).

    R_j = sum of the first j forward letters.  N[s] = exact number of
    surviving letter words with sum s (each has probability 2^-s).  A word
    whose sum exceeds the largest threshold 'top' can never fail later (sums
    only increase), so it is moved to 'safe': from sum s, the next letter
    exceeds top - s with probability 2^-(top-s), i.e. mass N[s] 2^-top.
    """
    def c(j):   # need 2^{R_j} >= 4*3^j, i.e. R_j >= c(j)
        x = 4 * 3 ** j
        return x.bit_length() if x & (x - 1) else x.bit_length() - 1
    if v < c(1):
        return Fr(0)
    top = c(h if h % 2 else h - 1)
    top = max(top, v)
    N = [0] * (top + 1)
    N[v] = 1
    safe_units = 0                      # in units of 2^-top
    for j in range(2, h + 1):
        safe_units += sum(N)
        new = [0] * (top + 1)
        run = 0
        for s in range(1, top + 1):     # new[s] = sum_{s' < s} N[s']
            run += N[s - 1]
            new[s] = run
        if j % 2 == 1:
            cj = c(j)
            for s in range(min(cj, top + 1)):
                new[s] = 0
        N = new
    total_units = safe_units + sum(N[s] << (top - s) for s in range(top + 1))
    return Fr(total_units, 2 ** top)


for v in (4, 6):
    pv = Fr(1, 2 ** v) * (1 - Fr(12, 2 ** v))
    vals = []
    for h in (1, 3, 9, 41, 101, 201, 401):
        vals.append((h, survival(v, h)))
    print("v=%d floor p_v = %s = %.12f" % (v, pv, float(pv)))
    for h, val in vals:
        print("   h=%3d  Pr(F_v) = %.14f   ratio to p_v %.4f" % (h, float(val), float(val / pv)))
    assert all(val > pv for _, val in vals)

# 3 -------------------------------------------------------------------------
section("3. odd tests imply (7) for every j (brute force, letters 1..L)")
count = 0
worst = Fr(0)
for n in range(1, 8):
    for word in product(range(1, 8), repeat=n):   # forward letters f_1..f_n (larger letters only help)
        R = 0
        ok = True
        gains = []
        for j, f in enumerate(word, 1):
            R += f
            g = Fr(3 ** j, 2 ** R)
            gains.append(g)
            if j % 2 == 1 and g > Fr(1, 4):
                ok = False
                break
        if ok:
            count += 1
            m = max(gains)
            assert m <= Fr(3, 8)
            worst = max(worst, m)
print("words passing the odd tests:", count, " max gain over all j:", worst, "(<= 3/8)")

# 3b: the transcript line "compositions 395693 barrier passes 23625 8513" of
# verify_exits.py, recomputed by a DP over forward letters (not enumeration):
# words of n letters (n = 1..10) with total 2n+2, first forward letter v,
# passing R_j >= alpha j + 2 at every odd j.
total_all = sum(comb(2 * n + 1, n - 1) for n in range(1, 11))
passes = {}
for v in (4, 6):
    cnt = 0
    for n in range(1, 11):
        S = 2 * n + 2
        dp = {v: 1} if 2 ** v >= 4 * 3 else {}
        for j in range(2, n + 1):
            new = {}
            for r, c in dp.items():
                for f in range(1, S - r - (n - j) + 1):
                    R = r + f
                    if j % 2 == 1 and 2 ** R < 4 * 3 ** j:
                        continue
                    new[R] = new.get(R, 0) + c
            dp = new
        cnt += dp.get(S, 0)
    passes[v] = cnt
print("3b. compositions of 2n+2 into n parts, n<=10:", total_all,
      " passing (v=4, v=6):", passes[4], passes[6])
assert (total_all, passes[4], passes[6]) == (395693, 23625, 8513)

# 4 -------------------------------------------------------------------------
section("4. Markov tail")
eta = sqrt(3) / (2 * sqrt(2) - 1)
print("E 2^{-e/2} = 1/(2 sqrt2 - 1) =", nstr(1 / (2 * sqrt(2) - 1), 12))
print("eta = sqrt3/(2sqrt2-1) =", nstr(eta, 15), " (< 1)")
print("eta^(200 log n) = n^(200 log eta) = n^", nstr(200 * log(eta), 8))
# Markov bound is an upper bound on the exact lower tail: spot check j = 1..60
for j in (5, 11, 21, 41, 61):
    # exact Pr(R_j < alpha j + 2): R_j = s with prob C(s-1,j-1) 2^-s
    cut = (4 * 3 ** j).bit_length() - 1  # 2^s < 4*3^j  <=>  s <= cut (4*3^j is not a power of 2)
    exact = sum(Fr(comb(s - 1, j - 1), 2 ** s) for s in range(j, cut + 1))
    print("   j=%2d exact %.3e  Markov 2*eta^j %.3e" % (j, float(exact), float(2 * eta ** j)))
    assert float(exact) <= 2 * eta ** j

# 5 -------------------------------------------------------------------------
section("5. margins")
print("1.8 - alpha - 0.02 =", nstr(1.8 - ALPHA - 0.02, 10), "(> 0, section 2)")
print("0.1 mu - 0.02     =", nstr(0.1 * MU - 0.02, 10), "(> 0, (4))")
print("3 - alpha         =", nstr(3 - ALPHA, 10), "; 2^(alpha-3) =", nstr(2 ** (ALPHA - 3), 10), "(= 3/8)")
print("log2(3/2) (length of the s-interval in section 5) =", nstr(log2(1.5), 10))
print("|s-2n| <= mu^(3/2)/2 sqrt(n) + O(1) in section 5: mu^(3/2)/2 =", nstr(MU ** 1.5 / 2, 8))
# section 6: |s - 2n| <= 1 + mu (H+1) sqrt(l) <= (H+3) sqrt(n) since n >= l/mu
for H in (0, 1, 5, 50):
    lhs_coeff = MU * (H + 1)                 # times sqrt(l)
    rhs_coeff = (H + 3) / sqrt(MU)        # times sqrt(l), using sqrt(n) >= sqrt(l/mu)
    print("   H=%2d: mu(H+1) = %s < (H+3)/sqrt(mu) = %s" % (H, nstr(lhs_coeff, 6), nstr(rhs_coeff, 6)))
    assert lhs_coeff < rhs_coeff
# floors in section 4
print("p_4 =", Fr(1, 16) * (1 - Fr(12, 16)), " p_6 =", Fr(1, 64) * (1 - Fr(12, 64)))
print("E 2^-e = sum 4^-j =", Fr(1, 3), "exactly, so E A_k = 1 and E B_t = t/3; partial sum to 59 differs by", float(Fr(1, 3) - sum(Fr(1, 4 ** j) for j in range(1, 60))))

# 6 -------------------------------------------------------------------------
section("6. negative-binomial ratios")


def pi(b, u):
    return Fr(comb(u - 1, b - 1), 2 ** u) if u >= b >= 1 else Fr(0)


n_checked = 0
for b in range(2, 41):
    for u in range(b + 1, 4 * b + 2):
        assert pi(b, u - 1) / pi(b, u) == Fr(2 * (u - b), u - 1)
        assert pi(b - 1, u - 1) / pi(b, u) == Fr(2 * (b - 1), u - 1)
        n_checked += 1
print("decrement identities hold exactly on", n_checked, "pairs (b,u)")
# size of 2^w pi_{b-h}(u-w)/pi_b(u) - 1 over |u-2b| <= b^{3/5}, h <= w <= 3h
for b, h in ((10 ** 4, 20), (10 ** 5, 40), (10 ** 6, 60), (10 ** 7, 80)):
    worst_dev = 0.0
    lo, hi = int(2 * b - b ** 0.6), int(2 * b + b ** 0.6)

    def lbinom(N, K):
        return lgamma(N + 1) - lgamma(K + 1) - lgamma(N - K + 1)
    for u in (lo, 2 * b, hi):
        for w in (h, 2 * h, 3 * h):
            # 2^w pi_{b-h}(u-w)/pi_b(u) = C(u-w-1,b-h-1)/C(u-1,b-1) * 2^w * 2^{-(u-w)} * 2^u / 2^w ... :
            # pi_{b-h}(u-w) = C(u-w-1,b-h-1) 2^{-(u-w)},  pi_b(u) = C(u-1,b-1) 2^{-u}
            r = exp(lbinom(u - w - 1, b - h - 1) - lbinom(u - 1, b - 1) + w * log(2))
            worst_dev = max(worst_dev, abs(r - 1))
    print("   b=%8d h=%3d: max |ratio - 1| over window and w in {h,2h,3h} = %s"
          % (b, h, nstr(worst_dev, 4)))

# 7 -------------------------------------------------------------------------
section("7. block parameters and the onset of (3)")
b = [10 ** 6]
while b[-1] < 10 ** 13:
    b.append(b[-1] + b[-1] // 100)
d = [0]
for x in b:
    d.append(d[-1] + x)
for j in range(len(b) - 1):
    assert d[j] >= 100 * (b[j] - b[0])
q = [b[i] + (b[i + 1] // 4) for i in range(len(b) - 1)]
assert all(q[i] < 2 * b[i] for i in range(len(q)))


def j_of(n):
    # last generation with Q_j = d_j + floor(b_j/4) <= n
    j = None
    for i in range(len(b) - 1):
        if d[i] + b[i] // 4 <= n:
            j = i
    return j


def check3(n):
    j = j_of(n)
    if j is None:
        return False
    dd = floor(0.9 * n)
    if dd > d[j]:
        return False
    assert n - d[j] < 2 * b[j]
    tol = sum(ceil(b[i] ** 0.6) for i in range(j))
    worst_partial = max(b[i] + ceil(b[i] ** 0.6) for i in range(j)) if j else 0
    return tol + worst_partial <= 0.02 * n


onset = None
for e10 in [x / 10 for x in range(60, 130)]:
    n = int(10 ** e10)
    if check3(n):
        onset = n
        break
print("smallest tested n = 10^(k/10) with d <= d_j and |D_i - 2i| <= .02n guaranteed:",
      onset, "(about 10^%.1f)" % log(onset, 10))
n = onset
print("   at that n: j =", j_of(n), " b_j =", b[j_of(n)], " t = n - floor(.9n) =", n - floor(0.9 * n))
print("All constant and finite checks passed.")
