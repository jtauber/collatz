"""Independent check of meeting.md (1)-(2), the L=2 test and the Section 5 table.

Reviewer code (Claude). Shares no code with meeting.py or check.py for the
computation. Every history comes from walking an actual integer start.

For a tie n and count k, list every start r in [0, 2^n) whose shortcut
trajectory is positive (3^{A_i} > 2^i for 1 <= i <= n) with A_n = k.
For a window [x, x + w 2^n) the starts with residue r are r + t 2^n, and the
state after n steps is T^n(r) + 3^k t (checked by direct walking for n <= 13).

For a cut depth L (j = n - L), group histories by their last L bits s.
d_s is the vote of the histories ending in s.  A pair of suffixes (s, t), s
ending in one and t ending in zero, is "resolved" if their count paths over
times j..n-1 meet, "unresolved" if s stays strictly below t.  Then
  C_L    = sum over resolved pairs of d_s d_t
  signed = sum over unresolved pairs of d_s d_t
  E_L    = sum over unresolved pairs of |d_s| |d_t|
  U_L    = sum over unresolved pairs of n_s n_t   (n_s = number of histories)
This is the reviewer's reading of the note: d_s = F_{j,a}(x - X(s)).

Optionally (--compare) the rows are compared with meeting.meeting() for the
placements and depths that meeting.py visits.
"""
import sys
from itertools import product


def ceil_count(i):
    a = 0
    while 3**a < 2**i:
        a += 1
    return a


def is_tie(n):
    k = ceil_count(n)
    return 2**(n+1) < 3**k and 3**(k+1) < 2**(n+3)


def T(z):
    return z//2 if z % 2 == 0 else (3*z+1)//2


def lab(y):
    """+1 if at most one odd step among the next three, else -1."""
    ones = 0
    for _ in range(3):
        ones += y % 2
        y = T(y)
    return 1 if ones <= 1 else -1


LAB = [lab(y) for y in range(8)]
assert LAB == [1, -1, 1, -1, 1, 1, -1, -1]


def histories(n):
    """Literal walk of every start in [0, 2^n). Returns list of (r, bits, T^n r)."""
    k = ceil_count(n)
    out = []
    pow2 = [2**i for i in range(n+1)]
    pow3 = [3**a for a in range(n+1)]
    for r in range(2**n):
        z, a, bits, ok = r, 0, [], True
        for i in range(1, n+1):
            b = z % 2
            bits.append(b)
            a += b
            z = (3*z+1)//2 if b else z//2
            if pow3[a] <= pow2[i]:
                ok = False
                break
        if ok and a == k:
            out.append((r, tuple(bits), z))
    return out


def votes(n, hist, x, w):
    """Window vote of each history over [x, x + w 2^n)."""
    B, k = 2**n, ceil_count(n)
    m3 = pow(3, k, 8)
    res = []
    for r, bits, y in hist:
        z0 = x + ((r - x) % B)
        t0 = (z0 - r)//B
        res.append(sum(LAB[(y + m3*(t0+d)) % 8] for d in range(w)))
    return res


def votes_direct(n, x, w):
    """Walk every start of the window literally (small n only)."""
    B, k = 2**n, ceil_count(n)
    v = {}
    for z in range(x, x + w*B):
        y, a, ok, bits = z, 0, True, []
        for i in range(1, n+1):
            b = y % 2
            bits.append(b)
            a += b
            y = T(y)
            if 3**a <= 2**i:
                ok = False
                break
        if ok and a == k:
            v[z % B] = v.get(z % B, 0) + lab(y)
    return v


def suffix_rows(n, hist, vote, Lmax):
    k = ceil_count(n)
    m = n - 1
    D = [0, 0]
    for (r, bits, y), v in zip(hist, vote):
        D[bits[-1]] += v
    rows = {}
    for L in range(1, Lmax+1):
        j = n - L
        d, cnt = {}, {}
        for (r, bits, y), v in zip(hist, vote):
            s = bits[n-L:]
            d[s] = d.get(s, 0) + v
            cnt[s] = cnt.get(s, 0) + 1
        ones = [s for s in d if s[-1] == 1]
        zeros = [s for s in d if s[-1] == 0]

        def path(s):
            a = k - sum(s)
            p = [a]
            for b in s[:-1]:          # counts at times j..n-1
                a += b
                p.append(a)
            return p
        C = sig = E = U = 0
        for s in ones:
            ps = path(s)
            for t in zeros:
                pt = path(t)
                if all(u < v for u, v in zip(ps, pt)):
                    sig += d[s]*d[t]
                    E += abs(d[s])*abs(d[t])
                    U += cnt[s]*cnt[t]
                else:
                    C += d[s]*d[t]
        assert C + sig == D[0]*D[1]
        rows[L] = (C, sig, E, U)
    return D, rows


def l2_test(n, hist, vote):
    d = {}
    for (r, bits, y), v in zip(hist, vote):
        s = bits[-2:]
        d[s] = d.get(s, 0) + v
    g = lambda s: d.get(s, 0)
    lhs = (g((0, 1))*g((1, 0)) + abs(g((0, 1))*g((0, 0)))
           + abs(g((1, 1))*g((1, 0))) + abs(g((1, 1))*g((0, 0))))
    return lhs


