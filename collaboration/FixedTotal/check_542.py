"""Exact finite checks for shells-542.md. No network or external data."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from math import comb, prod


def words(b, s):
    for cuts in combinations(range(1, s), b-1):
        yield tuple(y-x for x, y in zip((0,)+cuts, cuts+(s,)))


def residue(w, j):
    m = 3**j
    r = 0
    for v in reversed(w):
        r = (3*r+1)*pow(2, -v, m) % m
    t = 0
    for v in w:
        t += v
    # Compare against the expanded numerator over 2^t.
    numerator = 0
    for i, v in enumerate(w):
        t -= v
        numerator += 3**i * 2**t
    assert (r*2**sum(w)-numerator) % m == 0
    return r


def phi(j):
    return 2*3**(j-1)


def falling(n, l):
    return prod(range(n-l+1, n+1))


def check_prefixes():
    cases = 0
    for k in range(3, 10):
        for s in range(2*k-1, 2*k+2):
            cuts = Counter()
            distributions = Counter()
            for w in words(k, s):
                x = residue(w, k)
                distributions[x] += 1
                for l in range(1, k):
                    cuts[w[:l]] += 1
            moments = {u: phi(k)**(u-1)*sum(a**u for a in distributions.values())
                       for u in (2, 3, 4)}
            for w, count in cuts.items():
                l, t = len(w), sum(w)
                assert count == comb(s-t-1, k-l-1)
                assert (count*falling(s-1, t)
                        == comb(s-1, k-1)*falling(k-1, l)*falling(s-k, t-l))
                cases += 1
            for l in range(1, k):
                for u, full in moments.items():
                    contributions = sum(comb(t-1, l-1)*comb(s-t-1, k-l-1)**u
                                        for t in range(l, s-k+l+1))
                    assert full >= phi(l)**(u-1)*contributions
    print("prefix counts", cases, "and integer moments 2, 3, 4")


def check_pairs():
    totals = [0, 0, 0]
    for b in range(4, 10):
        s = 2*b
        counts = Counter()
        grouped = Counter()
        for w in words(b, s):
            x = residue(w, b)
            counts[x] += 1
            for l in range(1, b-1):
                if 2*sum(w[:l]) <= 3*l and w[l] in (1, 3):
                    grouped[w[:l], w[l], x] += 1
        by_output = Counter()
        for (prefix, letter, x), a in grouped.items():
            if letter == 1:
                by_output[x] += a*grouped[prefix, 3, x]
        assert all(2*a <= counts[x]**2 for x, a in by_output.items())
        if b <= 6:
            raw = defaultdict(list)
            for w in words(b, s):
                raw[residue(w, b)].append(w)
            direct = Counter()
            for x, ws in raw.items():
                for w in ws:
                    for z in ws:
                        if w != z:
                            l = next(i for i in range(b) if w[i] != z[i])
                            if (1 <= l <= b-2 and 2*sum(w[:l]) <= 3*l
                                    and (w[l], z[l]) == (1, 3)):
                                direct[x] += 1
            assert +direct == +by_output
        totals[0] += sum(counts.values())
        totals[1] += sum(by_output.values())
        totals[2] += sum(a*a for a in counts.values())
        print("b", b, "selected ordered pairs", sum(by_output.values()),
              "second moment", Fraction(phi(b)*sum(a*a for a in counts.values()),
                                        comb(s-1, b-1)**2))
    print("words, selected and all ordered pairs", *totals)


def check_lifts():
    tests = 0
    for k in range(2, 7):
        m = 3**(k+1)
        counts = Counter(residue(w, k+1) for w in words(k, 2*k))
        for r in range(m):
            if r % 3:
                lifts = [r % (m//3)+a*(m//3) for a in range(3)]
                kernel = [counts[(r - (m//3)*pow(2, -2*k, m)*y) % m] for y in (1, 2)]
                assert sum(kernel) == sum(counts[x] for x in lifts)-counts[r]
                tests += 1
    for j in range(2, 10):
        both = [x for x in range(3**j)
                if (2*x-1) % 9 in (3, 6) and (8*x-1) % 9 in (3, 6)]
        assert both == list(range(2, 3**j, 9))
    print("punctured lift identities", tests, "branch intersection through 3^9")


if __name__ == "__main__":
    assert __debug__
    check_prefixes()
    check_pairs()
    check_lifts()
