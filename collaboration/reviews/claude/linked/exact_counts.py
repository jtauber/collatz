"""Exact Pascal counts for linked.md (31 Dec review).

Independent of the note's code (the note has none).  For every tied date
5 <= n <= NMAX it computes, with exact integers:

  * c_{n-1} = k-1 (needed for the link bijection);
  * A_r = P_{n-1-r,k-1}, and checks A_r = |H_r| = |J_r| style identities:
      P_{n-1,k} = sum_{r>=1} A_r          (every last-zero word is P10^r)
      A_r - A_{r+1} = T_r = P_{n-r-2,k-2}  (type-r roots, all_links §5)
  * the ratio rho_r = A_r / (N_1 (1+r) q^r)  for (3):
      min over 0<=r<=sqrt(n), max over all r<=n-k;
  * the tail ratio  sum_{r>=D} A_r / (N_1 (1+D) q^D)  for (4), 1<=D<=sqrt(n);
  * depth-D comparability (linked §1): P_{n-D,u}/P_{n,k} over relevant u,
    for D<=6, and the elementary bound P_{n-D,u} <= P_{n,k};
  * the cycle-lemma bound s*P_{s,b} >= C(s,b)*(height/beta) at every
    (s,b) used above (Paper 4, App. A.2);
  * x_* = gamma(k-1)-(n-1) range;
  * all_links uses: T_1/N_1, T_2/N_1 and the long-family fraction
      sum_{t>R}(t+1)T_t / P_{n,k}  versus (1+R)^2 q^R.

Positivity: a word is positive iff A_j >= c_j = ceil(j log_3 2) for all j,
i.e. 3^{A_j} >= 2^j; all tests are exact integer comparisons.
"""
import math, sys
from fractions import Fraction
from decimal import Decimal, getcontext

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 2500
DMAX = 6

def c(j):
    # least a with 3^a >= 2^j
    a = (j * 63093) // 100000  # lower estimate of j*log_3 2
    while 3 ** a < 2 ** j:
        a += 1
    while a > 0 and 3 ** (a - 1) >= 2 ** j:
        a -= 1
    return a

C = [c(j) for j in range(NMAX + 2)]

def tied(n):
    k = C[n]
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)

ties = [n for n in range(5, NMAX + 1) if tied(n)]

# which (s,u) values we need
need = set()
for n in ties:
    k = C[n]
    need.add((n, k))
    need.add((n - 1, k))
    for r in range(0, n - k + 2):
        need.add((n - 1 - r, k - 1))
    for t in range(0, n - k + 2):
        need.add((n - t - 2, k - 2))
    for D in range(1, DMAX + 1):
        for u in range(k - D, k + 1):
            need.add((n - D, u))
need_by_s = {}
for (s, u) in need:
    need_by_s.setdefault(s, set()).add(u)

# exact DP over positive words
P = {}
row = {0: 1}  # s = 0
if 0 in need_by_s:
    for u in need_by_s[0]:
        P[(0, u)] = row.get(u, 0)
for s in range(1, NMAX + 1):
    cs = C[s]
    new = {}
    for u, v in row.items():
        # append 0
        if u >= cs:
            new[u] = new.get(u, 0) + v
        # append 1
        if u + 1 >= cs:
            new[u + 1] = new.get(u + 1, 0) + v
    row = new
    for u in need_by_s.get(s, ()):
        P[(s, u)] = row.get(u, 0)

getcontext().prec = 50
LOG2_3 = Decimal(3).ln() / Decimal(2).ln()
gamma = float(LOG2_3)
beta = gamma - 1
p = 1 / gamma
q = 1 - p
print(f"gamma = log2 3 = {LOG2_3:.30f}")
print(f"p = {Decimal(1)/LOG2_3:.20f}, q = {1-Decimal(1)/LOG2_3:.20f}")
print(f"x_* interval (2-gamma, 4-2gamma) = ({2-LOG2_3:.12f}, {4-2*LOG2_3:.12f})")
print(f"ties 5..{NMAX}: {len(ties)}; first ten {ties[:10]}")

def P_(s, u):
    if s < 0 or u < 0 or u > s:
        return 0
    return P[(s, u)]

