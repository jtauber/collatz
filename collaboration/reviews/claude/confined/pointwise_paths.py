"""Checks of the pointwise step (section 4), the integer paths (section 5) and
the clock-pair count (sections 5-6) of confined.md (Claude review, 1 Jan 2027).
Shares no code with verify_exits.py.  Standard library only.

A. Grouped counting.  For every length d <= 5, every set of prefix totals,
   every t <= 3 and every target r mod 3^(d+t): compatible prefixes of total
   l map to distinct input integers z_w = (r - B_d(w))/omega_l, at most
   B_max/(omega_l 3^t) + 1 per class mod 3^t, and for random nonnegative
   g_l on Z/3^t:
     sum_l sum_{w compatible, D=l} omega_l 3^t g_l(z_w)
        <= sum_l (B_max + 3^t omega_l) sum_z g_l(z).
   B_d(w) is computed here by composing the inverse affine maps, not by the
   closed formula.
B. Integer paths.  Build real inverse paths of depth n and total s ending at
   r = (2^e a - 1)/3 by a depth-first inverse search, and check for each:
   x_i = (r - B_i)/A_i exactly; the forward odd map retraces the word;
   v2(3x+1) = e_n; S(r) = a; x <= H := r 2^(s - alpha n);
   x > 3H/4 when B_n < r/4; x_{n-j} <= H 3^j 2^(-R_j) for every j; and when
   the odd tests R_j >= alpha j + 2 hold for all odd j, every odd iterate
   strictly between x and a is <= 3H/8 <= 3Y/8.  Lower barrier: when
   r - B_n > 3 B_n M, every x_i (i >= 1) exceeds M.
C. Clock pairs.  For l = log2(Y/r) up to 10^6, the number of depths with
   |n - l/mu| <= sqrt(l)/2 admitting an integer s with
   log2(2/3) < s - alpha n - l <= 0, divided by sqrt(l); and the same for
   the shifted windows of section 6.
"""
import math
import random
from fractions import Fraction as Fr
from itertools import combinations

ALPHA = math.log2(3)
MU = 2 - ALPHA


def compositions(u, R):
    for cut in combinations(range(1, u), R - 1):
        pts = (0,) + cut + (u,)
        yield tuple(pts[k + 1] - pts[k] for k in range(R))


def B_by_composition(word):
    """Return (B_d, A_d) as (Phi_w(0), slope of Phi_w), where
    Phi_w = F_{e_1} o ... o F_{e_d} and F_e(z) = 2^-e (3z + 1).
    Phi_w(z) = A_d z + B_d with B_d = sum_h 3^(h-1) 2^(-D_h) = (1/3) sum_h A_h."""
    A, C = Fr(1), Fr(0)
    for e in reversed(word):           # innermost map first
        A, C = Fr(3, 2 ** e) * A, (3 * C + 1) / Fr(2 ** e)
    # Phi_w(z) = 3^d 2^-D z + Phi_w(0), and Phi_w(0) = sum 3^(h-1) 2^-D_h = B_d
    return C, A


