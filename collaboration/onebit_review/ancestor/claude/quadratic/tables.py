"""Claude's independent check of astra-31/quadratic.md (ec72b66e...): the inequalities (5) and (8),
the constants of section 4, and the claims of section 2 tested on actual record cylinders.
Exact rational arithmetic throughout; shares no code with quadratic.py or offsets.py.

usage: python3 tables.py [K]   (K = deepest cylinder depth for part C, default 10)"""
import sys, math
from fractions import Fraction as Fr
from itertools import product

ok = []
def check(name, cond):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)

Q = lambda x: x * (x - 1)
S_LO, S_HI = Fr(1, 3), Fr(8, 15)

def sqrt_bounds(x, bits=80):
    """rational lo <= sqrt(x) <= hi"""
    sc = 1 << bits
    r = math.isqrt(x.numerator * sc * sc // x.denominator)
    return Fr(r, sc), Fr(r + 1, sc)

def tail(s, J):
    """upper bound on classes j >= J: a^2 + 2a/(3 sqrt s) + 8 a^3 sqrt(s)/21, a = 2^-J"""
    a = Fr(1, 2**J); lo, hi = sqrt_bounds(s)
    return a*a + 2*a/(3*lo) + 8*a**3*hi/21

def max_quadratic(terms, lo, hi):
    """terms: list of (weight, constant, [(coefficient of d, offset)]) meaning
    sum weight*(constant - sum Q(c d + o)); maximise exactly over d in [lo, hi] (hi may be None)."""
    # expand to c0 + c1 d + c2 d^2
    c0 = c1 = c2 = Fr(0)
    for w, const, pts in terms:
        c0 += w * const
        for c, o in pts:      # Q(c d + o) = c^2 d^2 + (2co - c) d + o^2 - o
            c2 -= w * c * c; c1 -= w * (2*c*o - c); c0 -= w * (o*o - o)
    f = lambda d: c0 + c1*d + c2*d*d
    assert c2 < 0
    v = -c1 / (2*c2)
    if v < lo: v = lo
    if hi is not None and v > hi: v = hi
    return f(v), v

# ---------- Part A: inequality (5) of section 3 ----------
def first_range(s):
    best = None
    for m2 in range(0, 5):
        terms = [(Fr(1), Fr(1), []), ]
        # class 0 word at d, class 1 word at 2d, class 2 points 4d + 2i, i < m2 ; t = s h^2 per class
        terms = [(Fr(1), 1, [(1, 0)]), (Fr(1, 4), 1, [(2, 0)]), (Fr(1, 16), m2, [(4, 2*i) for i in range(m2)])]
        # weights: class j contributes h^2 [count - s h^2 sum Q]; fold s h^2 into the Q terms
        expanded = []
        for (w, cnt, pts), h2 in zip(terms, (Fr(1), Fr(1, 4), Fr(1, 16))):
            expanded.append((w, Fr(cnt), []))
            for c, o in pts: expanded.append((w * s * h2, Fr(0), [(Fr(c), Fr(o))]))
        val, v = max_quadratic(expanded, Fr(0), Fr(8, 9))
        if best is None or val > best[0]: best = (val, v, m2)
    return best

for s, rhs in ((S_LO, Fr(169, 100)), (S_HI, Fr(163, 100))):
    f1, v, m2 = first_range(s)
    f2 = Fr(3, 2) + s * (Fr(1, 81) - Fr(11, 64))
    f3 = Fr(7, 4) - s * (Fr(4, 9) + Fr(1, 8) + Fr(11, 64))
    t = tail(s, 3)
    tot = max(f1, f2, f3) + t
    print(f"  s={s}: first range {float(f1):.6f} (m2={m2}, d={v}), second {f2}, third {f3}, tail <= {float(t):.6f}, total <= {float(tot):.6f}, RHS {rhs}")
    check(f"(5) at s = {s}: total {float(tot):.6f} <= {rhs}", tot <= rhs)
# Astra's first-range entries maximise over the whole real line; mine clip to [0, 8/9], so mine are <= theirs
check("(5) first-range entries do not exceed Astra's 6817/4608 and 66161/44160",
      first_range(S_LO)[0] <= Fr(6817, 4608) and first_range(S_HI)[0] <= Fr(66161, 44160))

# ---------- Part B: inequality (8) of section 5 ----------
def row(s, r, lo, hi):
    """classes 0 and 1 one point each; class j >= 2 grid 2^j d + 2i, i >= -r_j, prefix of m_j <= 2^j points"""
    J = len(r); best = None
    ranges = [range(0, 2**j + 1) for j in range(2, J)]
    for ms in product(*ranges):
        expanded = [(Fr(1), Fr(1), []), (Fr(s), Fr(0), [(Fr(1), Fr(0))]),
                    (Fr(1, 4), Fr(1), []), (Fr(1, 4) * s * Fr(1, 4), Fr(0), [(Fr(2), Fr(0))])]
        for j, m in zip(range(2, J), ms):
            h2 = Fr(1, 4**j)
            expanded.append((h2, Fr(m), []))
            for i in range(-r[j], m - r[j]):
                expanded.append((h2 * s * h2, Fr(0), [(Fr(2**j), Fr(2*i))]))
        val, v = max_quadratic(expanded, lo, hi)
        if best is None or val > best[0]: best = (val, v, ms)
    return best[0] + tail(s, J), best

for s, rhs in ((S_LO, Fr(1664, 1000)), (S_HI, Fr(1604, 1000))):
    rows = [row(s, (0, 0, 0, 0, 1), Fr(0), Fr(4, 9)), row(s, (0, 0, 0, 1, 2), Fr(4, 9), Fr(1, 2)),
            row(s, (0, 0, 0, 1), Fr(1, 2), Fr(8, 9))]
    f2 = Fr(3, 2) + s * (Fr(1, 81) - Fr(11, 64)) + tail(s, 3)
    f3 = Fr(7, 4) - s * (Fr(4, 9) + Fr(1, 8) + Fr(11, 64)) + tail(s, 3)
    vals = [x[0] for x in rows] + [f2, f3]
    print(f"  s={s}: rows " + ", ".join(f"{float(x):.6f}" for x in vals) + f"; worst counts {[x[1][2] for x in rows]}")
    check(f"(8) at s = {s}: max {float(max(vals)):.6f} <= {float(rhs)}", max(vals) <= rhs)
    rhs8 = Fr(441, 250) - Fr(3, 10) * s
    check(f"(8) right side at s = {s} is {rhs8}", rhs8 == rhs)

# ---------- Part D: constants of sections 1 and 4 ----------
EU = sum(Fr(3, 4**a) * Fr(3, 2**a) for a in range(1, 200)); EU2 = sum(Fr(3, 4**a) * Fr(9, 4**a) for a in range(1, 200))
check("1: E u -> 9/7 and E u^2 -> 9/5 (partial sums within 1e-50)", abs(EU - Fr(9, 7)) < Fr(1, 10**50) and abs(EU2 - Fr(9, 5)) < Fr(1, 10**50))
check("1: A^2 - 3AG + 2G^2 = (A-G)(A-2G), and 7/3 * 9/7 = 3, 10/9 * 9/5 = 2", Fr(7, 3) * Fr(9, 7) == 3 and Fr(10, 9) * Fr(9, 5) == 2)
ln15 = math.log(1.5)
eta = 64 / 75 * ln15
check(f"4: eta = (64/75) log(3/2) = {eta:.6f} >= 1/3, and eta (R^2-1)/(2 log R) = 8/15 at R = 3/2",
      eta >= 1/3 and Fr(64, 75) * (Fr(9, 4) - 1) / 2 == Fr(8, 15))
for A, name in ((Fr(179, 100), "5"), (Fr(441, 250), "8")):
    # phi(r) = A r^2 - (3/10) eta r^4 increasing on [1, 3/2]: phi'(r) > 0 iff r^2 < A / ((6/5) eta)
    check(f"4 with ({name}): integrand increasing on [1, 3/2]", float(A) / (1.2 * eta) > 2.25)
    mean = Fr(18, 5) * (A - Fr(3, 10) * Fr(8, 15))
    print(f"  ({name}): terminal mean = {mean} log(3/2), so C >= {1 / (float(mean) * ln15):.11f}")
check("4: (18/5)(179/100 - 4/25) = 1467/250 and (18/5)(441/250 - 4/25) = 3609/625",
      Fr(18, 5) * (Fr(179, 100) - Fr(4, 25)) == Fr(1467, 250) and Fr(18, 5) * (Fr(441, 250) - Fr(4, 25)) == Fr(3609, 625))
check("4: 625/(3609 log 1.5) = 0.42710990966...", abs(625 / (3609 * ln15) - 0.42710990966) < 1e-11)
# the r^-3-weighted mean at R = 3/2 equals the closed form, by numerical quadrature
def wmean(A, R, n=200000):
    num = den = 0.0
    for i in range(n):
        r = 1 + (R - 1) * (i + 0.5) / n
        num += r**-3 * (float(A) * r * r - 0.3 * eta * r**4); den += r**-3
    return num / den
check("4: quadrature of the weighted mean at R = 3/2 matches (3609/625) log(3/2)", abs(wmean(Fr(441, 250), 1.5) - 3609 / 625 * ln15) < 1e-8)

# ---------- Part C: the claims of section 2 on actual record cylinders ----------
K = int(sys.argv[1]) if len(sys.argv) > 1 else 10
J = 6
L3 = math.log2(3)
S = {k: math.floor(k * L3) + J for k in range(K + 1)}
T = {k: S[K] - (K - k) for k in range(K + 1)}
level = [(0, 0, ())]          # (s, M = 2^s b_w, word)
groups = {}                   # (k, residue) -> list of (s, M, word)
for k in range(1, K + 1):
    nxt = []
    for s0, M0, w in level:
        for l in range(1, T[k] - s0 + 1):
            nxt.append((s0 + l, (M0 << l) + 3**(k - 1), w + (l,)))
    level = nxt
    mod = 3**k
    for s, M, w in level:
        if s <= S[k]:
            r = M * pow(2, -s, mod) % mod
            groups.setdefault((k, r), []).append((s, M, w))
top = {key: min(x[0] for x in v) for key, v in groups.items()}
def gain_ge(k1, s1, k2, s2):          # 3^k1/2^s1 >= 3^k2/2^s2
    return 3**k1 * 2**s2 >= 3**k2 * 2**s1
records = viol = 0
worst = {S_LO: Fr(-10**9), S_HI: Fr(-10**9)}
for (k, r), words in groups.items():
    st = top[(k, r)]
    # H: best top at strict ancestors (root has gain 1)
    Hk, Hs = 0, 0
    for k2 in range(1, k):
        key = (k2, r % 3**k2)
        if key in top and gain_ge(k2, top[key], Hk, Hs): Hk, Hs = k2, top[key]
    if gain_ge(Hk, Hs, k, st):
        continue                      # not a record: g <= H
    records += 1
    # R = g/H <= 3/2
    if not (2 * 3**k * 2**Hs <= 3 * 3**Hk * 2**st): viol += 1; print("R > 3/2 at", k, r)
    N = lambda s, M: M + 2**s - 3**k  # q = N / 3^k
    d_num = min(N(s, M) for s, M, w in words if s == st)
    d = Fr(d_num, 3**k)
    if d_num % 4: viol += 1; print("d not 0 mod 4 at", k, r)
    L = {S_LO: Fr(0), S_HI: Fr(0)}
    for s, M, w in words:
        j = s - st
        if j >= J: continue
        n = N(s, M)
        if n < 0: viol += 1; print("negative q", k, r, w)
        diff = n - 2**j * d_num
        if diff % (2 * 3**k): viol += 1; print("(3) fails", k, r, w); continue
        i = diff // (2 * 3**k)
        if w[-1] > j + 1: viol += 1; print("last letter > j+1", k, r, w)
        if (3*i + 1) % 2**(j + 1) == 0: viol += 1; print("(4) fails", k, r, w)
        if j == 0 and n != d_num and n < d_num + 4 * 3**k: viol += 1; print("class 0 gap < 4", k, r, w)
        bad = ((j == 1 and i == -1 and d < Fr(4, 3)) or (j == 2 and i == -1 and d < Fr(8, 9))
               or (j == 3 and ((i == -1 and d < Fr(4, 9)) or (i == -2 and d < Fr(8, 9)) or (i == -3 and d < Fr(4, 3))))
               or (j == 4 and ((i == -2 and d < Fr(4, 9)) or (i == -3 and d < Fr(1, 2)))))
        if bad: viol += 1; print("excluded point present", k, r, w, j, i, d)
        q = Fr(n, 3**k); h2 = Fr(1, 4**j)
        for s_ in L: L[s_] += h2 * (1 - s_ * h2 * Q(q))
    for s_ in L:
        worst[s_] = max(worst[s_], L[s_] + tail(s_, J))
print(f"  depths 1..{K}: {records} record cylinders; largest L_B + tail bound: "
      f"{float(worst[S_LO]):.6f} at s=1/3 (bound 1.664), {float(worst[S_HI]):.6f} at s=8/15 (bound 1.604)")
check(f"2: on all {records} record cylinders to depth {K}: R <= 3/2, d = 0 mod 4, (3), (4), last letter <= j+1, class-0 gap, every exclusion", viol == 0 and records > 0)
check("2: actual L_B stays below the right side of (8) on these cylinders", worst[S_LO] <= Fr(1664, 1000) and worst[S_HI] <= Fr(1604, 1000))
print(f"{sum(ok)}/{len(ok)} pass")
