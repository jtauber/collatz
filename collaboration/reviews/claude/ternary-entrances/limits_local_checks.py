"""Claude's checks for ternary-entrances/limits.md (body f425bf21c173) and local.md (eb251b88b5fe).

Standard library only; deterministic (fixed seeds). Exact where the notes state identities; the
rest are small-cap sanity checks of the limit laws, which the notes do not claim at finite caps.
Run: python3 -I -B limits_local_checks.py
"""
import random
from collections import Counter, defaultdict
from fractions import Fraction
from math import exp, gcd, log2, pi, sqrt

ALPHA = log2(3)
MU = 2 - ALPHA
SIGMA2 = 2 / MU ** 3


def S(x, d):
    y = 3 * x + d
    v = (y & -y).bit_length() - 1
    return y >> v, v


def orbit_min(x, d, cap=10 ** 4):
    """Least odd value over the orbit (time zero included), with its first clocks (K*, S*)."""
    best, bk, bs = x, 0, 0
    z, k, s, seen = x, 0, 0, {x}
    for _ in range(cap):
        z, e = S(z, d)
        k += 1
        s += e
        if z < best:
            best, bk, bs = z, k, s
        if z in seen:
            return best, bk, bs
        seen.add(z)
    return None


def units_group(d):
    g = {1}
    frontier = [1]
    while frontier:
        x = frontier.pop()
        for m in (2, 3):
            y = x * m % d
            if y not in g:
                g.add(y)
                frontier.append(y)
    return g


# ---------------------------------------------------------------- limits.md
def paired_prefixes():
    """M §5.3 table: words (4,1,7) and (6,5,1) from 8037d+8192j and 7957d+8192j meet at 53d+54j at
    odd time 3 with the same clocks (3, 12), for every d prime to 6 and every j >= 0 tried."""
    n = 0
    for d in (1, 5, 7, 11, 13, 17, 23, 25, 35, 77):
        for j in range(0, 400):
            x1, x2 = 8037 * d + 8192 * j, 7957 * d + 8192 * j
            z1, w1 = x1, []
            z2, w2 = x2, []
            for _ in range(3):
                z1, e = S(z1, d); w1.append(e)
                z2, e = S(z2, d); w2.append(e)
            assert w1 == [4, 1, 7] and w2 == [6, 5, 1] and z1 == z2 == 53 * d + 54 * j
            n += 1
    # the interval: z in [Y/250, Y/160] puts both starts in (Y/2, Y] and the prefixes below Y
    assert 8192 / 54 / 250 > 0.5 and 8192 / 54 / 160 < 1 and 2304 / 54 / 160 < 1
    return n


def b_v_exact(v, depth=150):
    """b_v = P(sup_j U0 3^j 2^-(e1+...+ej) <= 1), U0 uniform on (1/2, 1], e1 = v, later letters iid
    geometric.  Computed by dynamic programming on log2 of the running value (upper/lower bounds by
    rounding the grid both ways); returns (lower, upper)."""
    # state: log2 of running value r = U0 * gain, r <= 1 means alive; kill if r > 1.
    # r after first letter: U0 * 3 / 2^v.  Track distribution of log2 r on a grid of width 1/grid.
    out = []
    for rnd in (0, 1):  # 0: round toward larger r (pessimistic, lower bound on b); 1: optimistic
        import math
        h = 1.0 / 32
        lo = -30.0
        nbin = int(-lo / h) + 1
        dist = [0.0] * nbin
        # U0 uniform on (1/2,1] -> log2 U0 on (-1, 0] with density 2 ln2 2^t
        M = 2000
        for i in range(M):
            t = -1 + (i + 0.5) / M
            w = 2 * math.log(2) * 2 ** t / M
            r = t + log2(3) - v
            if r > 0:
                continue
            b = (math.floor((r - lo) / h) if rnd else math.ceil((r - lo) / h))
            dist[max(0, min(nbin - 1, b))] += w
        for _ in range(depth):
            new = [0.0] * nbin
            for b, p in enumerate(dist):
                if p < 1e-18:
                    continue
                r = lo + b * h
                for e in range(1, 40):
                    r2 = r + ALPHA - e
                    if r2 > 0:
                        continue
                    nb = (math.floor((r2 - lo) / h) if rnd else math.ceil((r2 - lo) / h))
                    if nb < 0:
                        new[0] += p * 2.0 ** -e  # far below: survives forever w.p. ~1; keep at floor
                        continue
                    new[min(nbin - 1, nb)] += p * 2.0 ** -e
            dist = new
        out.append(sum(dist))
    return min(out), max(out)


