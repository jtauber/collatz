"""Exact finite checks for the time-shift appendix. No asymptotic fitting."""
from collections import Counter
from fractions import Fraction
from math import comb, isqrt

from check import step


def geom_mass(d, w):
    assert w >= d >= 1
    return Fraction(comb(w - 1, d - 1), 2**w)


def nearest(q):
    """Integer nearest to q log_3(2), by integer comparisons."""
    p = 0
    while 3**(2*p + 1) < 4**abs(q):
        p += 1
    return p if q >= 0 else -p


def weights():
    comparisons = 0
    lowest = Fraction(1)
    for L in (1600, 3600, 6400, 10000, 25600):
        n = L // 20
        d = n - n // 10
        k = isqrt(L)
        for q_abs in range((k+1)//2, k+1):
            for q in (q_abs, -q_abs):
                p = nearest(q)
                r = Fraction(2)**q / Fraction(3)**p
                assert Fraction(1, 3) < r*r < 3
                assert n + p > n - d
                base = geom_mass(d+p, 2*d+q) / geom_mass(d, 2*d)
                lowest = min(base, lowest)
                w = 2*d
                value = base
                # Walk to the edge of each half, in opposite directions.
                for _ in range(d // 10):
                    left = w if q > 0 else w - 1
                    gain = Fraction((left+q)*(left-d+1), left*(left+q-d-p+1))
                    assert (gain - 1) * q > 0
                    value *= gain if q > 0 else 1/gain
                    w += 1 if q > 0 else -1
                    assert value >= base
                    comparisons += 1
                assert value == geom_mass(d+p, w+q) / geom_mass(d, w)
                # The matched real intervals and residual durations coincide.
                u = w + 2*(n-d)
                assert (Fraction(3)**(n+p) / Fraction(2)**(u+q) * r
                        == Fraction(3)**n / Fraction(2)**u)
                assert L+q-(u+q) == L-u
    print("ratio steps", comparisons, "minimum centre ratio rounded down to 1e-6",
          lowest.numerator*10**6 // lowest.denominator)


def target_sets():
    # Exhaust all subsets of a finite window, including the empty set and
    # sets containing periodic points. Use every observed date in a path.
    trials = 0
    for x in range(1, 97):
        path = [x]
        for _ in range(54):
            path.append(step(path[-1]))
        for mask in range(1 << 8):
            target = {i+1 for i in range(8) if mask & (1 << i)}
            hits = [i for i, y in enumerate(path) if y in target]
            for ell in (1, 2, 4, 7):
                # Test membership in {y : tau_B(y) = ell} directly.
                visits = [i for i in range(len(path)-ell)
                          if path[i+ell] in target and target.isdisjoint(path[i:i+ell])]
                assert visits == [i-ell for j, i in enumerate(hits)
                                  if i >= ell and (not j or hits[j-1] < i-ell)]
                assert all(t-s >= ell+1 for s, t in zip(visits, visits[1:]))
                if hits and ell <= hits[0]:
                    assert visits[0] == hits[0]-ell
                trials += 1
    print("path, set and window triples", trials)


def distance(x, y):
    return sum((x-y).values())  # unnormalised TV for equal total counts


def progression_cut():
    """Reconstruct at a shortcut date and check the scaled count bound."""
    def norm(x, y):
        return sum((x-y).values()) + sum((y-x).values())

    def advance(y, count):
        for _ in range(count):
            y = step(y)
        return y

    comparisons = tails = 0
    for offset in (0, 157):
        for j in (0, 2, 5):
            n, t = 3, 19
            pairs, direct = Counter(), Counter()
            rows = []
            for z in range(offset+1, offset+4097):
                if not z % 2:
                    continue
                y, v = z, 0
                for _ in range(n):
                    y, v = step(y), v+1
                    while y % 2 == 0:
                        y, v = step(y), v+1
                x = z << j
                endpoint = advance(x, t)
                if v <= 3*n:
                    assert endpoint == advance(y, t-j-v)
                else:
                    tails += 1
                pairs[y, v] += 1
                direct[endpoint] += 1
                rows.append((x, z, y, v, endpoint))
            for modulus in (3, 5, 9, 15, 27, 35):
                by_pair = [Counter() for _ in range(modulus)]
                by_date = [Counter() for _ in range(modulus)]
                for x, z, y, v, endpoint in rows:
                    a = x % modulus
                    assert z % modulus == a * pow(2, -j, modulus) % modulus
                    by_pair[a][y, v] += modulus
                    by_date[a][endpoint] += modulus
                tail = sum(c for (_, v), c in pairs.items() if v > 3*n)
                for fine, actual in zip(by_pair, by_date):
                    fine_tail = sum(c for (_, v), c in fine.items() if v > 3*n)
                    error = norm(fine, pairs)
                    assert fine_tail <= tail + error
                    assert norm(actual, direct) <= error + 2*(fine_tail + tail)
                    comparisons += 1
    assert tails > 0
    print("scaled comparisons at the cut", comparisons, "long durations", tails)


def shifts(m, fifths):
    n = 2**m
    xs = range(n*fifths//5 + 1, n+1)
    laws = [Counter(xs)]
    for _ in range(6*m):
        after = Counter()
        for y, count in laws[-1].items():
            after[step(y)] += count
        laws.append(after)
    for q in range(1, 2*m+1):
        for t in range(m, 4*m):
            d = distance(laws[t], laws[t+q])
            assert distance(laws[t+1], laws[t+q+1]) <= d
            if t+2*q <= 6*m:
                assert distance(laws[t], laws[t+2*q]) <= 2*d
    print(m, fifths, len(xs), distance(laws[5*m], laws[6*m]),
          max(h[4] for h in laws))


if __name__ == "__main__":
    weights()
    target_sets()
    progression_cut()
    print("m lower_fifths starts unmatched_5m_6m max_count_at_4_through_6m")
    for m in (8, 12, 16):
        for fifths in (0, 4):
            shifts(m, fifths)