# A -------------------------------------------------------------------------
rng = random.Random(1)
cases = 0
for d in range(1, 6):
    Q3d = 3 ** d
    data = {}                                   # l -> list of N_w = 2^l B_d(w)
    for l in range(d, 3 * d + 1):
        Ns = []
        for w in compositions(l, d):
            B, A = B_by_composition(w)
            assert A == Fr(3 ** d, 2 ** l)
            closed = sum(Fr(3 ** k, 2 ** sum(w[:k + 1])) for k in range(d))
            assert B == closed
            N = B * 2 ** l
            assert N.denominator == 1
            Ns.append(int(N))
        assert len(set(Ns)) == len(Ns)          # fixed-total injectivity
        data[l] = Ns
    Bmax = max(Fr(N, 2 ** l) for l, Ns in data.items() for N in Ns)
    for t in (1, 2, 3):
        Q3t = 3 ** t
        mod = 3 ** (d + t)
        g = {l: [rng.random() for _ in range(Q3t)] for l in data}
        gsum = {l: sum(g[l]) for l in data}
        for r in range(mod):
            lhs = 0.0
            rhs = 0.0
            for l, Ns in data.items():
                omega = Fr(3 ** d, 2 ** l)
                target = (r << l)
                zs = [(target - N) // Q3d for N in Ns if (target - N) % Q3d == 0]
                # z_w = (r - B_d)/omega = (2^l r - N_w)/3^d, distinct integers
                assert len(set(zs)) == len(zs)
                if zs:
                    assert max(zs) - min(zs) <= Bmax / omega
                per_class = {}
                for z in zs:
                    per_class[z % Q3t] = per_class.get(z % Q3t, 0) + 1
                bound = Bmax / (omega * Q3t) + 1
                assert all(c <= bound for c in per_class.values())
                lhs += float(omega * Q3t) * sum(g[l][z % Q3t] for z in zs)
                rhs += float(Bmax + Q3t * omega) * gsum[l]
            assert lhs <= rhs * (1 + 1e-12)
            cases += 1
print("A. grouped counting bound: %d (d, t, r) cases, all hold" % cases, flush=True)

# B -------------------------------------------------------------------------


def v2(n):
    return (n & -n).bit_length() - 1


def inverse_paths(r, n, s):
    """All inverse words of depth n and total s from r (backward letters e_1..e_n)."""
    out = []
    stack = [(r, (), 0)]
    while stack:
        x, word, D = stack.pop()
        i = len(word)
        if i == n:
            if D == s:
                out.append((word, x))
            continue
        rem = n - i - 1                         # letters still needed after this one
        for e in range(1, s - D - rem + 1):
            num = (x << e) - 1
            if num % 3 == 0:
                stack.append((num // 3, word + (e,), D + e))
    return out


def check_paths(a, M, e_bridge, n, Y):
    r = ((1 << e_bridge) * a - 1) // 3
    assert 3 * r + 1 == (1 << e_bridge) * a
    l = math.log2(Y / r)
    s = math.floor(ALPHA * n + l)
    delta = s - ALPHA * n - l
    if not (math.log2(2 / 3) < delta <= 0):
        return None
    H = Fr(r) * Fr(2 ** s, 3 ** n)
    assert Fr(2, 3) * Y < H <= Y
    paths = inverse_paths(r, n, s)
    nbar = 0
    for word, x in paths:
        # exact inverse vertices
        A, B, D = Fr(1), Fr(0), 0
        xs = [r]
        for i, e in enumerate(word, 1):
            D += e
            A = Fr(3 ** i, 2 ** D)
            B += A / 3
            xi = (r - B) / A
            assert xi.denominator == 1 and xi > 0 and xi % 2 == 1
            xs.append(int(xi))
        assert xs[-1] == x
        # forward retrace
        z = x
        fwd = []
        for _ in range(n):
            t = 3 * z + 1
            e = v2(t)
            fwd.append(e)
            z = t >> e
        assert z == r and tuple(reversed(fwd)) == word
        assert v2(3 * x + 1) == word[-1]
        t = 3 * r + 1
        assert t >> v2(t) == a
        assert x <= H
        if B < Fr(r, 4):
            assert x > Fr(3, 4) * H
        if r - B > 3 * B * M:
            assert all(xi > M for xi in xs[1:])
        # barrier identity: x_{n-j} <= r/A_{n-j} = H 3^j 2^-R_j
        Rj = 0
        odd_ok = True
        for j in range(1, n + 1):
            Rj += word[n - j]
            bound = H * Fr(3 ** j, 2 ** Rj)
            assert xs[n - j] <= bound
            if j % 2 == 1 and 2 ** Rj < 4 * 3 ** j:
                odd_ok = False
        if odd_ok:
            nbar += 1
            assert all(8 * xs[n - j] <= 3 * Y for j in range(1, n + 1))
            assert all(8 * xs[n - j] <= 3 * H for j in range(1, n + 1))
    return r, s, float(H), len(paths), nbar


print("B. integer inverse paths")
print("    a    M   e  r          n   s   H/Y     paths  pass_odd_tests", flush=True)


def bridge(a, M, K):
    """Smallest e >= 1 with 2^e a >= 3KM+1 and r = (2^e a - 1)/3 a positive odd unit."""
    e = 1
    while True:
        v = (1 << e) * a
        if v >= 3 * K * M + 1 and v % 3 == 1 and v % 9 != 1:
            return e
        e += 1


for a, M, Y in ((1, 1, 2 ** 16), (5, 5, 2 ** 20), (7, 11, 2 ** 21), (13, 31, 2 ** 22),
                (101, 101, 2 ** 24), (1, 1, 2 ** 19)):
    e_b = bridge(a, M, 20)
    r = ((1 << e_b) * a - 1) // 3
    l = math.log2(Y / r)
    n0 = round(l / MU)
    for dn in (0, 1, -1, 2, -2, 3, -3, 4, -4):
        res = check_paths(a, M, e_b, n0 + dn, Y)
        if res is not None:
            r, s, H, npaths, nbar = res
            print("  %3d %4d %3d %-10d %3d %3d  %.3f  %6d  %6d" % (a, M, e_b, r, n0 + dn, s, H / Y, npaths, nbar), flush=True)
            break

# C -------------------------------------------------------------------------
width = math.log2(1.5)


def good_depths(l, lo, hi):
    c = 0
    for n in range(math.ceil(lo), math.floor(hi) + 1):
        if (ALPHA * n + l) % 1.0 < width:      # then s = floor(alpha n + l) works
            c += 1
    return c


# net: smallest N0 such that {alpha k}, k < N0, has every gap < width/2... check the mesh
for N0 in range(2, 40):
    q = sorted((ALPHA * k) % 1.0 for k in range(N0))
    gaps = [q[i + 1] - q[i] for i in range(len(q) - 1)] + [1 - q[-1] + q[0]]
    if max(gaps) < width - 1e-9:   # every arc of length 'width' contains a point
        print("C. {alpha k}, k < %d, leaves no circular gap >= log2(3/2) = %.4f; max gap %.4f"
              % (N0, width, max(gaps)))
        break
worst = {}
for H in (None, 0, 1, 3):
    w = float("inf")
    for l in [10 ** (x / 20) for x in range(40, 121)] + [l + 0.37 for l in range(100, 3000, 97)]:
        if H is None:
            lo, hi = l / MU - math.sqrt(l) / 2, l / MU + math.sqrt(l) / 2
        else:
            lo, hi = l / MU + H * math.sqrt(l), l / MU + (H + 1) * math.sqrt(l)
        w = min(w, good_depths(l, lo, hi) / math.sqrt(l))
    worst[H] = w
print("   min over sampled l in [100, 10^6] of (#good depths)/sqrt(l):")
print("   central window |n - l/mu| <= sqrt(l)/2: %.3f" % worst[None])
for H in (0, 1, 3):
    print("   shifted window H=%d: %.3f" % (H, worst[H]))
print("All pointwise and path checks passed.")
