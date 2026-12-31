"""Exact word-count checks for ShortClock.md (2), (3) and the first-failure step of its section 3,
and for HalfClock.md sections 1 and 3 (flat barrier).

Integer dynamic programming over (time, odd count). No sampling except part C, which
spot-checks the deterministic reduction of HalfClock section 1 on random large starts.
Run: python3 -B survivor_dp.py
"""
import math
import random
import sys
import time

p = math.log(2) / math.log(3)
lam = math.log2(3)
rho = (1 - p) / p
theta = -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
gamma0 = -p * math.log2(rho)
FAILS = []


def log2F(n):
    return theta * n - 1.5 * math.log2(1 + n)


def log2_word_prob(n, k):
    return k * math.log2(p) + (n - k) * math.log2(1 - p)


def bad(name):
    FAILS.append(name)
    print("   FAIL:", name)


# ---------------------------------------------------------------- A. ShortClock
def shifted_paired(n, delta):
    K = n // 12 + 1
    tested = set(range(2, 2 * K + 1, 2)) | set(range(2 * K + 1, n + 1))
    row = [1]
    classes = []  # (i, a, count)
    margin = float("inf")
    front_ok = True
    third = n // 3
    for i in range(1, n + 1):
        row = [row[0]] + [row[k] + row[k - 1] for k in range(1, i)] + [row[i - 1]]
        if i in tested:
            r = min(i, n - i)
            B = 12 + 2 * math.log2(1 + r)
            for a in range(i + 1):
                if row[a] == 0:
                    continue
                gap = i - lam * a - (B + delta)
                margin = min(margin, abs(gap))
                if gap >= 0:
                    classes.append((i, a, row[a]))
                    row[a] = 0
        if i <= third:
            lim = -9 - p * delta - 2 * math.log(1 + i)
            for a in range(i + 1):
                if row[a] and not (a - p * i > lim):
                    front_ok = False
    return row, classes, margin, front_ok


def short_clock():
    print("A. ShortClock: shifted paired barrier of Paper 2 (6.1), exact counts")
    for n in (128, 160, 256, 329, 512, 1024):
        P = [n / 16 * (17 / 50) ** j for j in (1, 2, 3)]
        for delta in (0.0, 1.0, 2.045 * P[2], 2.045 * P[1], 2.045 * P[0], n / 15):
            t0 = time.time()
            row, classes, margin, front_ok = shifted_paired(n, delta)
            surv = sum(row)
            total = surv + sum(c << (n - i) for i, a, c in classes)
            if total != 1 << n:
                bad(("partition", n, delta))
            if not front_ok:
                bad(("front prefix bound", n, delta))
            # (2) per weight
            worst2 = 0.0
            dmin = float("inf")
            for k, c in enumerate(row):
                if c == 0:
                    continue
                d = k - p * n
                dp_ = d + p * delta
                dmin = min(dmin, dp_)
                lhs = math.log2(c) + log2_word_prob(n, k)
                rhs = math.log2(219 * (39 + p * delta) * (38 + abs(dp_))) - 1.5 * math.log2(1 + n)
                worst2 = max(worst2, 2 ** (lhs - rhs))
            if not dmin > -8:
                bad(("d'>-8", n, delta))
            # (3) total
            r3 = 2 ** (math.log2(surv) - (27 + log2F(n) + math.log2(1 + p * delta / 39) + gamma0 * delta))
            # first failures: Paper 2 section 6.1 widths
            per_i = {}
            ok_l = True
            ok_w = True
            for i, a, c in classes:
                r = min(i, n - i)
                B = 12 + 2 * math.log2(1 + r)
                x = n - B - delta + 1
                ell = math.ceil(x)
                if 0 < abs(x - round(x)) < 1e-9:  # exact integers (1+r a power of 2, integer delta) are fine
                    bad(("ceil tie", n, delta, i))
                per_i.setdefault(i, set()).add(a)
                if not (3 * ell >= 2 * n and ell <= n - 11):
                    ok_l = False
                # exact: number of integers in the image span <= 2^ell
                span_num = 3 ** a * ((1 << n) - 1) + (3 ** a - 2 ** a) * (1 << (i - a)) + (1 << i)
                if span_num > 1 << (i + ell):
                    ok_w = False
            if not (ok_l and ok_w):
                bad(("widths", n, delta, ok_l, ok_w))
            if max((len(s) for s in per_i.values()), default=0) > 4:
                bad(("four counts", n, delta))
            lsum = sum(2 ** (log2F(math.ceil(n - 12 - 2 * math.log2(1 + min(i, n - i)) - delta + 1)) - log2F(n) + theta * delta)
                       for i, a, c in classes)
            four = 4 * sum(2 ** (log2F(math.ceil(n - 12 - 2 * math.log2(1 + min(i, n - i)) - delta + 1)) - log2F(n) + theta * delta)
                           for i in range(12, n + 1))
            if not (worst2 <= 1 and r3 <= 1 and lsum <= 1 / 8 and four <= 1 / 8):
                bad(("bounds", n, delta))
            print(f"  n={n:5d} delta={delta:7.3f}: survivors 2^{math.log2(surv):8.3f}, (2) worst ratio {worst2:.2e}, "
                  f"(3) ratio {r3:.2e}, min d' {dmin:6.3f}, classes {len(classes):4d} (max {max(len(s) for s in per_i.values())} per i), "
                  f"class sum {lsum:.4f} and 4*sum_i {four:.4f} vs 1/8, float margin {margin:.1e}  [{time.time()-t0:.1f}s]")