bad = []
rho_lo = (9e9, None); rho_hi = (0, None)
rho_lo200 = (9e9, None); rho_hi200 = (0, None)
tail_lo = (9e9, None); tail_hi = (0, None)
tail_lo200 = (9e9, None); tail_hi200 = (0, None)
comp_lo = {D: (9e9, None) for D in range(1, DMAX + 1)}
comp_hi = {D: (0, None) for D in range(1, DMAX + 1)}
comp_lo100 = {D: (9e9, None) for D in range(1, DMAX + 1)}
comp_hi100 = {D: (0, None) for D in range(1, DMAX + 1)}
T1_lo = (9e9, None); T2_lo = (9e9, None)
T1_lo30 = (9e9, None); T2_lo30 = (9e9, None)
lf_hi = {R: (0, None) for R in range(1, 16)}
xs_lo, xs_hi = 9, -9
cyc_checked = 0
N0_over_N1_hi = 0

LQ = math.log(q)
def ratio(num, den, r):
    # num/(den*(1+r)*q^r) via logs (num, den exact ints)
    if num == 0:
        return 0.0
    return math.exp(math.log(num) - math.log(den) - math.log(1 + r) - r * LQ)

def upd_lo(cur, val, tag):
    return (val, tag) if val < cur[0] else cur
def upd_hi(cur, val, tag):
    return (val, tag) if val > cur[0] else cur

for n in ties:
    k = C[n]
    if C[n - 1] != k - 1:
        bad.append(("c_{n-1}", n))
    l, b = n - 1, k - 1
    xs = (Decimal(b) * LOG2_3 - l)
    xs_lo = min(xs_lo, float(xs)); xs_hi = max(xs_hi, float(xs))
    N1 = P_(l, b); N0 = P_(l, k); Pnk = P_(n, k)
    if N0 + N1 != Pnk:
        bad.append(("N0+N1", n))
    A = [P_(l - r, b) for r in range(0, n - k + 2)]
    if A[n - k + 1] != 0 or A[n - k] == 0:
        bad.append(("A_r support", n))
    if sum(A[1:]) != N0:
        bad.append(("N0=sum A_r", n))
    T = [P_(n - t - 2, k - 2) for t in range(0, n - k + 1)]
    for r in range(0, n - k + 1):
        if A[r] - A[r + 1] != T[r]:
            bad.append(("A_r-A_{r+1}=T_r", n, r))
    N0_over_N1_hi = max(N0_over_N1_hi, N0 / N1)
    sq = math.isqrt(n)
    for r in range(0, n - k + 1):
        val = ratio(A[r], N1, r)
        if r <= sq:
            rho_lo = upd_lo(rho_lo, val, (n, r))
            if n >= 200:
                rho_lo200 = upd_lo(rho_lo200, val, (n, r))
        rho_hi = upd_hi(rho_hi, val, (n, r))
        if n >= 200:
            rho_hi200 = upd_hi(rho_hi200, val, (n, r))
    # (4)
    suff = [0] * (n - k + 2)
    acc = 0
    for r in range(n - k, -1, -1):
        acc += A[r]; suff[r] = acc
    for D in range(1, min(sq, n - k) + 1):
        val = ratio(suff[D], N1, D)
        tail_lo = upd_lo(tail_lo, val, (n, D)); tail_hi = upd_hi(tail_hi, val, (n, D))
        if n >= 200:
            tail_lo200 = upd_lo(tail_lo200, val, (n, D)); tail_hi200 = upd_hi(tail_hi200, val, (n, D))
    # depth-D comparability, relevant weights
    for D in range(1, DMAX + 1):
        m = n - D
        for u in range(k - D, k + 1):
            if u < C[m] or u > m:
                continue
            Pm = P_(m, u)
            if Pm == 0:
                bad.append(("relevant weight empty", n, D, u)); continue
            if Pm > Pnk:
                bad.append(("P_{m,u} <= P_{n,k} fails", n, D, u))
            val = Pm / Pnk
            comp_lo[D] = upd_lo(comp_lo[D], val, (n, u - k))
            comp_hi[D] = upd_hi(comp_hi[D], val, (n, u - k))
            if n >= 100:
                comp_lo100[D] = upd_lo(comp_lo100[D], val, (n, u - k))
                comp_hi100[D] = upd_hi(comp_hi100[D], val, (n, u - k))
    # cycle lemma: s*P_{s,b} >= C(s,b)*h/beta (exact via Fraction of logs? use Decimal)
    def cyc(s, bb):
        h = Decimal(bb) * LOG2_3 - s
        if h <= 0:
            return True
        lhs = Decimal(s * P_(s, bb))
        rhs = Decimal(math.comb(s, bb)) * h / (LOG2_3 - 1)
        return lhs >= rhs
    getcontext().prec = 60
    for r in range(0, min(n - k, sq + 5) + 1):
        if not cyc(l - r, b):
            bad.append(("cycle lemma", n, r))
        cyc_checked += 1
    for D in range(1, DMAX + 1):
        for u in range(k - D, k + 1):
            if u >= C[n - D] and u <= n - D:
                if not cyc(n - D, u):
                    bad.append(("cycle lemma depth", n, D, u))
                cyc_checked += 1
    # all_links §5 types and §6 long-family fraction
    if len(T) > 1 and T[1]:
        T1_lo = upd_lo(T1_lo, T[1] / N1, n)
        if n >= 30: T1_lo30 = upd_lo(T1_lo30, T[1] / N1, n)
    if len(T) > 2 and T[2]:
        T2_lo = upd_lo(T2_lo, T[2] / N1, n)
        if n >= 30: T2_lo30 = upd_lo(T2_lo30, T[2] / N1, n)
    for R in range(1, 16):
        lf = sum((t + 1) * T[t] for t in range(R + 1, n - k + 1))
        # identity: sum_{t>R}(t+1)T_t = (R+1)A_{R+1} + sum_{r>=R+1}A_r
        if R + 1 <= n - k and lf != (R + 1) * A[R + 1] + suff[R + 1]:
            bad.append(("long-family identity", n, R))
        val = ratio(lf, Pnk, R) / (1 + R)
        lf_hi[R] = upd_hi(lf_hi[R], val, n)

