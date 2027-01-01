"""Claude's checks for ternary-entrances/descent.md (body 0f08c933f07a). Standard library only, fixed seeds.
Exact where the note states identities (§2 transition, §5 identities, §4 Dirichlet gap bound); small-cap
sampling elsewhere, which the note does not claim at finite caps.
Run: python3 -I -B descent_checks.py
"""
import random
from collections import Counter, defaultdict
from fractions import Fraction
from math import log, log2, sqrt

ALPHA = log2(3)
MU = 2 - ALPHA


def S(x):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    return y >> v, v


def transition(l, t, h):
    """§2 (6): for every odd x in (2^(l-1), 2^l] and every class A mod 3^h, the forward word of t odd steps
    read backwards gives inverse letters e_j with S^t x = 3^t 2^-u x + beta_t exactly, and
    S^t x = 3^t 2^-u A + beta_t mod 3^(t+h).  Conversely, every odd z in that interval and class has an
    integral odd source with that word.  Returns the largest |count - 2^(l-2-u)/3^h| over words."""
    M = 3 ** (t + h)
    inv2 = pow(2, -1, M)
    cnt = Counter()
    for x in range(2 ** (l - 1) + 1, 2 ** l + 1, 2):
        z, vs = x, []
        for _ in range(t):
            z, v = S(z)
            vs.append(v)
        e = vs[::-1]
        U, beta, betaM = 0, Fraction(0), 0
        for j, ej in enumerate(e, 1):
            U += ej
            beta += Fraction(3 ** (j - 1), 2 ** U)
            betaM = (betaM + 3 ** (j - 1) * pow(inv2, U, M)) % M
        u = U
        assert Fraction(3 ** t * x, 2 ** u) + beta == z
        A = x % 3 ** h
        assert z % M == (3 ** t * A * pow(inv2, u, M) + betaM) % M
        # beta_t mod 3^b depends only on the first b letters (b < t)
        cnt[tuple(e), A] += 1
    worst = 0.0
    for (e, A), c in cnt.items():
        u = sum(e)
        worst = max(worst, abs(c - 2 ** (l - 2 - u) / 3 ** h))
    # converse on a sample of words: every odd z in the image set has an odd integral source with that word
    rng = random.Random(1)
    words = list(cnt)
    for e, A in rng.sample(words, min(60, len(words))):
        u = sum(e)
        U, beta = 0, Fraction(0)
        for j, ej in enumerate(e, 1):
            U += ej
            beta += Fraction(3 ** (j - 1), 2 ** U)
        lo, hi = Fraction(3 ** t * 2 ** (l - 1), 2 ** u) + beta, Fraction(3 ** t * 2 ** l, 2 ** u) + beta
        found = 0
        for z in range(int(lo) + 1, int(hi) + 1):
            if z % 2 == 0 or z <= lo:
                continue
            x = (z - beta) * 2 ** u / 3 ** t
            if x.denominator == 1 and x.numerator % 3 ** h == A:
                assert x.numerator % 2 == 1
                w, vs = x.numerator, []
                for _ in range(t):
                    w, v = S(w)
                    vs.append(v)
                assert vs[::-1] == list(e) and w == z
                found += 1
        assert found == cnt[e, A]
    return len(cnt), worst


def projection_invariance(t=7, h=3, b=4):
    """§2: at a fixed total u the class term 3^t 2^-u A is 0 mod 3^b, so the coarse class of the endpoint,
    beta_b mod 3^b, does not depend on A; also beta_t = beta_b mod 3^b, exactly, for every word."""
    rng = random.Random(2)
    M = 3 ** (t + h)
    inv2 = pow(2, -1, M)
    n = 0
    for _ in range(3000):
        e = []
        for _ in range(t):
            k = 1
            while rng.random() < 0.5:
                k += 1
            e.append(k)
        U, bt, bb = 0, 0, 0
        for j, ej in enumerate(e, 1):
            U += ej
            bt = (bt + 3 ** (j - 1) * pow(inv2, U, M)) % M
            if j == b:
                bb = bt % 3 ** b
        assert bt % 3 ** b == bb
        for A in range(0, 3 ** h, 7):
            assert (3 ** t * A * pow(inv2, U, M) + bt) % 3 ** b == bb
        n += 1
    return n


def dirichlet_gaps(Qs=(10, 100, 1000, 10 ** 4, 10 ** 5)):
    """§4: D_Q, the largest circular gap of 0, alpha, ..., (Q-1) alpha mod 1, is at most 1/q + 2/Q for the
    Dirichlet denominator q <= Q, and q >> log Q.  Returns rows (Q, D_Q, q, 1/q + 2/Q, D_Q log Q)."""
    rows = []
    for Q in Qs:
        pts = sorted((k * ALPHA) % 1.0 for k in range(Q))
        gaps = [b - a for a, b in zip(pts, pts[1:])] + [1 - pts[-1] + pts[0]]
        D = max(gaps)
        best = min(range(1, Q + 1), key=lambda q: abs(q * ALPHA - round(q * ALPHA)))
        # least q <= Q with |q alpha - a| <= 1/Q
        q = next(q for q in range(1, Q + 1) if abs(q * ALPHA - round(q * ALPHA)) <= 1 / Q)
        assert D <= 1 / q + 2 / Q + 1e-12
        rows.append((Q, D, q, 1 / q + 2 / Q, D * log(Q)))
    return rows


