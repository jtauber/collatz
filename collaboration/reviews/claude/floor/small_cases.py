"""Small-case sanity checks of the key counting inequalities in
collaboration/astra-31/floor.md.  These are finite illustrations only;
they cannot test the asymptotic statements.

Written by Claude (review subagent) for the second review.  Shares no code
with floor.py.  Run from the repository root (about one minute):
    nice -n 10 python3 -I -B collaboration/reviews/claude/floor/small_cases.py
"""
import math
import random
from collections import Counter, defaultdict

random.seed(1)
ALPHA = math.log2(3)


def H2(p):
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


DELTA = 1 - H2(1 / ALPHA)


def T(n):
    return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1


def v2(n):
    return (n & -n).bit_length() - 1


def S(n):
    t = 3 * n + 1
    return t >> v2(t)


# (a) Section 3 failure sites: z in D_h with T^i z >= 2^h for 1 <= i <= h.
print("(a) section 3: failing sites in D_h versus 2^{(1-delta)h}")
for h in range(8, 23, 2):
    H = 1 << h
    cnt = 0
    for z in range(H, 2 * H):
        w = z
        good = True
        for _ in range(h):
            w = T(w)
            if w < H:
                good = False
                break
        if good:
            cnt += 1
    print(f"  h={h:2d} failing={cnt:8d} ratio to 2^((1-delta)h) = {cnt / 2 ** ((1 - DELTA) * h):.3f}")

# (b) Section 2: sites z in D_j reaching a fixed odd y in t < 4j shortcut steps
#     with every vertex >= H.  Claimed O((1+j)^2) per exit.
print("(b) section 2: sites per exit within 4j steps, all vertices >= H")


def sites_per_exit(j):
    """For every odd y > 4H, count z in D_j with T^t z = y for some t < 4j and
    every vertex from z to y at least H.  Return the maximum count."""
    H = 1 << j
    cnt = Counter()
    for z in range(H, 2 * H):
        w = z
        hit = set()
        for t in range(1, 4 * j):
            w = T(w)
            if w < H:
                break
            if w % 2 and w > 4 * H:
                hit.add(w)
        for y in hit:
            cnt[y] += 1
    return max(cnt.values()) if cnt else 0


for j in range(6, 19, 2):
    print(f"  j={j:2d} max over odd y>4H of sites in D_j = {sites_per_exit(j):4d}   (1+j)^2 = {(1 + j) ** 2}")

# (c) Section 5 bounded product: sum of log2(1+1/(3u)) over odd sites of the
#     simple segment from x until the first repeat.
print("(c) section 5: largest sum of log2(1+1/(3u)) on a simple segment, starts x < 2*10^5")
best = (0, 0)
for x in range(1, 200000):
    seen = set()
    w, tot = x, 0.0
    while w not in seen:
        seen.add(w)
        if w % 2:
            tot += math.log2(1 + 1 / (3 * w))
        w = T(w)
    if tot > best[0]:
        best = (tot, x)
# explicit bound from the inline argument (parity tail constant 1)
bound = sum((j * 2.0 ** (-j) + 2.0 ** ((H2(0.6) - 1) * j) + 2 * (3 ** 0.6 / 2) ** j + 0.75 ** j) / 3
            for j in range(0, 1000))  # tail beyond 1000 is below 1e-6
print(f"  max sum = {best[0]:.4f} at x={best[1]}; inline argument gives sum 1/(3u) <= {bound:.1f}")

# (d) Section 7: N_Y(A) against A/R + A^{1-delta} (upper) and A/R (lower)
print("(d) section 7: N_Y(A) * R / A for A = 2^18")
A = 1 << 18
band = [m for m in range(A | 1, 3 * A // 2 + 1, 2) if m % 3]
for r in range(1, 13):
    R = 1 << r
    Y = A * R
    N = 0
    for m in band:
        w = m
        while True:
            w = S(w)
            if w < m:
                break
            if w > Y:
                N += 1
                break
            if w == m:
                break
    print(f"  R=2^{r:2d}: N={N:6d}  N*R/A={N * R / A:.3f}  upper A/R+A^(1-delta)={A / R + A ** (1 - DELTA):9.1f}")

# (e) Section 8, (12) at a feasible scale: X = 2^20, threshold m = 1 (X^.01 < 2).
#     Count odd n in (X/4, X] landing at 1 within 2.42 l odd steps that visit an
#     odd vertex above Y first, against X^2/Y.
print("(e) (12): odd n in (X/4,X], landing at 1 within the odd budget, peak above Y")
X = 1 << 20
ell = 20
budget = 2.42 * ell
peaks = []
for n in range(X // 4 + 1, X + 1):
    if n % 2 == 0:
        continue
    w, k, pk = n, 0, n
    while w != 1 and k <= budget:
        w = S(w)
        k += 1
        pk = max(pk, w)
    if w == 1 and k <= budget:
        peaks.append(pk)
peaks.sort()
import bisect
for r in range(0, 11, 2):
    Y = X << r
    bad = len(peaks) - bisect.bisect_right(peaks, Y)
    print(f"  Y=X*2^{r:2d}: count={bad:7d}  count/(X^2/Y)={bad / (X * X / Y):.4f}   (landers in budget: {len(peaks)})")

# (f) C_Y(A) and J_Y(A) at Y = 2^22 by full enumeration of both classes, and the
#     support of J's minima against M_Y(A) at these small ratios R.
print("(f) C_Y(A), J_Y(A) at Y = 2^22 by enumeration")
Y = 1 << 22


def label(x):
    seen = set()
    w, k, s, mn = x, 0, 0, x
    while True:
        if w in seen:
            return None
        seen.add(w)
        t = 3 * w + 1
        e = v2(t)
        w = t >> e
        k += 1
        s += e
        if w > Y:
            return (w, k, s, mn)
        mn = min(mn, w)


cls = {4: [x for x in range(Y // 2 + 1, Y + 1) if x % 32 == 5],
       6: [x for x in range(Y // 2 + 1, Y + 1) if x % 128 == 21]}
labs = {v: [label(x) for x in cls[v]] for v in cls}
size = {v: len(cls[v]) for v in cls}
for A in [1] + [1 << i for i in range(2, 21, 2)]:
    p = {}
    full = {}
    for v in cls:
        c = Counter()
        f = Counter()
        for l in labs[v]:
            if l is not None and l[3] >= A:
                c[l[0]] += 1
                if l[3] <= 1.5 * A:
                    f[l] += 1
        p[v] = c
        full[v] = f
    C = sum(p[4][y] * p[6][y] for y in p[4]) / (size[4] * size[6])
    Jpairs = sum(full[4][l] * full[6][l] for l in full[4])
    J = Jpairs / (size[4] * size[6])
    realised = {l[3] for l in full[4] if full[6][l]}
    band = [m for m in range(A, int(1.5 * A) + 1) if m % 2 and m % 3]
    M = set()
    for m in band:
        lm = label(m)
        if lm is not None and lm[3] == m:
            M.add(m)
    print(f"  A={A:8d} R=2^{22 - (A.bit_length() - 1):2d}: C={C:.3e} J={J:.3e} J<=C:{J <= C} "
          f"|realised minima|={len(realised)} |M_Y(A)|={len(M)} realised subset of M:{realised <= M}")