print()
print("identity / inequality failures:", bad if bad else "none")
print(f"cycle-lemma inequalities checked: {cyc_checked}")
print(f"x_* over these ties: [{xs_lo:.6f}, {xs_hi:.6f}]")
print(f"max N_0/N_1: {N0_over_N1_hi:.6f}")
print()
print("(3): rho_r = A_r/(N_1 (1+r) q^r)")
print(f"  all ties, 0<=r<=sqrt n : min {rho_lo[0]:.6f} at (n,r)={rho_lo[1]}")
print(f"  all ties, all r       : max {rho_hi[0]:.6f} at (n,r)={rho_hi[1]}")
print(f"  n>=200,  0<=r<=sqrt n : min {rho_lo200[0]:.6f} at (n,r)={rho_lo200[1]}")
print(f"  n>=200,  all r        : max {rho_hi200[0]:.6f} at (n,r)={rho_hi200[1]}")
print("(4): sum_{r>=D} A_r/(N_1 (1+D) q^D), 1<=D<=min(sqrt n, n-k)")
print(f"  all ties: [{tail_lo[0]:.6f} at {tail_lo[1]}, {tail_hi[0]:.6f} at {tail_hi[1]}]")
print(f"  n>=200 : [{tail_lo200[0]:.6f} at {tail_lo200[1]}, {tail_hi200[0]:.6f} at {tail_hi200[1]}]")
print("linked §1: P_{n-D,u}/P_{n,k} over relevant u (tag = (n, u-k))")
for D in range(1, DMAX + 1):
    print(f"  D={D}: all ties min {comp_lo[D][0]:.6f} at {comp_lo[D][1]}, max {comp_hi[D][0]:.6f} at {comp_hi[D][1]};"
          f"  n>=100 min {comp_lo100[D][0]:.6f} at {comp_lo100[D][1]}, max {comp_hi100[D][0]:.6f} at {comp_hi100[D][1]}")
print("  (lower bound c_D p^r q^(D-r) predicted; P_{n-D,u} <= P_{n,k} checked exactly above)")
print("all_links §5 types: T_t = P_{n-t-2,k-2}")
print(f"  min T_1/N_1 = {T1_lo[0]:.6f} at n={T1_lo[1]};  n>=30: {T1_lo30[0]:.6f} at n={T1_lo30[1]}")
print(f"  min T_2/N_1 = {T2_lo[0]:.6f} at n={T2_lo[1]};  n>=30: {T2_lo30[0]:.6f} at n={T2_lo30[1]}")
print("all_links §6: max over ties of [sum_{t>R}(t+1)T_t / P_{n,k}] / ((1+R)^2 q^R)")
for R in range(1, 16):
    print(f"  R={R:2d}: {lf_hi[R][0]:.6f} at n={lf_hi[R][1]}")
