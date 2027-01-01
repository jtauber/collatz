"""Claude's independent checks for arithmetic-exits/depth_five.md (body da8553aa791d). Standard library only.

Method (independent of depth_five.py): for a target r, enumerate every backward path from r under the odd map with
all vertices in (r, Ymax]. A path with start x, odd depth k, total s, first valuation v = v2(3x + 1) and largest
vertex M is admissible exactly for integer caps Y in [M, 2x - 1]. Two paths are chosen independently, so the caps
where some pair with clocks (k, s) and (k + 1, s + 1) works are U4(k, s) ∩ U6(k + 1, s + 1), the intersection of
the unions of the admissible intervals. K(r, Y) is the least k whose union over s contains Y. Everything is integral.
Run: python3 -I -B depth_five_checks.py
"""
from fractions import Fraction


def backward_paths(r, ymax, kmax):
    """Yield (k, s, v, x, M) for every backward path from r of odd depth 1..kmax with all vertices in (r, ymax]."""
    out = []
    stack = [(r, 0, 0, 0)]  # node, depth, total, max so far (0: none yet)
    while stack:
        n, d, s, m = stack.pop()
        e = 1
        while n << e <= 3 * ymax + 1:
            t = (n << e) - 1
            if t % 3 == 0:
                p = t // 3
                if r < p <= ymax:
                    mm = max(m, p)
                    out.append((d + 1, s + e, e, p, mm))
                    if d + 1 < kmax and p % 3:
                        stack.append((p, d + 1, s + e, mm))
            e += 1
    return out


def union(iv):
    """Merge closed integer intervals."""
    iv = sorted(iv)
    res = []
    for a, b in iv:
        if res and a <= res[-1][1] + 1:
            if b > res[-1][1]:
                res[-1][1] = b
        else:
            res.append([a, b])
    return res


def intersect(u, w):
    res, i, j = [], 0, 0
    while i < len(u) and j < len(w):
        a, b = max(u[i][0], w[j][0]), min(u[i][1], w[j][1])
        if a <= b:
            res.append([a, b])
        if u[i][1] < w[j][1]:
            i += 1
        else:
            j += 1
    return res


def depth_sets(r, ymax, kmax):
    """For k = 0..kmax, the merged set of caps Y <= ymax where a pair with first clock (k, s) exists for some s."""
    by = {}
    for k, s, v, x, m in backward_paths(r, ymax, kmax + 1):
        if x > ymax or 2 * x - 1 < m:
            continue
        by.setdefault((v, k, s), []).append((m, 2 * x - 1))
    sets = {}
    for (v, k, s), iv in by.items():
        if v != 4 or k > kmax:
            continue
        other = by.get((6, k + 1, s + 1))
        if other:
            sets.setdefault(k, []).extend(intersect(union(iv), union(other)))
    return {k: union(iv) for k, iv in sets.items()}


def complement(sets, kmax, lo, hi):
    """Caps in [lo, hi] not covered by any depth <= kmax, as merged intervals."""
    cov = union([tuple(i) for k in sets if k <= kmax for i in sets[k]])
    res, cur = [], lo
    for a, b in cov:
        if b < cur:
            continue
        if a > hi:
            break
        if a > cur:
            res.append([cur, min(a - 1, hi)])
        cur = max(cur, b + 1)
        if cur > hi:
            break
    if cur <= hi:
        res.append([cur, hi])
    return res


def covered(sets, k, a, b):
    """Is [a, b] inside the depth-k set?"""
    return any(x <= a and b <= y for x, y in sets.get(k, []))


