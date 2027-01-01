"""Independent end-to-end checks of the constructions in floor.md
sections 4, 5, 7 and 9, by exact forward iteration.

Written by Claude (review subagent) for the second review of
collaboration/astra-31/floor.md.  Shares no code with floor.py.

Run from the repository root:
    python3 -I -B collaboration/reviews/claude/floor/padding_paths.py
"""
import random
from fractions import Fraction as F
from itertools import combinations

random.seed(20270101)


def v2(n):
    return (n & -n).bit_length() - 1


def S(n):
    t = 3 * n + 1
    return t >> v2(t)


def odd_path(x, steps):
    """Odd vertices x=w_0,...,w_steps and valuations."""
    ws, es = [x], []
    for _ in range(steps):
        t = 3 * ws[-1] + 1
        e = v2(t)
        es.append(e)
        ws.append(t >> e)
    return ws, es


def exit_label(x, Y):
    """Follow S from odd x<=Y to the first odd value >Y or a repeat.
    Returns (y, k, s, min odd vertex before exit) or None."""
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


# ---------------------------------------------------------------- section 4
TABLE = {}
for k in (4, 5):
    for v in (4, 6):
        mod = 3 ** k
        lst = []
        for rest in combinations(range(v + 1, 2 * k + 14), k - 2):
            u = (0, v) + rest
            if all(8 * 3 ** i <= 3 * 2 ** u[i] for i in range(1, k)):
                c = sum(3 ** (k - 1 - i) * 2 ** u[i] for i in range(k))
                lst.append((c % mod, u, c))
        TABLE[k, v] = lst


def depth_and_total(z, Y):
    k = 4
    s = max(s for s in range(0, (Y.bit_length() + 10)) if 2 ** s * z <= Y * 3 ** 4)
    H = F(2 ** s * z, 3 ** 4)
    assert H > F(Y, 2)
    if H < F(3 * Y, 5):
        k, s = 5, s + 2
        H = F(2 ** s * z, 3 ** 5)
    assert F(3 * Y, 5) <= H <= Y
    return k, s


