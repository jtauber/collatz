"""Small exact checks for marked.md. Python 3, stdlib, assertions enabled."""
from collections import Counter
from itertools import combinations
from math import comb
from fractions import Fraction as F


def words(n, total):
    for cuts in combinations(range(1, total), n-1):
        bounds = (0,) + cuts + (total,)
        yield tuple(b-a for a, b in zip(bounds, bounds[1:]))


def beta(w, q):
    mod = 3**q
    den = 1
    x = 0
    for i, e in enumerate(w):
        den *= 2**e
        x += 3**i * pow(den, -1, mod)
    return x % mod


def zeta(v, n):
    """Intersection counts indexed by subsets of the positions."""
    out = v[:]
    for i in range(n):
        k = 1 << i
        for a in range(1 << n):
            if a & k == 0:
                out[a] += out[a | k]
    return out


def checks():
    tests = cells = shifts = 0
    for n in range(3, 10):
        total = 2*n
        j = n.bit_length()
        k = n//3
        p = F(1, 2**j)
        raw = {}
        # Small stand-in for a selected block: only the first k letters.
        # Marked positions start after it. Use both natural and extra depth.
        for w in words(n, total):
            if abs(sum(w[:k])-2*k) > 1:
                continue
            mask = sum(1 << i for i, e in enumerate(w[k:]) if e > j)
            y = beta(w, n+1)
            for q in (n, n+1):
                a = y % 3**q
                raw.setdefault((q, a), Counter())[mask] += 1
        d = n-k
        # Exact projection when a large letter occurs beyond the observed trits.
        for r in range(1, min(3, d)+1):
            t = total-r*j
            if t < n:
                continue
            ref = Counter(beta(w, k) for w in words(n, t) if abs(sum(w[:k])-2*k) <= 1)
            for marked in combinations(range(d), r):
                mask = sum(1 << i for i in marked)
                for q in (n, n+1):
                    by_shift = Counter()
                    for w in words(n, t):
                        if abs(sum(w[:k])-2*k) > 1:
                            continue
                        x = list(w)
                        for i in marked:
                            x[k+i] += j
                        by_shift[beta(x, q)] += 1
                    direct = Counter({a: sum(v for b, v in sizes.items() if b & mask == mask)
                                      for (depth, a), sizes in raw.items() if depth == q})
                    assert +direct == by_shift
                    short = Counter()
                    for y, count in by_shift.items():
                        short[y % 3**k] += count
                    assert short == ref
                    shifts += 1
        # Inclusion-exclusion for every pattern with <=2 marks. Integer
        # comparisons are on one common denominator. Also check the sum bound.
        masks = range(1 << d)
        sizes = [bin(a).count('1') for a in masks]
        base = [p.numerator**s * (p.denominator-p.numerator)**(d-s) for s in sizes]
        base_int = zeta(base, d)
        lists = {a: [b for b in masks if b & a == a] for a in masks if sizes[a] <= 2}
        denom = p.denominator**d
        for counts in raw.values():
            cells += 1
            v = [counts[a] for a in masks]
            joint = zeta(v, d)
            for a, supersets in lists.items():
                m = sizes[a]
                vals = [0]*(d-m+1)
                for b in supersets:
                    vals[sizes[b]-m] += joint[b]
                partial = 0
                for l, value in enumerate(vals):
                    partial += (-1)**l * value
                    assert 0 <= (partial-v[a])*(-1)**l <= (vals[l+1] if l+1 < len(vals) else 0)
                    tests += 1
            for m in range(3):
                left = sum(abs(v[a]*denom-base[a]*joint[0]) for a in masks if sizes[a] == m)
                E = [sum(abs(joint[a]*denom-base_int[a]*joint[0]) for a in masks if sizes[a] == j)
                     for j in range(d+1)]
                right = sum(comb(j, m)*E[j] for j in range(m, d+1))
                assert left <= right
    print('marked shift and projection comparisons:', shifts)
    print('nonempty exact-clock cells at depths n,n+1:', cells)
    print('pointwise alternating remainder comparisons:', tests)


def mixed():
    # Middle word at a fixed clock, with fixed outside words. Check the
    # marked-interval affine map and each lift size, including a mixed modulus.
    fibers = lands = 0
    for b in (0, 1, 2):
        before = (3, 1)[:b]
        for t in (2, 3):
            after = (2,)
            for k in (0, 1):
                q = b+t+len(after)+k
                for m in (1, 5, 7):
                    W = 3**q*m
                    def off(w):
                        return sum(3**i*pow(2, -sum(w[:i+1]), W) for i in range(len(w))) % W
                    for u in (t+1, 2*t+1):
                        def affine(x):
                            return (off(before)+3**b*pow(2,-sum(before),W)*
                                    (x+3**t*pow(2,-u,W)*off(after))) % W
                        for mid in words(t, u):
                            assert affine(off(mid)) == off(before+mid+after)
                        inner = range(W//3**b)
                        assert len({affine(x) for x in inner}) == len(inner)
                        for l in range(b+1,q+1):
                            v = 3**(l-b)
                            for x in range(v):
                                assert {affine(y) for y in range(x,len(inner),v)} == set(
                                    range(affine(x)%3**l,W,3**l))
                                fibers += 1
    # The congruence in the first-landing application. The argument
    # needs exact division by d, even when d and m have a common factor.
    for d, m in ((1, 1), (5, 5), (7, 5), (5, 25)):
        for N in range(1, 5):
            for h in range(3):
                for w in words(N, 2*N):
                    u = sum(w)
                    M = 3**h*m
                    for A in (1, 2, 11):
                        W = d*3**N*M
                        y = sum(3**i * 2**(u-sum(w[:i+1])) for i in range(N))
                        for error in (0, 1):
                            r = ((3**N*A+d*y)*pow(2, -u, W)+d*error) % W
                            T = r-3**N*A*pow(2,-u,W)
                            assert T%d == 0
                            ok = (y-2**u*(T//d)) % (3**N*M) == 0
                            numerator = r*2**u-d*y
                            assert ok == ((numerator-3**N*A) % W == 0) == (error == 0)
                            lands += 1
    print('mixed affine fibers:', fibers, 'landing congruences:', lands)


def scales():
    # Boundaries n=Q_j and n=Q_(j+1)-1, all integer block lengths.
    b = 10**6
    d = 0
    total = 0
    for i in range(2400):
        c = b + b//100
        k = b//4
        for n in (d+k, d+b+c//4-1):
            t = n-d
            assert k <= t < b+c//4 <= 2*b
            assert n < 202*b and 1616*t >= n and t+n//1000 < 2*b
            assert d <= 200*b and n <= 202*b
            total += 1
        d, b = d+b, c
    print('boundary depths satisfying scale bounds:', total)


if __name__ == '__main__':
    checks()
    scales()
    mixed()
