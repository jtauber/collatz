"""Pair-by-pair check of meeting.md (1), its last-common-count decomposition,
and the definition of U_L, by enumerating every pair of literal histories.

Reviewer code (Claude). Uses the literal history list and window votes from
literal_expansion.py (also reviewer code), nothing from the author.

For every pair (p, q), p ending in one and q ending in zero, let T be the last
time <= n-1 at which their running counts agree.  Checks:
  * 2 <= T <= n-2, and p is strictly below q at every time T+1..n-1;
  * for each (T, common count a, tail of p, tail of q) the number of pairs is
    P_{T,a}^2 (the two prefixes are free and independent);
  * the first two tail edges differ (p takes 0, q takes 1) and the shift
    X(s) - X(t) has 2-adic valuation exactly T, using literal source lifts of
    the two histories (prefix of p + tail of p) and (prefix of p + tail of q);
  * sum over pairs with T >= n-L of f_p f_q equals C_L from the suffix method,
    and #pairs with T < n-L equals U_L, at several placements.
"""
from literal_expansion import ceil_count, is_tie, histories, votes, suffix_rows


def source_lift(n, r, y):
    """Literal source residue mod 2^(n+3) of the history at r: the lift
    r + t 2^n whose state after n steps is 0 mod 8 (state is y + 3^k t)."""
    k = ceil_count(n)
    for t in range(8):
        if (y + 3**k * t) % 8 == 0:
            return r + t * 2**n
    raise AssertionError


def v2(x):
    c = 0
    while x % 2 == 0:
        x //= 2
        c += 1
    return c


def main():
    for n in (5, 10, 13, 18):
        assert is_tie(n)
        k, B, Q = ceil_count(n), 2**n, 2**(n+3)
        hist = histories(n)
        traj = []
        for r, bits, y in hist:
            c = [0]
            for b in bits:
                c.append(c[-1] + b)
            traj.append(c)
        lift = [source_lift(n, r, y) for r, bits, y in hist]
        index = {bits: i for i, (r, bits, y) in enumerate(hist)}
        I1 = [i for i, h in enumerate(hist) if h[1][-1] == 1]
        I0 = [i for i, h in enumerate(hist) if h[1][-1] == 0]
        # P_{i,a}: number of distinct positive prefixes of length i, weight a
        # among the literal histories that extend to the cell (every positive
        # prefix extends, checked by comparing with all prefixes seen).
        pref = {}
        for r, bits, y in hist:
            for i in range(n+1):
                pref.setdefault((i, sum(bits[:i])), set()).add(bits[:i])
        P = {key: len(v) for key, v in pref.items()}
        # independent count of all positive words of length i and weight a
        allp = {(0, 0): 1}
        for i in range(1, n+1):
            for a in range(i+1):
                if 3**a > 2**i:
                    allp[(i, a)] = allp.get((i-1, a), 0) + allp.get((i-1, a-1), 0)
        assert all(P[key] == allp[key] for key in P)
        Tof = {}
        keys = {}
        hist_T = [0]*(n+1)
        for p in I1:
            cp, bp = traj[p], hist[p][1]
            for q in I0:
                cq, bq = traj[q], hist[q][1]
                T = n - 1
                while cp[T] != cq[T]:
                    T -= 1
                assert 2 <= T <= n-2
                assert all(cp[i] < cq[i] for i in range(T+1, n))
                assert bp[T] == 0 and bq[T] == 1
                # same prefix as p, tail of q: a literal history by independence
                q2 = index[bp[:T] + bq[T:]]
                assert v2((lift[p] - lift[q2]) % Q) == T
                Tof[(p, q)] = T
                hist_T[T] += 1
                key = (T, cp[T], bp[T:], bq[T:])
                keys[key] = keys.get(key, 0) + 1
        for (T, a, s, t), c in keys.items():
            assert c == P[(T, a)]**2, (T, a)
        print(f"n={n}: {len(I1)}x{len(I0)} pairs; last common count T in "
              f"[{min(i for i,v in enumerate(hist_T) if v)}, {max(i for i,v in enumerate(hist_T) if v)}]; "
              f"{len(keys)} (T,a,s,t) classes each of size P_(T,a)^2; "
              f"strict order after T; 2-adic valuation of shift = T")
        print("   pairs by T:", {T: c for T, c in enumerate(hist_T) if c})
        Lmax = n - 2
        for x8, w in ((8, 1), (35, 3), (56, 1), (13, 5), (61, 7)):
            x = x8 * B // 8
            vote = votes(n, hist, x, w)
            D, rows = suffix_rows(n, hist, vote, min(Lmax, 8))
            byT = [0]*(n+1)
            for (p, q), T in Tof.items():
                byT[T] += vote[p]*vote[q]
            assert sum(byT) == D[0]*D[1]
            for L, (C, sig, E, U) in rows.items():
                j = n - L
                assert sum(byT[j:]) == C
                assert sum(byT[:j]) == sig
                assert sum(hist_T[:j]) == U
        print("   C_L, signed remainder and U_L agree with the pair sums at 5 placements")
    print("PASS")


if __name__ == "__main__":
    main()