def incoming(z, Y, v, choose="all"):
    k, s = depth_and_total(z, Y)
    target = (2 ** s * z) % 3 ** k
    cands = [(u, c) for (r, u, c) in TABLE[k, v] if r == target]
    assert cands, (z, Y, v)
    if choose == "least":
        cands = [min(cands, key=lambda uc: uc[0][-1])]
    out = []
    for u, c in cands:
        num = 2 ** s * z - c
        assert num % 3 ** k == 0
        out.append((num // 3 ** k, k, s, u))
    return out


def check_incoming(z, Y, v, x, k, s):
    ws, es = odd_path(x, k)
    ok = (x % 2 == 1 and 2 * x > Y and x <= Y and v2(3 * x + 1) == v
          and ws[k] == z and sum(es) == s
          and all(z < w <= Y for w in ws[:k]))
    return ok


def units(lo, hi):
    return [z for z in range(lo | 1, hi, 2) if z % 3]


n_checked = 0
n_fail = 0
# (a) every odd unit 11<=z<3000, Y at the lower boundary and a spread of caps,
#     every admissible u matching the residue (not only the least)
for z in units(11, 3000):
    caps = {2 ** 19 * z, 2 ** 19 * z + 1, 2 ** 20 * z - 1, 2 ** 20 * z}
    for _ in range(3):
        caps.add(random.randrange(2 ** 19 * z, 2 ** 45 * z))
    for Y in caps:
        for v in (4, 6):
            for x, k, s, u in incoming(z, Y, v):
                n_checked += 1
                if not check_incoming(z, Y, v, x, k, s):
                    n_fail += 1
print(f"section 4, small z, all matching u: paths checked={n_checked} failures={n_fail}")

# (b) caps at the depth switch: H just below and at 3Y/5
n_checked = n_fail = 0
switch_hits = {4: 0, 5: 0}
for z in units(11, 600):
    for s in range(25, 60):
        H = F(2 ** s * z, 81)
        # Y with H just above Y/2 (forces depth five), and Y with H = 3Y/5 or just above
        for Y in {int(2 * H) - 1, int(5 * H / 3), int(5 * H / 3) - 1, int(5 * H / 3) + 1, int(H)}:
            if Y < 2 ** 19 * z:
                continue
            k, _ = depth_and_total(z, Y)
            switch_hits[k] += 1
            for v in (4, 6):
                for x, kk, ss, u in incoming(z, Y, v, choose="least"):
                    n_checked += 1
                    if not check_incoming(z, Y, v, x, kk, ss):
                        n_fail += 1
print(f"section 4, depth switch caps: paths checked={n_checked} failures={n_fail} depth counts={switch_hits}")

# (c) large random z and caps
n_checked = n_fail = 0
for _ in range(3000):
    z = random.randrange(11, 2 ** 64) | 1
    if z % 3 == 0:
        continue
    Y = random.randrange(2 ** 19 * z, 2 ** random.randint(20, 80) * z + 2)
    for v in (4, 6):
        for x, k, s, u in incoming(z, Y, v, choose="least"):
            n_checked += 1
            if not check_incoming(z, Y, v, x, k, s):
                n_fail += 1
print(f"section 4, random z<2^64: paths checked={n_checked} failures={n_fail}")

# same clocks for the two classes
same = all(incoming(z, Y, 4, "least")[0][1:3] == incoming(z, Y, 6, "least")[0][1:3]
           for z in units(11, 400) for Y in (2 ** 19 * z, 2 ** 33 * z + 7))
print("section 4, classes 4 and 6 get the same (k,s):", same)
print()

# ---------------------------------------------------------------- section 5
# Amplification tree with padding, at a minimum with a long initial climb.
def parents(w):
    out = []
    for e in range(2, 8):
        t = 2 ** e * w
        if t % 9 in (4, 7):
            out.append((t - 1) // 3)
    return out


def tree_level(m, d):
    level = [m]
    for _ in range(d):
        nxt = []
        for w in level:
            ps = parents(w)
            assert len(ps) == 2
            for p in ps:
                assert p % 2 == 1 and p % 3 != 0 and w < p < F(128, 3) * w and S(p) == w
            nxt.extend(ps)
        level = nxt
    return level


# two exponents in [2,7] for every unit residue mod 9
print("two exponents e in [2,7] with 2^e w mod 9 in {4,7} for every unit w mod 9:",
      all(sum(1 for e in range(2, 8) if (2 ** e * w) % 9 in (4, 7)) == 2
          for w in range(1, 9) if w % 3))

for (m, extra) in ((7 * 2 ** 41 - 1, 0), (5 * 2 ** 58 - 1, 2), (11 * 2 ** 86 - 1, 5)):
    assert m % 3 and m % 2
    A = m  # band [A, 3A/2] contains m
    # choose Y so that m exits without dropping, with a few tree levels
    Y = 2 ** 20 * A * int(F(128, 3) ** extra) * 2
    lab = exit_label(m, Y)
    assert lab is not None and lab[3] == m, "m must exit without dropping"
    y, km, sm, _ = lab
    d = 0
    while F(128, 3) ** (d + 1) <= F(Y, 2 ** 19 * m):
        d += 1
    lev = tree_level(m, d)
    assert len(set(lev)) == 2 ** d and max(lev) <= Y // 2 ** 19
    srcs = {4: [], 6: []}
    for z in lev:
        for v in (4, 6):
            x, k, s, u = incoming(z, Y, v, "least")[0]
            srcs[v].append(x)
    labels = {}
    okall = True
    for v in (4, 6):
        assert len(set(srcs[v])) == 2 ** d
        labs = [exit_label(x, Y) for x in srcs[v]]
        okall &= all(l is not None and l[0] == y and l[3] == m for l in labs)
        labels[v] = sorted((l[1], l[2]) for l in labs)
    hist_equal = labels[4] == labels[6]
    ks = sorted(set(k for k, s in labels[4]))
    pairs = sum(labels[4].count(c) * labels[6].count(c) for c in set(labels[4]))
    print(f"m={m} d={d} sources/class={2 ** d} all exit at y with min m: {okall} "
          f"identical clock histograms: {hist_equal} odd counts={ks} (d+4+{km}, d+5+{km}) "
          f"distinct clocks={len(set(labels[4]))} same-label ordered pairs={pairs}")
print()

# Last crossing (section 5): A <= a <= (3A-2)/2, minimum from a in the band
# and in M_Y(A).  Brute force at small caps, no condition on R.
def in_M(mm, A, Y):
    if not (A <= mm <= F(3 * A, 2) and mm % 2 and mm % 3):
        return False
    lab = exit_label(mm, Y)
    return lab is not None and lab[3] == mm


tests = bad = 0
for A in range(11, 1500):
    for Y in (2 * A, 4 * A, 10 * A, A * 40, A * 300, A * 3000):
        for b in range(1, A, 2):
            lab = exit_label(b, Y)
            if lab is None:
                continue
            # odd vertices from b to exit
            ws = [b]
            while ws[-1] <= Y:
                ws.append(S(ws[-1]))
            idx = max(i for i, w in enumerate(ws[:-1]) if w < A)
            a = ws[idx + 1]
            tail = ws[idx + 1:-1]
            mn = min(tail)
            tests += 1
            if not (A <= a <= F(3 * A - 2, 2) and in_M(mn, A, Y)):
                bad += 1
print(f"section 5 last crossing: exiting b<A tested={tests} failures={bad}")

# Section 7 obstruction: m = -1 mod 2^{h+1} gives S^i(m) = (3/2)^i (m+1) - 1
tests = bad = 0
for A in (10 ** 4, 10 ** 6, 2 ** 40 + 12345):
    h = (A // 24).bit_length() - 1
    assert 2 ** h <= A // 24 < 2 ** (h + 1)
    mod = 2 ** (h + 1)
    m = ((A + 1 + mod - 1) // mod) * mod - 1
    while m % 3 == 0:
        m += mod
    assert A <= m <= F(3 * A, 2)
    w = m
    for i in range(h + 1):
        tests += 1
        if F(w) != F(3, 2) ** i * (m + 1) - 1:
            bad += 1
        w = S(w)
print(f"section 7 obstruction formula: steps tested={tests} failures={bad}")
print()

# ---------------------------------------------------------------- section 9
# b >= 11: odd peaks of 1,3,5,7,9
peaks = {}
for b in (1, 3, 5, 7, 9):
    w, seen, pk = b, set(), b
    while w not in seen:
        seen.add(w)
        w = S(w)
        pk = max(pk, w)
    peaks[b] = pk
print("odd peaks of 1,3,5,7,9:", peaks, " all < 2^20*3:", max(peaks.values()) < 2 ** 20 * 3)

# Chain b -> m with m <= S(b) <= (3b+1)/2 < 2b, and both cap ranges.
for b in (3 * 2 ** 45 - 1, 13 * 2 ** 50 - 1, 2 ** 61 * 5 - 1):
    assert b % 2
    for Y in (2 ** 20 * b, 2 ** 20 * b + 2 ** 19 * b, 2 ** 21 * b - 1, 2 ** 23 * b):
        lab = exit_label(b, Y)
        if lab is None:
            print(f"b={b} Y={Y}: no exit (choose larger climb)")
            continue
        ws = [b]
        while ws[-1] <= Y:
            ws.append(S(ws[-1]))
        m = min(ws[1:-1])
        cond = b <= m <= S(b) <= F(3 * b + 1, 2) < 2 * b and m % 3 != 0
        branch = "Y>=2^20 m (use (10))" if Y >= 2 ** 20 * m else "2^20 b<=Y<2^20 m (use section 4)"
        ok_pair = None
        if Y < 2 ** 20 * m:
            assert Y >= 2 ** 19 * m
            x4 = incoming(m, Y, 4, "least")[0][0]
            x6 = incoming(m, Y, 6, "least")[0][0]
            l4, l6 = exit_label(x4, Y), exit_label(x6, Y)
            ok_pair = l4 is not None and l6 is not None and l4 == l6 and l4[0] == lab[0]
        print(f"b={b} Y/b={F(Y, b)}: m-b={m - b} chain ok={cond} branch: {branch} "
              f"pair shares exit and full label={ok_pair}")