# ---------------------------------------------------------------- B. HalfClock flat barrier
def half_clock():
    print("B. HalfClock: words with S_i > -0.64 for all 1<=i<=n (exact test 3^(25a+16) > 2^(25i))")
    C = 0.9
    coef = (4 * C) ** 2 * C * 3 ** 1.5 * 1.271
    N = 2048
    marks = {31, 32, 40, 50, 64, 100, 128, 200, 256, 329, 400, 512, 700, 1024, 1500, 2048}
    row = [1]
    cut = 0  # smallest a with 3^(25a+16) > 2^(25i); nondecreasing in i
    for i in range(1, N + 1):
        row = [row[0]] + [row[k] + row[k - 1] for k in range(1, i)] + [row[i - 1]]
        while not 3 ** (25 * cut + 16) > 2 ** (25 * i):
            cut += 1
        if cut > 0 and 3 ** (25 * (cut - 1) + 16) > 2 ** (25 * i):
            bad(("cutoff not monotone", i))
        for a in range(min(cut, i + 1)):
            row[a] = 0
        if i in marks:
            n = i
            tot = sum(row)
            worst = 0.0
            for k, c in enumerate(row):
                if c:
                    d = k - p * n
                    lhs = math.log2(c) + log2_word_prob(n, k)
                    rhs = math.log2(coef * (0.5 + 0.64 + d)) - 1.5 * math.log2(1 + n)
                    worst = max(worst, 2 ** (lhs - rhs))
            r504 = 2 ** (math.log2(tot) - math.log2(504) - log2F(n))
            r512 = 2 ** (math.log2(tot) - 9 - log2F(n)) + 2 ** (0.65 * n - 9 - log2F(n))
            if not (worst <= 1 and r504 <= 1 and r512 <= 1 and 0.65 * n < log2F(n)):
                bad(("flat", n))
            print(f"  n={n:5d}: flat survivors 2^{math.log2(tot):9.3f}, /(504F) = {r504:.4f}, "
                  f"(survivors + 2^0.65n)/(512F) = {r512:.4f}, worst per-weight ratio {worst:.4f}")


# ---------------------------------------------------------------- C. HalfClock reduction, random large starts
def reduction():
    print("C. HalfClock section 1: for x >= 2^(0.65n), any S_i <= -0.64 forces T^i x < x/2 (random starts)")
    rng = random.Random(20261231)
    tests = hits = 0
    for n in (31, 32, 35, 40, 50, 64, 100):
        lo = math.ceil(2 ** (0.65 * n))
        for _ in range(20000):
            x = rng.randrange(lo, lo * 4) if rng.random() < 0.5 else rng.randrange(lo, 1 << (n + 3))
            y, a, low = x, 0, False
            hit_barrier = False
            for i in range(1, n + 1):
                if y & 1:
                    a += 1
                    y = (3 * y + 1) // 2
                else:
                    y //= 2
                # S_i <= -0.64  <=>  3^(25a+16) <= 2^(25i)
                if 3 ** (25 * a + 16) <= 2 ** (25 * i):
                    hit_barrier = True
                    if not 2 * y < x:
                        bad(("reduction", n, x, i))
                        break
            tests += 1
            hits += hit_barrier
    print(f"  {tests} random starts, {hits} touched the flat barrier; all of those had halved there")


if __name__ == "__main__":
    T = time.time()
    half_clock()
    reduction()
    short_clock()
    print("FAILS:", FAILS if FAILS else "none", f"  total {time.time()-T:.1f}s")
    sys.exit(1 if FAILS else 0)
