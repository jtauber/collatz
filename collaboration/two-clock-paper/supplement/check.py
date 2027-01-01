"""Finite checks for first landings and exit labels. Use Python >=3.10, assertions on."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd


def centered(x, m):
    return (x + m // 2) % m - m // 2


def step(x, d):
    y = 3*x+d
    v = (y & -y).bit_length()-1
    assert v > 0
    return y >> v, v


def words(n, total):
    for cuts in combinations(range(1, total), n-1):
        times = (0,) + cuts + (total,)
        yield tuple(b-a for a, b in zip(times, times[1:]))


def numerator(word):
    # Forward order. Endpoint = (3^n x + d*c) / 2^s.
    c, s = 0, 0
    for v in word:
        c = 3*c + (1 << s)
        s += v
    return c


def state_counts():
    cases = points = 0
    for d, m, h, n, lower in [(1, 5, 2, 4, 0), (5, 5, 1, 3, 104),
                               (7, 11, 0, 4, 2**31+71), (23, 1, 2, 3, 46)]:
        upper = lower+4097
        D = d*m*3**h
        period = D*3**n
        direct = Counter()
        for x in range(lower+1+lower%2, upper+1, 2):
            z, u = x, 0
            for _ in range(n):
                z, e = step(z, d)
                u += e
            if u <= 3*n:
                direct[x%D, u, z] += 1
        inverse = Counter()
        for u in range(n, 3*n+1):
            for word in words(n, u):
                c = numerator(word)
                left = (3**n*lower+d*c) >> u
                right = (3**n*upper+d*c) >> u
                for a in range(D):
                    z0 = ((3**n*a+d*c)*pow(2, -u, period)) % period
                    if z0 % 2 == 0:
                        z0 += period
                    first = left+1+(z0-left-1) % (2*period)
                    for z in range(first, right+1, 2*period):
                        w = z
                        for v in word[::-1]:
                            p = (w << v)-d
                            assert p % 3 == 0
                            w = p // 3
                        assert lower < w <= upper and w%D == a and w%2
                        inverse[a, u, z] += 1
            cases += 1
        assert direct == inverse
        points += sum(direct.values())
    print('endpoint identities: clock slices', cases, 'starts', points)


def projections():
    # Per-slice check of the actual residue permutations in (6).
    count = 0
    for n, d, m, h in [(3, 5, 5, 1), (4, 1, 7, 2), (4, 7, 1, 2)]:
        q = m*3**h
        W = q*3**n
        for s in range(n, 3*n+1):
            cs = [numerator(w) for w in words(n, s)]
            assert len(set(cs)) == len(cs)
            inv = pow(2, -s, W)
            beta = Counter(c*inv % W for c in cs)
            coarse = Counter(c*inv % (3**n) for c in cs)
            complete = Counter(((3**n*(2+d*j)+d*c)*pow(2, -s, d*W)) % (d*W)
                               for c in cs for j in range(q))
            for u in range(W):
                z = (3**n*2*pow(2, -s, d*W)+d*u) % (d*W)
                assert complete[z] == coarse[u % (3**n)]
            if 2**s >= W:
                assert W*sum(k*k for k in beta.values()) <= (2**s)*len(cs)+2*sum(cs)
            count += 1
    print('lift and collision identities: clock slices', count)


def swaps():
    checks = codes = 0
    for m in (5, 7, 11, 25, 35, 101, 125):
        for bits in product((0, 1), repeat=9):
            p = (1,)+bits
            ones = tuple(i for i, bit in enumerate(p) if bit)+(len(p),)
            word = tuple(b-a for a, b in zip(ones, ones[1:]))
            C = sum((2**i)*pow(3, -sum(p[:i])-1, m) for i in ones[:-1]) % m
            assert C == numerator(word)*pow(3, -len(word), m) % m
            for i in range(1, len(p)-1, 2):
                if p[i:i+2] != (1, 0):
                    continue
                new = p[:i]+(0, 1)+p[i+2:]
                Cp = sum(2**j*pow(3, -sum(new[:j])-1, m)
                         for j, bit in enumerate(new) if bit) % m
                assert (Cp-C-2**i*pow(3, -sum(p[:i])-1, m)) % m == 0
                checks += 1
        b = 1
        while 4**b < m:
            b += 1
        for totals in product((0, 1, 2), repeat=b):
            seen = set()
            for r in range(1, m):
                z = centered(r, m)
                code = []
                hits = 0
                for a in totals:
                    hits += (16*abs(z) >= m)
                    nxt = centered(4*z*pow(3, -a, m), m)
                    code.append((4*z-3**a*nxt)//m)
                    z = nxt
                assert hits > 0 and sum(v != 0 for v in code) <= 2*hits+1
                assert tuple(code) not in seen
                seen.add(tuple(code))
                codes += 1
    print('swaps', checks, 'distinct block codes within fixed totals', codes)


def triangles():
    # epsilon = 1/256. Include nonprimitive frequencies on the second factor.
    black = overhang = 0
    for Q in (8, 13, 22):
        for m in (1, 5, 35, 101, 1009, 65537):
            for xi in (1, 2, 5, 17, 103, 277, 10*m, 3**Q*m-1):
                J = Q//2
                def den(j):
                    return 3**(Q-2*j+2)*m
                def num(j, y):
                    return centered(xi*pow(2, 1-y, den(j)), den(j))
                corners = set()
                original = set()
                for j in range(1, J+1):
                    for y in range(-48, 65):
                        v = num(j, y)
                        if 256*abs(v) > den(j):
                            continue
                        assert v != 0 and v%3
                        b = y
                        while v % 2 == 0:
                            v //= 2
                            b += 1
                        a = next(i for i in range(1, j+1) if num(i, b) == v)
                        corners.add((a, b, v))
                        original.add((j, y))
                extended = {}
                for a, b, v in corners:
                    j = a
                    while 256*abs(v)*9**(j-a) <= den(a):
                        y = b
                        while 256*abs(v)*9**(j-a)*2**(b-y) <= den(a):
                            assert (j, y) not in extended
                            extended[j, y] = (a, b, v)
                            if j <= J:
                                assert num(j, y) == v*2**(b-y)
                            else:
                                overhang += 1
                            y -= 1
                        j += 1
                assert original == {(j, y) for j, y in extended if j <= J and -48 <= y <= 64}
                for (j, y), c in extended.items():
                    assert extended[min(J, j), y] == c
                    for dj, dy in ((1, 0), (0, 1), (1, 1), (1, -1), (2, 0)):
                        assert extended.get((j+dj, y+dy), c) == c
                black += len(original)
    assert overhang
    print('black points', black, 'additional points in completed triangles', overhang)


def landing_cells():
    Y = 2**23
    counts = defaultdict(Counter)
    samples = Counter()
    for v, residue in ((4, 5), (6, 21)):
        for x in range(Y//2+residue, Y, 2**(v+1)):
            y, s = step(x, 1)
            assert s == v
            k = 1
            while 1 < y <= 3*Y//8 and k < 240:
                y, e = step(y, 1)
                s += e
                k += 1
            if y == 1:
                counts[k, s][v, x % 135] += 1
                samples[v] += 1
    print('landing at 1, Y', Y, 'intermediate cap', 3*Y//8, 'k <= 240')
    print('  starts with v=4,6', samples[4], samples[6])
    for modulus in (5, 9, 15, 27, 45, 135):
        good = []
        for (k, s), row in counts.items():
            mins = []
            for v in (4, 6):
                bins = [0]*modulus
                for (w, c), f in row.items():
                    if v == w:
                        bins[c % modulus] += f
                mins.append(min(bins))
            if min(mins):
                good.append((min(mins), k, s, *mins))
        print('  modulus', modulus, 'common cells', len(good))
        if good:
            _, k, s, left, right = max(good)
            print('    best k,s', k, s, 'minimum counts', left, right)
        if modulus <= 15:
            assert good


def inverse_cell(Y, d, k, s):
    # Recover the exact starts by inverting from 1, without testing forward words.
    active = [(1, 0)]
    peak = 3*Y//8
    for j in range(1, k):
        frontier = []
        for y, used in active:
            if y % 3 == 0:
                continue
            e = 1 if (2*y-d) % 3 == 0 else 2
            while used+e+(k-1-j)+4 <= s and (y << e) <= 3*peak+d:
                p = (y << e)-d
                assert p % 3 == 0
                x = p//3
                if x > 1:
                    frontier.append((x, used+e))
                e += 2
        active = frontier
    found = set()
    for y, used in active:
        v = s-used
        if v not in (4, 6):
            continue
        p = (y << v)-d
        if p%3 == 0 and Y//2 < p//3 <= Y:
            found.add((p//3, v))
    return found


def independent_cells():
    for power, d, k, s, q in [(23, 1, 36, 80, 135), (21, 7, 35, 77, 9),
                                (21, 23, 29, 67, 9), (21, 5, 21, 54, 9)]:
        Y = 2**power
        from_target = inverse_cell(Y, d, k, s)
        direct = set()
        for v in (4, 6):
            mod = 2**(v+1)
            a = ((2**v-d)*pow(3, -1, mod)) % mod
            for x in range(Y//2+a, Y, mod):
                y, u = x, 0
                for j in range(1, k+1):
                    y, e = step(y, d)
                    u += e
                    if y == 1 or y > 3*Y//8 or u > s:
                        break
                if j == k and y == 1 and u == s:
                    direct.add((x, v))
        assert direct == from_target
        A = (pow(2, s, d)*pow(3, -k, d)) % d
        assert all(x%d == A for x, _ in direct)
        bins = Counter((v, x%q) for x, v in direct)
        minima = [min(bins[v, j] for j in range(q)) for v in (4, 6)]
        assert min(minima) > 0
        print('  d, Y, k, s, A, q', d, Y, k, s, A, q, 'starts', len(direct),
              'v=4,6 minima', *minima)
        if d == 7:
            examples = [min(x for x, w in direct if w == v and x%q == 0) for v in (4, 6)]
            print('    smallest with x = 0 mod', q, *examples)


def lattice():
    # Rectangle |p| <= N, |q-alpha*p| <= 1/4. Use only integer comparisons.
    N = 15000
    moduli = (1, 5, 7, 23, 35)
    groups = {}
    counts = Counter({d: 1 for d in moduli})
    for d in moduli:
        orbit = {1 % d}
        while True:
            new = {(a*c) % d for a in orbit for c in (2, 3)}
            if new <= orbit:
                break
            orbit |= new
        groups[d] = len(orbit)
    power = 1
    for p in range(1, N+1):
        power *= 81
        bits = power.bit_length()-1
        for q in (bits//4, bits//4+1):
            if (1 << (4*q-1)) <= power <= (1 << (4*q+1)):
                for d in moduli:
                    if pow(3, p, d) == pow(2, q, d):
                        counts[d] += 2
    for d in moduli:
        print('  lattice d, index, exact count, area/index', d, groups[d], counts[d],
              f'{N}/{groups[d]}')
        assert abs(groups[d]*counts[d]-N) < N//10


def shifts():
    # Two independent reconstructions of the offset along the path.
    # Retain short examples where the shift is small in the real coordinate.
    from fractions import Fraction
    Y = 2**16
    for d in (1, 5, 7, 23):
        rows = defaultdict(list)
        count = joined = matched = shifted = 0
        for v in (4, 6):
            mod = 2**(v+1)
            r = ((mod//2-d)*pow(3, -1, mod)) % mod
            for x in range(Y//2+r, Y, mod):
                y, s, w = x, 0, Fraction(1)
                seen = set()
                path = {}
                while y not in seen and 1 < y <= Y and len(seen) < 160:
                    seen.add(y)
                    path[y] = len(seen)-1, s
                    w *= Fraction(3*y+d, 3*y)
                    y, e = step(y, d)
                    s += e
                if y != 1:
                    continue
                k = len(seen)
                path[1] = k, s
                assert w*x*3**k == 2**s
                rows[x%d, v].append((k, s, x, w, path))
                count += 1
        for a in range(d):
            left = rows[a, 4]
            right = rows[a, 6]
            right_counts = Counter((k, s) for k, s, *_ in right)
            matched += sum(right_counts[k, s] for k, s, *_ in left)
            for k, s, x, w, path in left:
                for l, u, z, v, trail in right:
                    p, q = l-k, u-s
                    assert pow(3, p, d) == pow(2, q, d)
                    if abs(p) > 20:
                        continue
                    ratio = Fraction(2)**q / Fraction(3)**p
                    if not Fraction(3, 4) <= ratio <= Fraction(4, 3):
                        continue
                    assert v*z == w*x*ratio
                    a1 = next(y for y in path if y in trail)
                    i, b = path[a1]
                    j, c = trail[a1]
                    assert (j-i, c-b) == (p, q)
                    if (p, q) == (0, 0):
                        joined += 1
                    else:
                        shifted += 1
        assert matched == joined
        print('  d, landings, exact matches, nearby unequal shifts', d, count, joined, shifted)


def paired_prefixes():
    cases = 0
    for d in (1, 5, 7, 23, 35):
        for j in (1, 17, 103, 8193, 91731):
            for x, word in ((8037*d+8192*j, (4, 1, 7)), (7957*d+8192*j, (6, 5, 1))):
                assert x%d == (8192*j)%d
                for expected in word:
                    x, e = step(x, d)
                    assert e == expected
                assert x == 53*d+54*j
                cases += 1
    print('paired prefixes', cases)


def exits():
    cases = cuts = 0
    for d in (1, 5, 7, 23):
        for Y in (70, 127, 3076):
            cache = {}
            for x in range(Y//2+1+(Y//2)%2, Y+1, 2):
                if gcd(x, d) != 1:
                    continue
                orbit, seen = [], set()
                y, u = x, 0
                while y <= Y and y not in seen:
                    seen.add(y)
                    orbit.append((y, u))
                    y, e = step(y, d)
                    u += e
                if y <= Y:
                    continue
                k = len(orbit)
                assert (3**k*x-2**u*y) % d == 0
                cases += 1
                for t, (z, f) in enumerate(orbit+[(y, u)]):
                    assert cache.setdefault((y, k, u, z), (t, f)) == (t, f)
                    cuts += 1
    print('finite exit labels: starts', cases, 'unique-cut checks', cuts)


if __name__ == '__main__':
    assert __debug__
    state_counts()
    projections()
    swaps()
    triangles()
    exits()
    landing_cells()
    independent_cells()
    paired_prefixes()
    lattice()
    shifts()
    print('PASS')