def main():
    compare = "--compare" in sys.argv
    if compare:
        import os
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                        "..", "..", "..", "first-drop", "onebit"))
        import meeting as M
    ties = [n for n in range(5, 22) if is_tie(n)]
    print("ties 5..21:", ties)
    for n in ties:
        k, B = ceil_count(n), 2**n
        hist = histories(n)
        N1 = sum(1 for h in hist if h[1][-1] == 1)
        N0 = len(hist) - N1
        print(f"\nn={n} k={k} histories={len(hist)} N1={N1} N0={N0}")
        Lmax = n - 2 if n <= 13 else 6
        # literal walk of whole windows agrees with the lift formula
        if n <= 13:
            for x8 in (0, 8, 35, 61):
                x = x8 * B // 8
                for w in (1, 3):
                    v = votes(n, hist, x, w)
                    vd = votes_direct(n, x, w)
                    rs = {h[0] for h in hist}
                    assert set(vd) <= rs, "lift"
                    assert all(vd.get(h[0], 0) == vv for h, vv in zip(hist, v)), "lift"
            print("  window votes by lift formula = literal walk of every start (4 placements, w=1,3)")
        nwin = ncert2 = nfail2 = 0
        fail_example = None
        mism = 0
        checked = 0
        for x8 in range(64):
            x = x8 * B // 8
            for w in (1, 3, 5, 7):
                vote = votes(n, hist, x, w)
                D, rows = suffix_rows(n, hist, vote, Lmax)
                # (2) and the bound E <= 9U at every depth
                for L, (C, sig, E, U) in rows.items():
                    assert abs(D[0]*D[1] - C) <= E <= 9*U
                    if L >= n - 2:
                        assert (sig, E, U) == (0, 0, 0)
                lhs = l2_test(n, hist, vote)
                assert lhs == rows[2][0] + rows[2][2], "L=2 formula"
                if D[0]*D[1] < 0:
                    nwin += 1
                    if lhs < 0:
                        ncert2 += 1
                    else:
                        nfail2 += 1
                        if fail_example is None:
                            fail_example = (x8, w, D, rows[2])
                if compare and w in (1, 3) and (x8 % 8 == 0 or x8 == 35):
                    stop = 2 if n <= 13 else max(2, n-6)
                    (d0, d1), table = M.meeting(n, x, w, stop)
                    assert (d0, d1) == (D[0], D[1]), "votes"
                    for L, acc, signed, budget, mass in table:
                        checked += 1
                        if (acc, signed, budget, mass) != rows[L]:
                            mism += 1
        print(f"  placements x = jB/8, j<64, w in 1,3,5,7: wins {nwin}, "
              f"L=2 test certifies {ncert2}, fails at a true win {nfail2}")
        if fail_example:
            x8, w, D, (C, sig, E, U) = fail_example
            print(f"  first L=2 failure at a win: 8x/B={x8} w={w} D0={D[0]} D1={D[1]} "
                  f"C2={C} signed={sig} E2={E}")
        if compare:
            print(f"  rows compared with meeting.meeting(): {checked}, mismatches {mism}")
        # smallest certifying depth L (C_L + E_L < 0) over meeting.py's nine placements
        for w in (1, 3):
            best = None
            for x8 in [8*i for i in range(8)] + [35]:
                D, rows = suffix_rows(n, hist, votes(n, hist, x8*B//8, w), min(n-2, 6))
                for L, (C, sig, E, U) in sorted(rows.items()):
                    if C + E < 0 and (best is None or L < best[0]):
                        best = (L, x8)
            print(f"  w={w}: smallest certifying L over the nine placements: {best[0]} (8x/B={best[1]})")
        # rows of the meeting.md table
        for (nn, w, x8) in [(10, 1, 8), (13, 3, 35), (18, 1, 56), (21, 1, 24), (21, 3, 35)]:
            if nn == n:
                vote = votes(n, hist, x8*B//8, w)
                D, rows = suffix_rows(n, hist, vote, 2)
                C, sig, E, U = rows[2]
                print(f"  table row n={n} w={w} x/B={x8}/8: C2={C} E2={E} D1D0={D[0]*D[1]} "
                      f"signed={sig} U2={U}")
        # complement and period-8 laws for the product and the cut quantities
        for x8 in (0, 13, 35):
            x = x8*B//8
            for w in (1, 3):
                a = suffix_rows(n, hist, votes(n, hist, x, w), 3)
                b = suffix_rows(n, hist, votes(n, hist, x + w*B, 8-w), 3)
                c = suffix_rows(n, hist, votes(n, hist, x, w+8), 3)
                assert b[0] == [-a[0][0], -a[0][1]] and b[1] == a[1] and c == a
        print("  complement (8-w at x+wB) negates both votes and keeps C_L, E_L; w+8 changes nothing")
    print("\nPASS")


if __name__ == "__main__":
    main()