def b_v_mc(v, n=200000, seed=1):
    rng = random.Random(seed)
    alive = 0
    for _ in range(n):
        r = rng.uniform(0.5, 1.0) * 3 / 2 ** v
        ok = r <= 1
        steps = 0
        while ok and r > 1e-12 and steps < 2000:
            e = 1
            while rng.random() < 0.5:
                e += 1
            r = r * 3 / 2 ** e
            ok = r <= 1
            steps += 1
        alive += ok
    return alive / n


def minimum_law(d, heights, nsamp=8000, seed=7):
    """F_A(l): law of the orbit minimum for starts uniform in (2^(l-1), 2^l] in each unit class A mod d,
    by sampling; returns the largest l1 distance between any two (l, A) laws and the common atoms."""
    rng = random.Random(seed)
    C = sorted(a for a in units_group(d)) if d > 1 else [0]
    laws = {}
    for l in heights:
        for A in C:
            cnt = Counter()
            got = 0
            while got < nsamp:
                x = rng.randrange(2 ** (l - 1) + 1, 2 ** l + 1)
                if x % 2 == 0 or (d > 1 and x % d != A):
                    continue
                m = orbit_min(x, d)
                if m is None:
                    continue
                cnt[m[0]] += 1
                got += 1
            laws[l, A] = {k: c / nsamp for k, c in cnt.items()}
    keys = list(laws)
    worst = 0.0
    for i in range(len(keys)):
        for j in range(i + 1, len(keys)):
            a, b = laws[keys[i]], laws[keys[j]]
            worst = max(worst, sum(abs(a.get(k, 0) - b.get(k, 0)) for k in set(a) | set(b)))
    top = sorted(laws[keys[-1]].items(), key=lambda kv: -kv[1])[:6]
    return worst, top


def clock_clt(d=1, l=60, n=20000, seed=3):
    """(K* - L/mu)/sqrt(L) and (S* - 2L/mu)/sqrt(L): sample variance against 2/mu^3 and the slope alpha."""
    rng = random.Random(seed)
    ks, ss = [], []
    while len(ks) < n:
        x = rng.randrange(2 ** (l - 1) + 1, 2 ** l + 1) | 1
        m = orbit_min(x, d)
        if m is None:
            continue
        ks.append((m[1] - l / MU) / sqrt(l))
        ss.append((m[2] - 2 * l / MU) / sqrt(l))
    mk = sum(ks) / n
    vk = sum((a - mk) ** 2 for a in ks) / n
    cov = sum((a - mk) * (b - sum(ss) / n) for a, b in zip(ks, ss)) / n
    return mk, vk, cov / vk


def reciprocal_sum(d=1, l=80, n=3000, seed=5):
    """M §5.3 / local §2: the sum of c(z) = log2(1 + d/(3z)) over odd vertices of a path is bounded;
    largest value over sampled orbits (to the minimum) at height 2^80, and at small starts."""
    rng = random.Random(seed)
    worst = 0.0
    for _ in range(n):
        x = rng.randrange(2 ** (l - 1), 2 ** l) | 1
        z, tot = x, 0.0
        while z != 1:
            tot += log2(1 + d / (3 * z))
            z, _ = S(z, d)
        worst = max(worst, tot)
    small = 0.0
    for x in range(3, 200001, 2):
        z, tot = x, 0.0
        while z != 1:
            tot += log2(1 + 1 / (3 * z))
            z, _ = S(z, 1)
        small = max(small, tot)
    return worst, small


# ---------------------------------------------------------------- local.md
def identity1():
    """local (1): s - alpha k - L + log2 a = log2(x/Y) + W(x) on landing paths (c_a = 0), exactly in
    rationals: a 2^s / (x 3^k) = prod (1 + d/(3z)) over odd vertices before landing."""
    n = 0
    for d, a, M0 in ((1, 1, 1), (5, 1, 1), (7, 5, 5), (11, 7, 9), (23, 5, 5)):
        for x in range(M0 + 2, 30000, 2):
            z, k, s, prod, seen = x, 0, 0, Fraction(1), set()
            while z > M0 and z not in seen and k < 2000:
                seen.add(z)
                prod *= Fraction(3 * z + d, 3 * z)
                z, e = S(z, d)
                k += 1
                s += e
            if z == a:
                assert Fraction(a * 2 ** s, x * 3 ** k) == prod
                n += 1
    return n


