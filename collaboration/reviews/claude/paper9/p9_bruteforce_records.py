"""Brute-force soundness check of the Section 3.2 restrictions on actual record
cylinders (Paper 9 review, Claude).  Independent of the supplement.

For each depth k in KS, enumerate every inverse word of depth k with
s <= floor(k log2 3) + 6 halvings, group them by cylinder modulo 3^k, find the
record cylinders (largest gain g above every strict ancestor's gain H0, with 1
at the root), and check on every one:
  (a) q - h d is an even integer for every word of class j (h = 2^j);
  (b) offsets are distinct within each class;
  (c) every top word ends in letter 1 and has q = 0 mod 4;
  (d) 1 < R = g/H0 <= 3/2;
  (e) every actual word of class j < 7 passes the suffix test of
      p9_suffix_cover.restriction (not excluded, and d >= its bound) whenever
      the test reads no more letters than the word has, for
      b in {2,4,6,8,10} with R0 = 1, and b = 10 with R0 = 36/25 when R >= 36/25;
  (f) when d <= 3, words with i < -3h/2 or i > h (j >= 1) contribute <= 0 at s = 1/3.
It also checks the truncation lemma on random deep words under P_*, and
reports the largest finite-class value of L_{B0}(s) plus the tail (10).
"""
import random
import sys
from fractions import Fraction as F
from math import log2

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from p9_suffix_cover import restriction, tail_bound   # Claude's own code

KAPPA = log2(3)
KS = [int(a) for a in sys.argv[1:]] or [8, 9, 10, 11, 12]
EXTRA = 6


def words(k, smax, visit):
    """Call visit(letters, s, n) with b_w = n / 2^s for every word of depth k, s <= smax."""
    letters = []

    def rec(i, s, n):
        if i == k:
            visit(letters, s, n)
            return
        rest = k - i - 1                     # letters still to come after this one
        l = 1
        while s + l + rest <= smax:
            letters.append(l)
            rec(i + 1, s + l, n * (1 << l) + 3 ** i)
            letters.pop()
            l += 1
    rec(0, 0, 0)


def residue(n, s, mod):
    return n * pow(2, -s, mod) % mod


def best_gain_tables(kmax):
    """best[k][c] = largest gain > 1 of a depth-k word on cylinder c mod 3^k."""
    best = {}
    for k in range(1, kmax):
        mod = 3 ** k
        smax = int(KAPPA * k)
        tab = {}

        def visit(_, s, n):
            c = residue(n, s, mod)
            g = F(3 ** k, 1 << s)
            if g > 1 and (c not in tab or g > tab[c]):
                tab[c] = g
        words(k, smax, visit)
        best[k] = tab
    return best


def v2frac(x):
    """2-adic valuation of a nonzero Fraction."""
    n, d = x.numerator, x.denominator
    return ((n & -n).bit_length() - 1) - ((d & -d).bit_length() - 1)


def mod2(x, bits):
    """Residue of a Fraction with odd denominator modulo 2^bits."""
    m = 1 << bits
    return x.numerator * pow(x.denominator, -1, m) % m


