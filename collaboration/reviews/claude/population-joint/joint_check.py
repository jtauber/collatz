"""Independent checks for first-drop/onebit/joint.md (Claude review).

Shares no code with joint.py or check.py.

A. Identity (1) exactly, at every binary precision: words are listed directly,
   each source is verified by literal Collatz iteration, and the multisets of
   exact (integer, 3^k-scaled) pair sums are compared.  The first-meeting swap
   is checked as an explicit bijection.  Dates 5, 10, 13, 18 in pure Python;
   date 21 with numpy.
B. Vote formula and identity (3): D_b = mu_b * f against literal windows, then
   (3) at every argument for dates 5, 10, 13 and all odd widths mod 8.
C. Scalar determinant: nonintersecting pair totals by a pair DP (LGV totals),
   and the excess mass n^2 E_n, frequencies and the t^{3/2}, t^5 scalings at
   every tie through 6000.
D. Harmonic polynomial, moments and exit inequality, symbolically (sympy).
E. Random first-meeting swaps at dates near 100, 400 and 1000, exact sums.

Run:  nice -n 10 uv run --offline --with numpy --with sympy python -B joint_check.py
"""
from collections import Counter
from itertools import product
import math
import random
import sys

import numpy as np
import sympy as sp

LABEL = (1, -1, 1, -1, 1, 1, -1, -1)       # onebit.md section 1


def need(ok, msg):
    if not ok:
        raise SystemExit("FAIL: " + str(msg))


_BAR, _STATE = [0], [0, 1]          # barrier list; current a and 3^a


def cbar(t):
    """least a with 3^a > 2^t (t >= 1); 0 at t = 0.  Built incrementally."""
    while len(_BAR) <= t:
        s = len(_BAR)
        a, p3 = _STATE
        p2 = 1 << s
        while p3 <= p2:
            a += 1
            p3 *= 3
        _STATE[:] = [a, p3]
        _BAR.append(a)
    return _BAR[t]


def is_tie(n):
    k = cbar(n)
    return 2**(n + 1) < 3**k and 3**(k + 1) < 2**(n + 3)


def collatz_T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def derived_label(y):
    """+1 iff the next three parities from residue y (mod 8) have at most one one."""
    ones = 0
    for _ in range(3):
        ones += y & 1
        y = collatz_T(y)
    return 1 if ones <= 1 else -1


def words(n, k):
    """All positive words of length n and weight k (as tuples)."""
    out = []
    bar = [cbar(t) for t in range(n + 1)]

    def go(w, ones):
        t = len(w)
        if t == n:
            if ones == k:
                out.append(tuple(w))
            return
        for b in (1, 0):
            o = ones + b
            if o > k or o + (n - t - 1) < k:
                continue
            if o < bar[t + 1]:
                continue
            w.append(b)
            go(w, o)
            w.pop()
    go([], 0)
    return out


def src_int(w, k):
    """Exact 3^k-scaled source: -sum 2^i 3^(k-nu)."""
    s, nu = 0, 0
    for i, b in enumerate(w):
        if b:
            nu += 1
            s -= (1 << i) * 3**(k - nu)
    return s


def check_lift(w, X, n):
    y = X
    for b in w:
        if (y & 1) != b:
            return False
        y = collatz_T(y)
    return y % 8 == 0


def prefix_counts(w):
    c, out = 0, []
    for b in w:
        c += b
        out.append(c)
    return out                       # out[t-1] = ones among the first t bits