def lattice_index():
    """[Z^2 : Lambda] = g = |<2,3> mod d|, with Lambda = {(k, s): 3^k = 2^s mod d}; and the count of
    lattice points of any translate in a box of area V is about V/g."""
    rows = []
    for d in (1, 5, 7, 11, 13, 23, 25, 35, 41, 73):
        g = len(units_group(d)) if d > 1 else 1
        N = 240
        cnt = sum(1 for k in range(N) for s in range(N) if d == 1 or pow(3, k, d) == pow(2, s, d))
        rows.append((d, g, cnt, Fraction(N * N, g)))
        # the lattice contains g Z^2 only if ... (checked: (g, 0) and (0, g) lie in Lambda)
        assert d == 1 or (pow(3, g, d) == 1 and pow(2, g, d) == 1)
    return rows


def grid_count(d=7, L=10 ** 6, delta=0.5):
    """local (7): shifts (p, q) in Lambda with |p| <= delta sqrt L and |q - alpha p| <= delta number
    (4 delta^2 / g + o(1)) sqrt L."""
    g = len(units_group(d))
    B = int(delta * sqrt(L))
    cnt = 0
    for p in range(-B, B + 1):
        for q in range(int(ALPHA * p - delta) - 1, int(ALPHA * p + delta) + 2):
            if abs(q - ALPHA * p) <= delta and pow(3, p, d) * pow(2, -q, d) % d == 1:
                cnt += 1
    return cnt, 4 * delta ** 2 / g * sqrt(L)


def shift_test(L=22, seed=11):
    """local (6) at a small cap, d = 1, landing at 1 (M0 = 1), v = 4 sample with survival under Y:
    l1 distance between the clock law and its translates by lattice shifts (p, q) with q close to
    alpha p, against shifts with q far from alpha p."""
    Y = 2 ** L
    cnt = Counter()
    n = 0
    for x in range(Y // 2 + 1, Y + 1, 2):
        y = 3 * x + 1
        if (y & -y).bit_length() - 1 != 4:
            continue
        n += 1
        z, k, s, ok = x, 0, 0, True
        while z != 1:
            z, e = S(z, 1)
            k += 1
            s += e
            if z > Y:
                ok = False
                break
        if ok:
            cnt[k, s] += 1
    p = {ks: c / n for ks, c in cnt.items()}

    def dist(dp, dq):
        keys = set(p) | {(k + dp, s + dq) for k, s in p}
        return sum(abs(p.get((k - dp, s - dq), 0) - p.get((k, s), 0)) for k, s in keys)
    return n, sum(p.values()), [(dp, dq, round(dq - ALPHA * dp, 3), round(dist(dp, dq), 3))
                                for dp, dq in ((5, 8), (12, 19), (17, 27), (1, 2), (1, 1), (2, 3), (0, 1))]


def main():
    print("M §5.3 paired prefixes: cases", paired_prefixes())
    for v in (4, 6):
        lo, hi = b_v_exact(v)
        mc = b_v_mc(v)
        assert lo >= 1 - 3 / 2 ** v - 1e-9
        print("b_%d: grid DP in [%.5f, %.5f], Monte Carlo %.5f, bound 1 - 3/2^v = %.5f" % (v, lo, hi, mc, 1 - 3 / 2 ** v))
    for d in (5, 7):
        worst, top = minimum_law(d, (16, 20, 24))
        print("M (6) minimum law, d = %d, heights 16/20/24 x all unit classes: max l1 distance %.3f; atoms %s"
              % (d, worst, [(a, round(w, 3)) for a, w in top]))
    mk, vk, slope = clock_clt()
    print("M (1) clocks at 2^60, d = 1: mean %.3f, variance %.2f vs 2/mu^3 = %.2f, S/K slope %.4f vs alpha %.4f"
          % (mk, vk, SIGMA2, slope, ALPHA))
    w, sm = reciprocal_sum()
    print("sum of log2(1 + 1/(3z)) along odd vertices: max %.4f (starts near 2^80), %.4f (all odd starts < 200001)" % (w, sm))
    print("local (1) identity on landing paths:", identity1())
    for d, g, cnt, pred in lattice_index():
        print("local lattice d %2d g %3d points in 240x240 %6d  area/g %s" % (d, g, cnt, pred))
    c, pred = grid_count()
    print("local (7) d = 7, L = 10^6, delta = 0.5: shifts %d vs (4 delta^2/g) sqrt L = %.1f" % (c, pred))
    n, mass, rows = shift_test()
    print("local (6) at Y = 2^22, d = 1, landing at 1, v = 4: sample %d, surviving mass %.4f" % (n, mass))
    for r in rows:
        print("  shift (p, q) = (%d, %d), q - alpha p = %+.3f: l1 distance %.3f" % r)
    print("PASS")


if __name__ == "__main__":
    main()