def ceil_div(a, b):
    return -((-a) // b)


FAMILIES = [(24, 43, 1051318, 1049131), (24, 53, 2491574, 524651), (25, 143, 1051318, 1049131)]


def predicted_gaps(r, n_hi):
    gaps = []
    for n, res, L, H in FAMILIES:
        if r % 162 == res and n <= n_hi:
            lo, hi = Fraction(2 ** (n + 2) * r - L, 81), Fraction(2 ** (n + 2) * r - H, 81)
            assert lo.denominator == 1 and hi.denominator == 1, (r, n)
            gaps.append([int(lo), int(hi) - 1])
    return sorted(gaps)


def check_b5(r, top_exp=28):
    """On [ceil(2^25 r / 81), floor(2^top_exp r / 81)], the caps with K > 5 are exactly the rows of (1), and K = 6 there."""
    lo, hi = ceil_div(2 ** 25 * r, 81), 2 ** top_exp * r // 81
    sets = depth_sets(r, hi, 6)
    gaps = complement(sets, 5, lo, hi)
    want = [g for g in predicted_gaps(r, top_exp - 2) if g[0] >= lo]
    assert gaps == want, (r, gaps, want)
    for a, b in gaps:
        assert covered(sets, 6, a, b), (r, a, b)
    return sum(b - a + 1 for a, b in gaps)


def check_b6(r):
    """On [ceil(B6 r), ceil(2^25 r / 81) - 1], K <= 6; for r = 269, 647 mod 729, K = 8 exactly on (6)."""
    lo, hi = ceil_div(2 ** 27 * r, 729), ceil_div(2 ** 25 * r, 81) - 1
    sets = depth_sets(r, hi, 6)
    assert complement(sets, 6, lo, hi) == [], r
    n8 = 0
    if r % 729 in (269, 647):
        a = (2 ** 27 * (r - 9)) // 729                               # floor(B6 (r - 9))
        bnd = Fraction(2 ** 27, 729) * (r - Fraction(3 ** 7 - 2 ** 7, 2 ** 8))
        b = ceil_div(bnd.numerator, bnd.denominator) - 1              # largest Y < bnd
        s8 = depth_sets(r, b, 8)
        assert complement(s8, 7, a, b) == [[a, b]], r                # no k <= 7 anywhere on (6)
        assert covered(s8, 8, a, b), r                               # k = 8 throughout
        # (6) is an implication: report the whole run of caps around it where no depth <= 7 works
        top = ceil_div(2 ** 27 * r, 729)
        s_run = depth_sets(r, top, 7)
        run = [g for g in complement(s_run, 7, 1, top) if g[0] <= a and b <= g[1]]
        assert len(run) == 1
        n8 = (b - a + 1, tuple(run[0]))
    return n8


def forward(x, r):
    k = s = 0
    path = []
    while x != r:
        y = 3 * x + 1
        v = (y & -y).bit_length() - 1
        path.append(x)
        x = y >> v
        k += 1
        s += v
    return k, s, path


def main():
    r, n = 143, 25
    lo, hi = (2 ** 27 * r - 1051318) // 81, (2 ** 27 * r - 1049131) // 81 - 1
    print("opening example, target 143: the n = 25 row is caps %d..%d, %d caps; the note's first failing cap is 236939306: %s"
          % (lo, hi, hi - lo + 1, lo == 236939306))
    s143 = depth_sets(143, hi + 10, 6)
    Kat = lambda Y: min(k for k in s143 if covered(s143, k, Y, Y))
    print("  least first depth at 143: %d just before, %d on the row, %d just after (note: three, six, four)"
          % (Kat(lo - 1), max(Kat(Y) for Y in range(lo, hi + 1)), Kat(hi + 1)))
    k1, s1, p1 = forward(44023045, 269)
    k2, s2, p2 = forward(29348629, 269)
    ok = all(269 < q <= 47869148 for q in p1 + p2) and 44023045 > 48045349 // 2 and 29348629 > 48045349 // 2
    print("(6) example at 269: clocks %s and %s; first valuations %d and %d; both starts above Y/2 and the path below Y "
          "throughout 47869148..48045349: %s" % ((k1, s1), (k2, s2), ((3 * 44023045 + 1) & -(3 * 44023045 + 1)).bit_length() - 1,
                                               ((3 * 29348629 + 1) & -(3 * 29348629 + 1)).bit_length() - 1, ok))
    s_ex = depth_sets(162755, 8519539726, 7)
    print("ArithmeticReview Finding 2 example, r = 162755, Y = 8519539726: least first depth %d"
          % min(k for k in s_ex if covered(s_ex, k, 8519539726, 8519539726)))
    print("B = 2^27/81 = %s; B_6 = 2^27/729 = %s; B - (1049131 + 81)/(81 r) at r = 143 gives %s"
          % (Fraction(2 ** 27, 81), Fraction(2 ** 27, 729), float(Fraction(2 ** 27, 81) - Fraction(1049212, 81 * 143))))
    # Theorem: every target class mod 162 that carries a family, the first few members, plus all small targets
    targets = [t for t in range(1, 3000, 2) if t % 3] + [43 + 162 * j for j in range(1, 4)] + [53 + 162 * j for j in range(1, 4)] \
        + [143 + 162 * j for j in range(1, 4)]
    tot = {}
    for t in sorted(set(targets)):
        c = check_b5(t)
        if c:
            tot[t] = c
    from collections import Counter
    print("Theorem (B_5), caps 2^25 r/81 .. 2^28 r/81, all %d targets below 3000 (every odd class mod 2·3^6): K > 5 exactly "
          "on the rows of (1), where K = 6; %d targets have failures, with failing-cap counts %s"
          % (len(set(targets)), len(tot), dict(Counter(tot.values()))))
    print("  targets with failures, by residue mod 162: %s" % dict(Counter(t % 162 for t in tot)))
    small = [t for t in range(1, 500, 2) if t % 3]
    for t in small:
        check_b5(t, 29)
    print("the same up to 2^29 r/81 for the %d targets below 500" % len(small))
    tgt6 = [t for t in range(1, 3000, 2) if t % 3]
    n8 = {t: check_b6(t) for t in tgt6}
    print("(5) B_6: K <= 6 on [B_6 r, 2^25 r/81) for all %d targets below 3000" % len(tgt6))
    for t, c in n8.items():
        if c:
            print("  (6) at r = %d: K = 8 on all %d caps; the whole run of caps with no pair at depth <= 7 is %d..%d "
                  "(ratios %.0f..%.0f against B_6 = %.0f)" % (t, c[0], c[1][0], c[1][1], c[1][0] / t, c[1][1] / t, 2 ** 27 / 729))
    print("PASS")


if __name__ == "__main__":
    main()