# ---------------------------------------------------------------- part A
def part_a():
    print("== A. Identity (1) at full precision")
    need(all(derived_label(y) == LABEL[y] for y in range(8)), "label vector")
    print("label vector (1,-1,1,-1,1,1,-1,-1) = 'at most one one in the next three parities'")
    for n in (5, 10, 13, 18):
        k, B = cbar(n), 1 << n
        Q, m = 8 * B, n - 1
        need(is_tie(n), ("tie", n))
        inv = pow(3, -k, Q)
        groups = {g: [] for g in product((0, 1), repeat=2)}
        for w in words(n, k):
            need(w[0] == 1 and w[1] == 1, "starts 11")
            S = src_int(w, k)
            X = S * inv % Q
            need(check_lift(w, X, n), ("lift", n, w))
            groups[w[2], w[-1]].append((w, S, prefix_counts(w)))
        sizes = {g: len(v) for g, v in groups.items()}

        def meet(c1, c2):
            for t in range(3, m + 1):
                if c1[t - 1] == c2[t - 1]:
                    return t
            return None

        lam, meet_sums = Counter(), Counter()
        for (_, S1, c1), (_, S2, c2) in product(groups[0, 1], groups[1, 0]):
            if meet(c1, c2) is None:
                need(all(c1[t - 1] < c2[t - 1] for t in range(3, m + 1)), "order")
                lam[S1 + S2] += 1
            else:
                meet_sums[S1 + S2] += 1
        other = Counter()
        images = set()
        lookup01 = {w: S for w, S, _ in groups[0, 1]}
        lookup10 = {w: S for w, S, _ in groups[1, 0]}
        for (w1, S1, c1), (w2, S2, c2) in product(groups[0, 0], groups[1, 1]):
            other[S1 + S2] += 1
            tau = meet(c1, c2)
            need(tau is not None, "crossing pair meets")
            v1, v2 = w1[:tau] + w2[tau:], w2[:tau] + w1[tau:]
            need(v1 in lookup01 and v2 in lookup10, "image in (01,10)")
            need(lookup01[v1] + lookup10[v2] == S1 + S2, "exact sum preserved")
            images.add((v1, v2))
        nmeet = sum(meet_sums.values())
        need(len(images) == sizes[0, 0] * sizes[1, 1] == nmeet, "bijection")
        need(meet_sums == other, "multisets of exact sums")
        lamQ = Counter()
        for s, c in lam.items():
            lamQ[s * inv % Q] += c
        print("n=%d k=%d cells 00,01,10,11 = %s; Lambda pairs %d, distinct exact sums %d,"
              " distinct residues mod 2^%d: %d; swap is a bijection onto %d meeting pairs"
              % (n, k, [sizes[g] for g in sorted(sizes)], sum(lam.values()), len(lam),
                 n + 3, len(lamQ), nmeet))
        if n == 18:
            need(sum(lam.values()) == 9963 and len(lamQ) == 5770, "date-18 figures")
    # date 21 with numpy (exact sums fit in int64)
    n = 21
    k, m = cbar(n), n - 1
    need(is_tie(n), "tie 21")
    G = {g: [] for g in product((0, 1), repeat=2)}
    for w in words(n, k):
        G[w[2], w[-1]].append(w)
    arr = {}
    for g, ws in G.items():
        S = np.array([src_int(w, k) for w in ws], dtype=np.int64)
        C = np.array([prefix_counts(w)[2:m] for w in ws], dtype=np.int16)  # times 3..m
        arr[g] = (S, C)
    need(max(abs(int(s)) for g in arr for s in arr[g][0]) < 2**61, "int64 range")
    S01, C01 = arr[0, 1]
    S10, C10 = arr[1, 0]
    S00, _ = arr[0, 0]
    S11, _ = arr[1, 1]
    meet_list, lam_total = [], 0
    for i in range(len(S01)):
        sep = np.all(C01[i] < C10, axis=1)
        lam_total += int(sep.sum())
        meet_list.append(S01[i] + S10[~sep])
    meet_all = np.sort(np.concatenate(meet_list))
    other = np.sort((S00[:, None] + S11[None, :]).ravel())
    need(meet_all.shape == other.shape and np.array_equal(meet_all, other), "date 21")
    print("n=21 k=%d cells 00,01,10,11 = %s; Lambda pairs %d; the %d meeting (01,10) "
          "sums equal the (00,11) sums exactly as multisets"
          % (k, [len(G[g]) for g in sorted(G)], lam_total, len(other)))


# ---------------------------------------------------------------- part B
def cyc_conv(a, b):
    """exact cyclic convolution of integer vectors (float FFT, rounded, checked)."""
    fa, fb = np.fft.rfft(a.astype(np.float64)), np.fft.rfft(b.astype(np.float64))
    c = np.fft.irfft(fa * fb, n=len(a))
    r = np.rint(c)
    need(np.max(np.abs(c - r)) < 1e-3, "FFT rounding")
    need(np.max(np.abs(r)) < 2**50, "FFT range")
    return r.astype(np.int64)


