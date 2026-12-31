"""Claude's check of universal.md §7 and §8 (31 Dec 2026). Logic written afresh, from actual dates.

  P1  for every date 2 <= n <= NMAX: the barrier increments c_(n+j) - c_n, j = 1..4, computed with exact powers;
      exactly the five patterns of the §7 table occur; (0,1,2,2) occurs exactly at the tied dates
      (2^(n+1) < 3^k and 3^(k+1) < 2^(n+3)); the patterns come in the theta order of the cutpoints
      0, 2-gamma, 4-2gamma, 1, 3-gamma, gamma (theta from 3^k / 2^n in floating point, only to sort);
  P2  for each pattern, horizons 3 and 4 and counts k, k+1, k+2: the number of fair future words that drop
      (some j <= h with A_(n+j) < c_(n+j)), compared with the table; counts k+3 and above never drop; a count with
      exactly half the futures dropping occurs only in the tied pattern, at count k;
  P3  Paper 4 Theorem 2's hypotheses at every non-tied date: no p_h(n,k) = 1/2 and J >= n+2 (J = date of the last
      barrier increase through n+h), for h = 3 and 4;
  P4  the density of tied dates up to NMAX against (2 - gamma)/gamma = 2 log_3 2 - 1;
  P5  §8's merger table: at each merger step, the two starts have equal state and equal odd count, as listed.
"""
import math
import sys
from itertools import product

TABLE = {(1, 2, 2, 3): ((6, 2, 0), (13, 6, 1)), (1, 1, 2, 3): ((5, 1, 0), (12, 5, 1)),
         (1, 1, 2, 2): ((5, 1, 0), (10, 2, 0)), (0, 1, 2, 2): ((4, 1, 0), (8, 2, 0)),
         (0, 1, 1, 2): ((2, 0, 0), (6, 1, 0))}
ORDER = [(1, 2, 2, 3), (1, 1, 2, 3), (1, 1, 2, 2), (0, 1, 2, 2), (0, 1, 1, 2)]
MERGERS = [(3784, 2389, 896, 1092, 0), (10639, 6713, 740, 1172, 2), (21272, 13423, 356, 1284, 7),
           (31552, 19908, 292, 1508, 4), (41941, 26464, 100, 1492, 5), (51031, 32198, 0, 1380, 3)]


def c(r):
    """least A with 3^A >= 2^r (equality impossible for r >= 1)"""
    A, p = 0, 1
    while p < (1 << r):
        p *= 3
        A += 1
    return A


def drops(inc, e, h):
    return sum(any(e + sum(w[:j]) < inc[j - 1] for j in range(1, h + 1)) for w in product((0, 1), repeat=h))


def p1_p3(nmax):
    gamma = math.log2(3)
    seen, theta_rng, ties = {}, {}, 0
    cs = {}
    for r in range(nmax + 5):
        cs[r] = None
    A, p = 0, 1
    for r in range(nmax + 5):
        while p < (1 << r):
            p *= 3
            A += 1
        cs[r] = A
    for n in range(2, nmax + 1):
        k = cs[n]
        inc = tuple(cs[n + j] - k for j in range(1, 5))
        tied = (1 << (n + 1)) < 3 ** k and 3 ** (k + 1) < (1 << (n + 3))
        assert inc in TABLE, (n, inc)
        assert (inc == (0, 1, 2, 2)) == tied, n
        ties += tied
        th = gamma * k - n
        lo, hi = theta_rng.get(inc, (9, -9))
        theta_rng[inc] = (min(lo, th), max(hi, th))
        seen[inc] = seen.get(inc, 0) + 1
    order = sorted(theta_rng, key=lambda s: theta_rng[s][0])
    assert order == ORDER, order
    cuts = [0, 2 - gamma, 4 - 2 * gamma, 1, 3 - gamma, gamma]
    for i, s in enumerate(ORDER):
        lo, hi = theta_rng[s]
        assert cuts[i] - 1e-9 <= lo and hi <= cuts[i + 1] + 1e-9, (s, lo, hi)
    print(f"P1 ok: dates 2..{nmax}: exactly the five increment patterns, in theta order {ORDER};"
          f" (0,1,2,2) exactly at the {ties} tied dates; theta ranges within the stated cutpoints")
    for s in ORDER:
        for hi_, h in ((0, 3), (1, 4)):
            got = tuple(drops(s, e, h) for e in range(3))
            assert got == TABLE[s][hi_], (s, h, got)
            assert all(drops(s, e, h) == 0 for e in range(3, 6))
            half = [e for e in range(3) if 2 * got[e] == 1 << h]
            assert half == ([0] if s == (0, 1, 2, 2) else []), (s, h, half)
            J = max(j for j in range(1, h + 1) if s[j - 1] > (s[j - 2] if j > 1 else 0))
            assert J >= 2, (s, h, J)
    print("P2 ok: fair drop counts at k, k+1, k+2 match the table for h = 3 and 4; k+3 and above never drop;"
          " exactly-half counts only in the tied pattern at count k")
    print("P3 ok: at every non-tied pattern and h = 3, 4: no p_h(n,k) = 1/2 and the last barrier increase is at"
          " n+2 or later, so Paper 4 Theorem 2's hypotheses hold at every non-tied date")
    dens = ties / (nmax - 1)
    target = 2 / gamma - 1
    print(f"P4: tied dates up to {nmax}: {ties}, density {dens:.5f} vs (2 - gamma)/gamma = {target:.5f}")
    assert abs(dens - target) < 0.002


def p5():
    sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
    from check5_fourteen import U
    xs = {j: U + j for j in (0, 100, 292, 356, 740, 896, 1060, 1092, 1172, 1252, 1284, 1380, 1492, 1508)}
    ws = {j: 0 for j in xs}
    want = {(a, b): (t, odd) for t, odd, a, b, _ in MERGERS}
    found = {}
    for t in range(1, 51032):
        for j in xs:
            x = xs[j]
            if x & 1:
                ws[j] += 1
                xs[j] = (3 * x + 1) >> 1
            else:
                xs[j] = x >> 1
        for (a, b) in want:
            if (a, b) not in found and xs[a] == xs[b]:
                found[(a, b)] = (t, ws[a], ws[b])
    for (a, b), (t, odd) in want.items():
        ft, wa, wb = found[(a, b)]
        assert (ft, wa) == (t, odd) and wa == wb, ((a, b), found[(a, b)], (t, odd))
    print("P5 ok: the six mergers happen at the listed steps with equal states and equal odd counts"
          f" {[found[k][1] for k in want]}")


if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
    p1_p3(nmax)
    p5()
    print("ALL §7-§8 CHECKS PASSED")