def check_depth(k, best, stats):
    mod = 3 ** k
    smax = int(KAPPA * k) + EXTRA
    # pass 1: least s on each cylinder, and the number of words
    least, count = {}, [0]

    def first(_, s, n):
        c = residue(n, s, mod)
        count[0] += 1
        if c not in least or s < least[c]:
            least[c] = s
    words(k, smax, first)
    keep = set()
    for c, s0 in least.items():
        H0 = F(1)
        for kk in range(1, k):
            H0 = max(H0, best[kk].get(c % 3 ** kk, F(0)))
        if F(3 ** k, 1 << s0) > H0:
            keep.add(c)
    # pass 2: all words on record cylinders
    groups = {}

    def second(letters, s, n):
        c = residue(n, s, mod)
        if c in keep:
            groups.setdefault(c, []).append((tuple(letters), s, n))
    words(k, smax, second)
    records = 0
    maxL = {F(1, 3): None, F(103, 200): None, F(49, 100): None}
    for c, ws in groups.items():
        s0 = min(s for _, s, _ in ws)
        g = F(3 ** k, 1 << s0)
        H0 = F(1)
        for kk in range(1, k):
            H0 = max(H0, best[kk].get(c % 3 ** kk, F(0)))
        if not g > H0:
            continue
        records += 1
        R = g / H0
        assert 1 < R <= F(3, 2), (k, c, R)                                  # (d)
        q = {}
        for letters, s, n in ws:
            j = s - s0
            qq = F((1 << s) + n, 3 ** k) - 1
            q.setdefault(j, []).append((qq, letters))
        top = q[0]
        d = min(x for x, _ in top)
        for x, letters in top:
            assert letters[-1] == 1, (k, c, letters)                        # (c)
            assert x == 0 or v2frac(x) >= 2, (k, c, x)
        for j, lst in q.items():
            h = 1 << j
            vals = [x for x, _ in lst]
            assert len(set(vals)) == len(vals), (k, c, j)                   # (b)
            for x, letters in lst:
                diff = x - h * d
                assert diff.denominator == 1 and diff.numerator % 2 == 0    # (a)
                i = diff.numerator // 2
                stats["words"] += 1
                if j >= 1 and d <= 3 and not (-(3 * h) / 2 <= i <= h):     # (f)
                    assert 1 - F(1, 3) * (x * x - x) / (h * h) <= 0, (k, c, j, i)
                    stats["outside_range"] += 1
                if j >= 7 or (j == 0 and x != d):
                    continue
                tests = [(b, F(1)) for b in (2, 4, 6, 8, 10)]
                if R >= F(36, 25):
                    tests.append((10, F(36, 25)))
                for b, R0 in tests:
                    th, nl = restriction(j, i, mod2(d, b), b, R0)
                    if nl > k:
                        stats["skipped_deep"] += 1
                        continue
                    stats["tests"] += 1
                    assert th is not None and th <= d, (k, c, j, i, b, R0, th, d)   # (e)
        # Finite-class value of L at the table endpoints, plus (10) with J = EXTRA+1
        for sv in maxL:
            L = F(0)
            for j, lst in q.items():
                h = 1 << j
                L += sum(F(1, h * h) * (1 - sv * (x * x - x) / (h * h)) for x, _ in lst)
            L += tail_bound(EXTRA + 1, sv)
            if maxL[sv] is None or L > maxL[sv][0]:
                maxL[sv] = (L, R)
    return records, count[0], maxL


def truncation_lemma(trials=4000, depth=60, seed=20261231):
    """Random deep words under P_*: the truncated reverse process on q mod 2^r
    recovers the true letters while bits remain, and at a truncated step gives a
    letter <= the true one, a predecessor q >= the true one and a prefix gain
    <= the true one."""
    rng = random.Random(seed)
    checked = 0
    for _ in range(trials):
        letters = []
        for _ in range(depth):
            l = 1
            while rng.random() < 0.25:       # P(l) = 3 * 4^-l
                l += 1
            letters.append(l)
        qs = [F(0)]
        for l in letters:                    # q after each added (deeper) letter
            qs.append((F(1 << l) * (qs[-1] + 1) - 2) / 3)
        q = qs[-1]
        r = rng.randint(1, 40)
        res = mod2(q, r)
        cur, curreal, t, ratio_t, ratio_a = res, q, 0, F(1), F(1)
        rr = r
        while rr > 0:
            z = (3 * cur + 2) % (1 << rr)
            l = rr if z == 0 else ((z & -z).bit_length() - 1)
            actual = letters[-1 - t]
            pred_true = qs[-2 - t]
            pred_trunc = (3 * curreal + 2) / (1 << l) - 1
            if l < rr:
                assert l == actual and pred_trunc == pred_true
            else:
                assert l <= actual and pred_trunc >= pred_true >= 0
            ratio_t *= F(1 << l, 3)
            ratio_a *= F(1 << actual, 3)
            assert ratio_t <= ratio_a
            checked += 1
            if l == rr:
                break
            cur = ((z >> l) - 1) % (1 << (rr - l))
            curreal = pred_true
            rr -= l
            t += 1
    return checked


def main():
    print("truncation lemma: steps checked", truncation_lemma())
    kmax = max(KS)
    best = best_gain_tables(kmax)
    for k in KS:
        stats = dict(words=0, tests=0, skipped_deep=0, outside_range=0)
        records, nwords, maxL = check_depth(k, best, stats)
        print(f"depth {k}: words enumerated {nwords}, record cylinders {records}, "
              f"words in records {stats['words']}, suffix tests passed {stats['tests']} "
              f"(skipped as reading past the root {stats['skipped_deep']}), "
              f"words beyond -3h/2..h with d<=3 (all nonpositive) {stats['outside_range']}")
        for sv, (L, R) in maxL.items():
            print(f"   max over records of finite-class L + tail at s={sv}: {float(L):.6f} (R={float(R):.4f})")
    print("PASS")


if __name__ == "__main__":
    main()