def part_b():
    print("== B. Vote formula and identity (3)")
    for n in (5, 10, 13):
        k, B = cbar(n), 1 << n
        Q, m = 8 * B, n - 1
        inv = pow(3, -k, Q)
        mu = {g: np.zeros(Q, dtype=np.int64) for g in product((0, 1), repeat=2)}
        grp = {g: [] for g in mu}
        for w in words(n, k):
            X = src_int(w, k) * inv % Q
            mu[w[2], w[-1]][X] += 1
            grp[w[2], w[-1]].append(prefix_counts(w))
        # Lambda by direct pair test, as a residue histogram
        lam = np.zeros(Q, dtype=np.int64)
        src = {g: [] for g in mu}
        for w in words(n, k):
            src[w[2], w[-1]].append((src_int(w, k) * inv % Q, prefix_counts(w)))
        for (X1, c1), (X2, c2) in product(src[0, 1], src[1, 0]):
            if all(c1[t - 1] < c2[t - 1] for t in range(3, m + 1)):
                lam[(X1 + X2) % Q] += 1
        N = {g: int(v.sum()) for g, v in mu.items()}
        worst_lhs = worst_prod = 0.0
        for w in (1, 3, 5, 7, 9, 11):
            f = np.array([sum(LABEL[(3**k * (-(-x // B) + j)) % 8] for j in range(w))
                          for x in range(Q)], dtype=np.int64)
            need(np.max(np.abs(f)) <= 3, "|f| <= 3")
            D = {g: cyc_conv(mu[g], f) for g in mu}
            # literal windows: walk every input of the window
            if n in (10, 13) and w in (1, 3, 5, 7):
                for x0 in (0, 1, 777, B - 3, 3 * B + 7, Q - 5):
                    lit = Counter()
                    for i in range(w * B):
                        y = x0 + i
                        bits, z, ok, ones = [], y, True, 0
                        for t in range(1, n + 1):
                            b = z & 1
                            bits.append(b)
                            ones += b
                            z = collatz_T(z)
                            if 3**ones <= 2**t:
                                ok = False
                                break
                        if ok and ones == k:
                            lit[bits[2], bits[-1]] += LABEL[z % 8]
                    for g in mu:
                        need(lit[g] == D[g][x0 % Q], ("literal vote", n, w, x0, g))
            lhs = cyc_conv(D[0, 1], D[1, 0]) - cyc_conv(D[0, 0], D[1, 1])
            rhs = cyc_conv(lam, cyc_conv(f, f))
            need(np.array_equal(lhs, rhs), ("identity (3)", n, w))
            scale = Q * N[0, 1] * N[1, 0]
            worst_lhs = max(worst_lhs, float(np.max(np.abs(lhs))) / scale)
            worst_prod = max(worst_prod, float(np.max(np.abs(cyc_conv(D[0, 1], D[1, 0])))) / scale)
        bound = 9 * int(lam.sum()) / (N[0, 1] * N[1, 0])
        print("n=%d: (3) holds at all %d arguments for w = 1,3,5,7,9,11; literal window votes"
              " match mu*f%s" % (n, Q, "" if n in (10, 13) else " (not tested at 5)"))
        print("      max|LHS|/(Q N01 N10) = %.4g <= 9 sum(Lambda)/(N01 N10) = %.4g;"
              "  max|D01*D10|/(Q N01 N10) = %.4g" % (worst_lhs, bound, worst_prod))


# ---------------------------------------------------------------- part C
def part_c(NMAX, LGV_MAX):
    print("== C. Scalar determinant and excess mass")
    gam = math.log2(3)
    p = 1 / gam
    q = 1 - p
    # nonintersecting pair DP (no residues): states (a, b) with bar <= a < b
    pair = {(2, 3): 1}
    rowA, rowB = {2: 1}, {3: 1}         # single paths from (3,2) and (3,3)
    lgv_checked = 0
    stats = []
    t = 3
    while t + 1 <= NMAX:
        n = t + 1                      # t = m = n - 1
        k = cbar(n)
        if n >= 5 and is_tie(n):
            N01, N10 = rowA.get(k - 1, 0), rowB.get(k, 0)
            N00, N11 = rowA.get(k, 0), rowB.get(k - 1, 0)
            det = N01 * N10 - N00 * N11
            need(det > 0 and min(N00, N11) >= 0, ("det", n))
            if pair is not None:
                need(pair.get((k - 1, k), 0) == det, ("LGV totals", n))
                lgv_checked += 1
            if min(N00, N01, N10, N11) == 0:      # date 5 has an empty cell
                print("  n=%d: cells %s, determinant %d (LGV totals checked)"
                      % (n, [N00, N01, N10, N11], det))
            tot = N00 + N01 + N10 + N11
            E = det / (N01 * N10) if N01 * N10 < 2**1000 else float(
                det * 10**18 // (N01 * N10)) / 1e18
            freqs = [x / tot if tot < 2**1000 else float(x * 10**12 // tot) / 1e12
                     for x in (N00, N01, N10, N11)]
            tm = t - 3
            # transition probabilities (log scale)
            lp, lq = math.log(p), math.log(q)

            def logprob(cnt, up):
                return math.log(cnt) + up * lp + (tm - up) * lq
            if min(N00, N01, N10, N11) > 0:
                single = [logprob(N01, (k - 1) - 2), logprob(N10, k - 3),
                          logprob(N00, k - 2), logprob(N11, (k - 1) - 3)]
                pairp = (math.log(det) + ((k - 1) - 2 + k - 3) * lp
                         + (2 * tm - ((k - 1) - 2 + k - 3)) * lq)
                stats.append((n, n * n * E, freqs,
                              [math.exp(1.5 * math.log(tm) + s) for s in single],
                              math.exp(5 * math.log(tm) + pairp)))
        # advance to time t+1
        bar = cbar(t + 1)
        nA, nB = {}, {}
        for row, new in ((rowA, nA), (rowB, nB)):
            for a, c in row.items():
                for d in (0, 1):
                    if a + d >= bar:
                        new[a + d] = new.get(a + d, 0) + c
        rowA, rowB = nA, nB
        if pair is not None:
            if t + 1 > LGV_MAX:
                pair = None
            else:
                npair = {}
                for (a, b), c in pair.items():
                    for d1, d2 in product((0, 1), repeat=2):
                        a2, b2 = a + d1, b + d2
                        if bar <= a2 < b2:
                            npair[a2, b2] = npair.get((a2, b2), 0) + c
                pair = npair
        t += 1
    print("ties through %d: %d; LGV: pair DP count = N01 N10 - N00 N11 at %d ties (through %d)"
          % (NMAX, len(stats), lgv_checked, LGV_MAX))
    for lo, hi in ((18, 99), (100, 999), (1000, NMAX)):
        sel = [s for s in stats if lo <= s[0] <= hi]
        if not sel:
            continue
        a = [s[1] for s in sel]
        fr = min(min(s[2]) for s in sel)
        sg = [x for s in sel for x in s[3]]
        pr = [s[4] for s in sel]
        print("  ties %4d..%4d: n^2 E_n in [%.4f, %.4f]; min cell frequency %.4f;"
              " t^1.5 single in [%.4f, %.4f]; t^5 pair in [%.4f, %.4f]"
              % (lo, hi, min(a), max(a), fr, min(sg), max(sg), min(pr), max(pr)))
    for s in stats:
        if s[0] in (18, 67, 102, 251, 503, 1002, 2002, 4001):
            print("  n=%d n^2 E_n = %.7f" % (s[0], s[1]))


# ---------------------------------------------------------------- part D
def part_d():
    print("== D. Harmonic polynomial (symbolic in beta)")
    b, X, Y = sp.symbols('beta X Y', positive=True)
    p = 1 / (1 + b)
    q = b / (1 + b)
    for name, steps in (("forward", ((b, p), (-1, q))), ("reversed", ((-b, p), (1, q)))):
        mom = [sp.simplify(sum(pr * s**j for s, pr in steps)) for j in range(6)]
        need(sp.simplify(mom[1]) == 0 and sp.simplify(mom[2] - b) == 0, "mean, variance")
        rho = sp.simplify(mom[3] / b)
        want = (b - 1) if name == "forward" else (1 - b)
        need(sp.simplify(rho - want) == 0, "rho")
        h = X * Y * (Y - X) * (X + Y - rho)
        drift = sum(p1 * p2 * h.subs({X: X + s1, Y: Y + s2}, simultaneous=True)
                    for (s1, p1), (s2, p2) in product(steps, repeat=2)) - h
        need(sp.simplify(sp.expand(drift)) == 0, "harmonic")
        a, c = sp.symbols('a c')
        H4 = a * c * (c**2 - a**2)
        H6 = a * c**5 - a**5 * c
        d6 = sum(p1 * p2 * H6.subs({a: a + s1, c: c + s2}, simultaneous=True)
                 for (s1, p1), (s2, p2) in product(steps, repeat=2)) - H6
        want6 = 10 * b * H4 + 10 * mom[3] * a * c * (c - a) + mom[5] * (a - c)
        need(sp.simplify(sp.expand(d6 - want6)) == 0, "H6 drift")
        l0 = 1 if name == "forward" else b          # largest downward step
        need(sp.simplify((1 + b) - 2 * l0 - rho) == 0, "exit: gamma - 2 l0 = rho")
        print("  %s: mean 0, variance beta, rho = E xi^3/beta = %s, XY(Y-X)(X+Y-rho) harmonic,"
              " H6 drift formula, gamma - 2 l0 = rho" % (name, rho))


# ---------------------------------------------------------------- part E
def sample_word(n, k, a, b, rng):
    """uniform positive word of length n, weight k, third bit a, last bit b."""
    m = n - 1
    bar = [cbar(t) for t in range(n + 1)]
    # cnt[t][c]: completions from (t, c) to (m, k-b) staying positive
    cnt = [dict() for _ in range(m + 1)]
    cnt[m] = {k - b: 1}
    for t in range(m - 1, 2, -1):
        for c in range(bar[t], t + 1):
            v = cnt[t + 1].get(c, 0) + cnt[t + 1].get(c + 1, 0)
            if v:
                cnt[t][c] = v
    w, c = [1, 1, a], 2 + a
    need(c in cnt[3], "start reachable")
    for t in range(3, m):
        z0, z1 = cnt[t + 1].get(c, 0), cnt[t + 1].get(c + 1, 0)
        if rng.randrange(z0 + z1) < z1:
            w.append(1)
            c += 1
        else:
            w.append(0)
    w.append(b)
    return tuple(w)


def positive(w):
    ones = 0
    for t, x in enumerate(w, 1):
        ones += x
        if 3**ones <= 2**t:
            return False
    return True


def part_e(reps):
    print("== E. Random first-meeting swaps, exact source sums")
    rng = random.Random(20261231)
    for target in (100, 400, 1000):
        n = next(x for x in range(target, target + 20) if is_tie(x))
        k, m = cbar(n), n - 1
        for _ in range(reps):
            w1 = sample_word(n, k, 0, 0, rng)
            w2 = sample_word(n, k, 1, 1, rng)
            c1, c2 = prefix_counts(w1), prefix_counts(w2)
            tau = next(t for t in range(3, m + 1) if c1[t - 1] == c2[t - 1])
            v1, v2 = w1[:tau] + w2[tau:], w2[:tau] + w1[tau:]
            need(positive(v1) and positive(v2) and sum(v1) == sum(v2) == k, "positive")
            need((v1[2], v1[-1], v2[2], v2[-1]) == (0, 1, 1, 0), "groups")
            need(src_int(v1, k) + src_int(v2, k) == src_int(w1, k) + src_int(w2, k), "sum")
            d1, d2 = prefix_counts(v1), prefix_counts(v2)
            need(next(t for t in range(3, m + 1) if d1[t - 1] == d2[t - 1]) == tau, "involution")
        print("  n=%d: %d random (00,11) pairs swap to meeting (01,10) pairs with the same"
              " exact source sum" % (n, reps))


if __name__ == "__main__":
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
    part_d()
    part_a()
    part_b()
    part_e(100)
    part_c(NMAX, 400)
    print("ALL CHECKS PASSED")
