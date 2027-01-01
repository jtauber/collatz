"""Finite checks for arithmetic.md. Standard library only, Python 3.10+.

Run with assertions enabled. No files are read or written. The finite covers
and gaps support Theorem 3. The other tests are examples and regression checks.
"""
from bisect import bisect_left
from fractions import Fraction as F
from math import gcd
from itertools import combinations, product
from collections import defaultdict


def odd_step(x, d):
    z = 3*x+d
    # Deliberately count divisions one by one in the forward verifier.
    e = 0
    while not z % 2:
        e += 1
        z //= 2
    assert e > 0
    return z, e


def trace(x, d, cap):
    k = s = 0
    seen = {}
    while x <= cap:
        if x in seen:
            return None
        seen[x] = k, s
        x, e = odd_step(x, d)
        k += 1
        s += e
    return (x, k, s), seen


def examples():
    for x, v, k, s in [(427491, 4, 28, 44), (284819, 6, 29, 45)]:
        label, vertices = trace(x, 7, 524288)
        assert 262144 < x <= 524288 and odd_step(x, 7)[1] == v
        assert x % 7 == (1 if v == 4 else 3)
        assert vertices[11273] == (k-25, s-34)
        assert label == (556949, k, s)
        print("example", x, "at 11273", vertices[11273], "exit", label)
    for d, order in [(7, 3), (23, 11)]:
        H = {pow(2, i, d) for i in range(order)}
        assert len(H) == order and pow(2, order, d) == 1
        if d == 7:
            assert 3 not in H and 3**2 % d == 2
        else:
            assert H == {i*i % d for i in range(1, d)}
            assert pow(2, 8, d) == 3 and 5 not in H
        print("d =", d, "powers of 2 =", sorted(H))


def grid(P, R, n):
    vals = [F(1)]
    for _ in range(n-1):
        x = vals[-1]*R
        while x < 1:
            x *= P
        while x >= P:
            x /= P
        vals.append(x)
    vals.sort()
    vals.append(F(P))
    assert len(set(vals)) == n+1
    return max(b/a for a, b in zip(vals, vals[1:]))


def sharp_depth(d):
    """Theorem 3. Use exact fractions. A long rotation can be expensive."""
    if d < 1 or gcd(d, 6) != 1:
        raise ValueError("d must be positive and coprime to six")
    powers = {1 % d: 0}
    while pow(2, len(powers), d) not in powers:
        powers[pow(2, len(powers), d)] = len(powers)
    P = 2**len(powers)
    h = next(i for i in range(1, d+1) if pow(3, i, d) in powers)
    R = F(2**powers[pow(3, h, d)], 3**h)
    # Insert phases, maintaining the count of gaps strictly above 4/3.
    x = F(1)
    vals, bad = [x, F(P)], 1
    while bad:
        x *= R
        while x < 1:
            x *= P
        while x >= P:
            x /= P
        i = bisect_left(vals, x)
        a, b = vals[i-1:i+1]
        assert a < x < b
        bad += (3*x > 4*a) + (3*b > 4*x) - (3*b > 4*a)
        vals.insert(i, x)
    return 2+h*(len(vals)-1)