def identity4(n=4000, seed=3):
    """§5: at odd date j, S^j x 2^(V_j) / (x 3^j) = prod_{i<j} (1 + 1/(3 S^i x)), exactly; this is the identity
    log2(S^j x/x) + (mu/2) V_j = -(alpha/2)(V_j - 2j) + sum log2(1 + 1/(3 S^i x))."""
    rng = random.Random(seed)
    for _ in range(n):
        x = rng.randrange(1, 2 ** 40) | 1
        z, V, prod = x, 0, Fraction(1)
        for j in range(1, 40):
            prod *= Fraction(3 * z + 1, 3 * z)
            z, v = S(z)
            V += v
            assert Fraction(z * 2 ** V, x * 3 ** j) == prod
            lhs = log2(z / x) + MU / 2 * V
            rhs = -ALPHA / 2 * (V - 2 * j) + log2(float(prod))
            assert abs(lhs - rhs) < 1e-9
            if z == 1:
                break
    return n


def min_law_ternary(L=22, h=2, n=6000, seed=4):
    """(1) at a small cap: the law of the orbit minimum (and of E_H for H = 27) in every class mod 3^h,
    multiples of three included, against the unrestricted odd sample.  Returns the largest l1 distance."""
    rng = random.Random(seed)

    def mark(x, H=27):
        z, m, E = x, x, None
        seen = set()
        while z not in seen:
            seen.add(z)
            if E is None and z <= H:
                E = z
            m = min(m, z)
            if z == 1:
                break
            z, _ = S(z)
        return m, E

    laws = {}
    for A in list(range(3 ** h)) + [None]:
        c = Counter()
        got = 0
        while got < n:
            x = rng.randrange(2 ** (L - 1) + 1, 2 ** L + 1) | 1
            if x > 2 ** L or (A is not None and x % 3 ** h != A):
                continue
            c[mark(x)] += 1
            got += 1
        laws[A] = {k: v / n for k, v in c.items()}
    ref = laws[None]
    worst = max(sum(abs(laws[A].get(k, 0) - ref.get(k, 0)) for k in set(laws[A]) | set(ref)) for A in range(3 ** h))
    top = sorted(ref.items(), key=lambda kv: -kv[1])[:4]
    return worst, top


def clocks(L=60, n=12000, seed=5):
    """(2), (4), (9) at 2^60: variance of (K - L/mu)/sqrt L against 2/mu^3; of (tau - 2L/mu)/sqrt L against
    alpha^2 2/mu^3 (tau = first shortcut hit of 1 = V_K here); of the centred shortcut height at i = L/mu
    (u = 1/(2 mu)) against alpha^2 u / 2; and the largest centred height / sqrt L (tightness)."""
    rng = random.Random(seed)
    ks, taus, mids, mx = [], [], [], []
    imid = int(L / MU)
    for _ in range(n):
        x = rng.randrange(2 ** (L - 1) + 1, 2 ** L + 1) | 1
        z, K, V, best = x, 0, 0, 0.0
        midv = None
        while z != 1:
            z2, v = S(z)
            # shortcut steps inside this odd step: one (3z+1)/2 then v - 1 halvings
            for r in range(v):
                i = V + r + 1
                val = (3 * z + 1) >> (r + 1)
                c = (log2(val / x) + MU / 2 * i) / sqrt(L)
                best = max(best, abs(c))
                if i == imid:
                    midv = c
            z = z2
            K += 1
            V += v
        ks.append((K - L / MU) / sqrt(L))
        taus.append((V - 2 * L / MU) / sqrt(L))
        mids.append(midv if midv is not None else 0.0)
        mx.append(best)

    def var(a):
        m = sum(a) / len(a)
        return sum((y - m) ** 2 for y in a) / len(a)
    mx.sort()
    return var(ks), 2 / MU ** 3, var(taus), ALPHA ** 2 * 2 / MU ** 3, var(mids), ALPHA ** 2 * (1 / (2 * MU)) / 2, mx[len(mx) // 2], mx[int(0.99 * len(mx))]


def main():
    for l, t, h in ((16, 3, 1), (18, 4, 2), (20, 5, 0)):
        nw, worst = transition(l, t, h)
        print("§2 (6) exact at l = %d, t = %d, h = %d: %d (word, class) cells, every endpoint identity holds, "
              "largest |count - 2^(l-2-u)/3^h| = %.3f" % (l, t, h, nw, worst))
    print("§2 projection: 3^t 2^-u A vanishes mod 3^b and beta_t = beta_b mod 3^b on", projection_invariance(), "random words")
    for Q, D, q, bound, s in dirichlet_gaps():
        print("§4 D_Q: Q = %6d  D_Q = %.6f  Dirichlet q = %5d  1/q + 2/Q = %.6f  D_Q log Q = %.3f" % (Q, D, q, bound, s))
    print("§5 identity for (4) exact on", identity4(), "orbits of 40 odd steps")
    worst, top = min_law_ternary()
    print("(1) at 2^22, classes mod 9 (multiples of 3 included), mark (minimum, E_27): largest l1 distance to the "
          "unrestricted law %.3f; top marks %s" % (worst, [(k, round(v, 3)) for k, v in top]))
    vk, pk, vt, pt, vm, pm, med, p99 = clocks()
    print("(2) at 2^60: var (K - L/mu)/sqrt L = %.2f vs 2/mu^3 = %.2f" % (vk, pk))
    print("(9) at 2^60, a = 1: var (tau - 2L/mu)/sqrt L = %.2f vs alpha^2 2/mu^3 = %.2f" % (vt, pt))
    print("(4) at 2^60: var of the centred shortcut height at u = 1/(2 mu) = %.3f vs alpha^2 u/2 = %.3f; "
          "max |centred height|/sqrt L: median %.2f, 99th percentile %.2f" % (vm, pm, med, p99))
    print("PASS")


if __name__ == "__main__":
    main()