def depth_checks():
    # Compute h and N afresh, then make an explicit obstruction at K-1.
    for d, K in zip((1, 5, 7, 11, 13, 17, 19, 23), (5, 19, 24, 41, 141, 52, 136, 333)):
        powers = {1 % d: 0}
        while pow(2, len(powers), d) not in powers:
            powers[pow(2, len(powers), d)] = len(powers)
        P = 2**len(powers)
        h = next(i for i in range(1, d+1) if pow(3, i, d) in powers)
        R = F(2**powers[pow(3, h, d)], 3**h)
        assert sharp_depth(d) == K
        N = (K-2)//h
        assert h*N+2 == K and grid(P, R, N-1) > F(4, 3) >= grid(P, R, N)
        # Scales at depths 2+h,...,2+(N-1)h when r = 9 mod d.
        vals = []
        for j in range(1, N):
            x = R**j
            while x < 1:
                x *= P
            while x >= P:
                x /= P
            vals.append(x/9)
        vals.sort()
        vals.append(P*vals[0])
        lo, hi = max(zip(vals, vals[1:]), key=lambda pair: pair[1]/pair[0])
        assert 4*lo < 3*hi
        T = (4*lo/3+hi)/2
        while T < 2**1024:
            T *= P
        base = 9+d*2**(K+40)
        for i in range(18):
            r = base+i*d
            if r % 2 == 0 or r % 3 == 0:
                continue
            Y = r*T.numerator//T.denominator
            excluded = True
            for k in range(2, K):
                # W/Y in (3/4, 1/(1-error)] forces one of these two s.
                err = F(d*3**k, r << k)
                assert err < F(1, 10)
                top = (Y*3**k//r).bit_length()-1
                for s in (top, top+1):
                    if (3**k-(r << s)) % d:
                        continue
                    w = F(r << s, Y*3**k)
                    if 4*w > 3 and w*(1-err) <= 1:
                        assert k == 2
                        if ((r << s)-19*d) % 9 == 0:
                            excluded = False
            if excluded:
                break
        assert excluded
        print("sharp depth", d, "h,N,K =", h, N, K, "lower witness index", i)


def touching_case():
    # d=1, r=1. The chosen scales at k=3 and k=4 are in ratio 3:4.
    # Place Y just below the higher one. The lower scale cannot clear
    # the second lower endpoint once its positive correction is applied.
    b = 128
    Y = (1 << (b+2))//81
    assert 0 < (1 << (b+2))-81*Y < 81
    # The smaller predicted second start exceeds Y/2 by less than one.
    # Its correction is at least (27+9*64)/81, even before later terms.
    assert 0 < F(2**(b+1), 81)-F(Y, 2) < 1 < F(27+9*64, 81)
    for a, s, v in [(4, b+2, 4), (5, b+3, 6)]:
        earlier = [0]+[v+2*i for i in range(a-2)]
        for last in range(earlier[-1]+2, s):
            dates = earlier+[last, s]
            c = sum(3**(a-1-j)*2**u for j, u in enumerate(dates[:-1]))
            x, rem = divmod(2**s-c, 3**a)
            if rem or not (Y < x*2 <= 2*Y):
                continue
            z = x
            for j in range(a):
                assert 1 < z <= Y
                z, e = odd_step(z, 1)
                assert dates[j+1]-dates[j] == e
            assert z == 1
            break
        else:
            raise AssertionError("no touching-case lift")
    print("d = 1 touching case: upper scale realised")


def gap_checks():
    for d, P, R, n, before, after, cap, a in (
        (7, 8, F(2, 9), 11, F(3**6, 2**9), F(2**13, 3**8), 73, 25),
        (23, 2048, F(256, 3), 331, F(2**487, 3**307), F(2**506, 3**319), 512, 334)
    ):
        assert grid(P, R, n-1) == before > F(4, 3)
        assert grid(P, R, n) == after < F(4, 3)
        assert 3**a << cap >= 1 << (3*a+37)
        lower = (1-F(23, 2560))*2/(3*after)
        assert lower > F(1, 2)
        print("gap checks", d, "N =", n, "both exact ratios OK, 2*x2 > Y")


def block_table(h, length):
    m = 3**(h+1)
    table = {}
    count = 0
    for dates in combinations(range(length), h):
        count += 1
        c = sum(3**(h-1-i)*2**u for i, u in enumerate(dates))
        for e in [1, 2]:
            table[(c+3**h*e) % m] = dates
    assert set(table) == {x for x in range(m) if x % 3}
    print("block", h, "date sets", count, "units", len(table), "mod", m)
    return table


def partition(a, v):
    blocks = []
    pos = v+19
    large, small = divmod(a-3, 4)
    for h in [4]*large + [1]*small:
        length = 12 if h == 4 else 4
        blocks.append((h, pos, length))
        pos += length
    return blocks


def envelope():
    for a in range(3, 335):
        for v in (4, 6):
            slots = [(0, 0), (v, v), (v+1, v+18)]
            for h, pos, length in partition(a, v):
                slots.extend((pos+i, pos+length-h+i) for i in range(h))
            assert len(slots) == a
            for j, (lo, hi) in enumerate(slots):
                assert 2**lo >= 3**j and hi <= 3*j+27
            assert {(9+3*2**v+2**e) % 27 for e in range(v+1, v+19)} == {
                i for i in range(27) if i % 3}
    print("envelopes all depths 3..334, v = 4,6, base units 18/18")


def plan(d, A, r, Y):
    """Select the greatest allowed first scale using only integer tests."""
    period, depth = (3, 24) if d == 7 else (11, 333)
    best = None
    target = r*pow(A, -1, d) % d
    for k in range(3, depth+1):
        three = 3**k
        bmax = (Y*three//r).bit_length()-1
        for b in range(bmax, bmax-period, -1):
            if (pow(2, b, d)*target-three) % d == 0:
                if best is None or (1 << b)*3**best[0] > (1 << best[1])*three:
                    best = (k, b)
                break
    assert best is not None
    k, b = best
    assert 3*Y*3**k < r << (b+2) <= 4*Y*3**k
    return best


def realise(d, A, r, Y, a, b, v, tables):
    assert b >= 3*a+36
    num = (r << b)-3**a*A
    assert num % d == 0
    rest = (num//d) % 3**a
    tail = []
    for h, pos, _ in reversed(partition(a, v)):
        m = 3**(h+1)
        key = rest*pow(2, -pos, m) % m
        dates = [pos+u for u in tables[h][key]]
        c = sum(3**(h-1-i)*2**u for i, u in enumerate(dates))
        rest, rem = divmod(rest-c, 3**h)
        assert rem == 0 and rest % 3
        tail = dates+tail
    u2 = next(u for u in range(v+1, v+19) if (9+3*2**v+2**u-rest) % 27 == 0)
    dates = [0, v, u2]+tail+[b]
    # Invert one step at a time, then take the actual forward orbit.
    x = r
    for j in reversed(range(a)):
        x, rem = divmod((x << (dates[j+1]-dates[j]))-d, 3)
        assert not rem and x % 2
    assert x % d == A and Y < 2*x <= 2*Y
    z = x
    for j in range(a):
        assert r < z <= Y
        z, e = odd_step(z, d)
        assert dates[j+1]-dates[j] == e
    assert z == r
    return x


def entrances(tables):
    # Both sides of the stated depth bounds and both cosets at 23.
    for d, A, B, cap in [(7, 1, 3, 73), (23, 1, 16, 512), (23, 5, 11, 512)]:
        assert (3*B-2*A) % d == 0
        count = 0
        depths = set()
        allowed = {A*pow(2, i, d)*pow(3, j, d) % d for i in range(d) for j in range(d)}
        covered = set()
        for r in range(1, 6*d, 2):
            if r % 3 == 0 or r % d not in allowed:
                continue
            covered.add(r % d)
            for Y in [r << cap, (r << cap)+1, (r << (cap+7))-1]:
                a, b = plan(d, A, r, Y)
                depths.add(a)
                realise(d, A, r, Y, a, b, 4, tables)
                realise(d, B, r, Y, a+1, b+1, 6, tables)
                count += 1
        assert covered == allowed
        # Put Y just above the desired scale to exercise every depth,
        # including the worst admissible one. Solve for a suitable target.
        last = 24 if d == 7 else 333
        for a in range(3, last+1):
            b = (3**a).bit_length()+cap
            residue = pow(3, a, d)*A*pow(2, -b, d) % d
            r = next(q for q in range(residue, residue+6*d, d) if q % 2 and q % 3)
            Y = ((r << b)+3**a-1)//3**a
            assert Y >= r << cap and plan(d, A, r, Y) == (a, b)
            realise(d, A, r, Y, a, b, 4, tables)
            realise(d, B, r, Y, a+1, b+1, 6, tables)
            count += 1
            depths.add(a)
        assert depths == set(range(3, last+1))
        print("entrances", d, (A, B), "pairs checked", count, "target classes", len(covered))


def mixed_moduli():
    """Check the CRT construction in section 1.3, including 3 | ord_M(2).

    Work modulo the two factors, so even the long final gaps do not
    require materialising integers containing millions of binary digits.
    """
    for M, h in [(1, 2), (5, 0), (7, 1), (13, 1), (19, 2), (25, 1)]:
        D = next(j for j in range(1, M+1) if pow(2, j, M) == 1 % M)
        t = 1
        while D % (3**t) == 0:
            t += 1
        k = M+t+2
        Q = 3**(k+h)
        period = 2*(Q//3)
        dates = [0, 4]+[4+3*j for j in range(1, k-2)]
        base = sum(3**(k-1-j)*2**u for j, u in enumerate(dates))
        options = {0: 0}
        for j in range(2, M+1):
            weight = 3**(k-1-j)*2**dates[j]
            options.update({(a+weight) % M: b+weight for a, b in options.items()})
        assert len(options) == M
        for z in [1, 2, 5, 11, Q-2]:
            for y in range(M):
                e = next(n for n in (0, 1) if (2**n+base-z) % 3 == 0)
                for j in range(1, k+h):
                    e = next(u for u in (e+i*2*3**(j-1) for i in range(3))
                             if (pow(2, u, 3**(j+1))+base-z) % 3**(j+1) == 0)
                delta = options[(y-base-pow(2, e, M)) % M]
                f = e % (2*3**(t-1))
                for j in range(t, k+h):
                    f = next(u for u in (f+i*2*3**(j-1) for i in range(3))
                             if (pow(2, u, 3**(j+1))+base+delta-z) % 3**(j+1) == 0)
                last = next(f+i*period for i in range(D) if (f+i*period-e) % D == 0)
                if last <= dates[-1]+2:
                    last += period*D
                assert (pow(2, last, Q*M)+base+delta-z) % Q == 0
                assert (pow(2, last, M)+base+delta-y) % M == 0
        print("CRT M,h =", M, h, "ord =", D, "tests", 5*M)



def tuple_weights(d, A, B, cap, first, second):
    # For every matching label compare all pairs with minima in the two lists.
    sides = [defaultdict(list), defaultdict(list)]
    for x in range(1, cap+1, 2):
        residue = x % d
        if residue not in (A, B):
            continue
        i = int(residue == B)
        if odd_step(x, d)[1] != (first, second)[i]:
            continue
        result = trace(x, d, cap)
        if result is None:
            continue
        (y, k, s), _ = result
        sides[i][y, k-i, s-i].append(x)
    fast, brute = {}, {}
    for key in sides[0].keys() & sides[1].keys():
        y = key[0]
        a, b = sides[0][key], sides[1][key]
        fast[y] = max(fast.get(y, 0), F(1, max(min(a), min(b))))
        for x, z in product(a, b):
            brute[y] = max(brute.get(y, 0), F(1, max(x, z)))
    assert fast == brute
    return sorted(fast.values(), reverse=True)


def check_caps():
    for d, A, B, Y in [(7, 1, 3, 4096), (23, 1, 16, 8192), (23, 5, 11, 8192)]:
        w, v = [tuple_weights(d, A, B, cap, 1, 2) for cap in (Y, 2*Y)]
        split = [x/2 for x in w for _ in range(2)]
        size = max(len(v), len(split))
        distance = sum(abs(x-y) for x, y in zip(v+[0]*(size-len(v)), split+[0]*(size-len(split))))
        levels = sorted(set([0]+v+split))
        area = sum((b-a)*abs(sum(x > a for x in v)-sum(x > a for x in split))
                   for a, b in zip(levels, levels[1:]))
        assert distance == area
        print("two caps", d, (A, B), Y, "exits", len(w), len(v), "distance", distance)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    examples()
    depth_checks()
    touching_case()
    gap_checks()
    tables = {1: block_table(1, 4), 4: block_table(4, 12)}
    envelope()
    entrances(tables)
    mixed_moduli()
    check_caps()
    print("All checks passed.")
