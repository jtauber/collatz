"""Exact controls for fixed-start.md. Python 3.10+, no nonstandard packages."""
from fractions import Fraction as Q
from math import gcd


def odd_step(a):
    t = 3*a+1
    e = (t & -t).bit_length()-1
    return t >> e, e


def rounded(y):
    return Q(1, 4**(y.bit_length()-1))


def groups(n):
    # Literal sets of traces, not a component label from an oracle.
    pieces = []
    for a in range(1, n*n+1, 2):
        s, y = 0, a
        path = {a}
        for _ in range(n):
            y, e = odd_step(y)
            s += e
            path.add(y)
        g = Q(3**n, y << s)
        assert 0 < g <= Q(1, a)
        assert y*y*rounded(y) == (y << s)**2*rounded(y << s)  # (1)
        repeated = len(path) <= n
        lo, endpoint = a, y
        for i in reversed(range(len(pieces))):
            other, b, best, last, dead = pieces[i]
            if path.isdisjoint(other):
                continue
            pieces.pop(i)
            path |= other
            if b < lo:
                lo, endpoint = b, last
            g, repeated = max(g, best), repeated or dead
        pieces.append((path, lo, g, endpoint, repeated))
    live = [(Q(1, a)-g, y) for _, a, g, y, dead in pieces if not dead]
    raw = sum((v for v, _ in live), Q(0))
    jn = sum((v*y*y*rounded(y) for v, y in live), Q(0))
    assert raw <= jn <= 4*raw
    return len(live), raw, jn


def lift(nums, den):
    # Solve (12) along the doubling cycle on the units.  Use one
    # common denominator, with no truncation of the geometric law.
    q = 3*len(nums)
    period = 2*q//3
    scale = 4**period-1
    values = [0]*q
    a = 1
    first = 0
    for _ in range(period):
        first = first*4 + (3*nums[((2*a-1)//3) % len(nums)] if a % 3 == 2 else 0)
        a = 2*a % q
    assert a == 1
    values[1] = first
    seen = set()
    for _ in range(period):
        assert a not in seen
        seen.add(a)
        val = 4*values[a]
        if a % 3 == 2:
            val -= 3*nums[((2*a-1)//3) % len(nums)]*scale
        a = 2*a % q
        if a == 1:
            assert val == first
        values[a] = val
    assert min(values) >= 0 and sum(values) == scale*den
    for y, v in enumerate(nums):
        assert sum(values[y::q//3]) == scale*v
    return values, scale*den


def inverse_direct(nums, den):
    # Compute the geometric series on all exponents in one period.
    q, period = 3*len(nums), 2*len(nums)
    out = [0]*q
    coeff = 3*4**(period-1)
    for d in range(1, period+1):
        inv = pow(2, -d, q)
        for z, val in enumerate(nums):
            out[(3*z+1)*inv % q] += coeff*val
        coeff //= 4
    return out, den*(4**period-1)


def residue_check():
    nums, den = [1], 1
    # Check all dyadic shells up to 2Q. The odd representatives are
    # deliberately indexed by y mod Q, not by their position in this list.
    for n in range(9):
        q = len(nums)
        w = [rounded(y) for y in range(1, 2*q, 2)]
        scaled = 4**((2*q-1).bit_length()-1)
        total = sum(nums[y % q]*int(scaled*v)
                    for y, v in zip(range(1, 2*q, 2), w))
        bn = Q(q*total, den*scaled)
        if n:
            assert 0 <= bn-3*kept <= Q(3, q//3)
            # (13) with the two explicit omitted tails.
            assert -Q(9, 4)*Q(2, q//3) <= bn-pred <= Q(9, 4)*Q(2, q//3)
        lower = Q(q*sum(nums[y % q]*int(scaled*v)
                        for y, v in zip(range(1, 2*q, 2), w)
                        if 3*y+1 < 4 << (y.bit_length()-1)), den*scaled)
        pred = (9*bn+27*lower)/16
        if n <= 6:
            cn = sum(Q(q*nums[y % q], den*y*y) for y in range(1, 2*q, 2))
            assert cn <= bn <= 4*cn
        if n == 8:
            print('n', n, 'B', f'{float(bn):.10f}')
            break
        nxt, d = lift(nums, den)
        if n < 6:
            assert (nxt, d) == inverse_direct(nums, den)
        kept = Q(q*sum(nxt[y % (3*q)]*int(scaled*v)
                       for y, v in zip(range(1, 2*q, 2), w)), d*scaled)
        assert 0 <= kept <= bn
        if n <= 5:
            unrounded_kept = sum(Q(q*nxt[y % (3*q)], d*y*y)
                                 for y in range(1, 2*q, 2))
            bias = sum(q*(3*Q(nxt[y], d)-Q(nums[y % q], den)) *
                       (rounded(y)-Q(1, y*y)) for y in range(1, 2*q, 2))
            assert bias == 3*(kept-unrounded_kept) - (bn-cn)
        print('n', n, 'B', f'{float(bn):.10f}', 'least-lift share',
              f'{float(kept/bn):.10f}')
        nums, den = nxt, d


def sign_check():
    # Exact sums over starts, tails bounded separately. Each term is
    # 9^n / 4^k where k is total halvings + final binary exponent.
    top, duration = 1 << 15, 36
    freq = [{} for _ in range(duration+1)]
    for a in range(1, top, 2):
        y, s = a, 0
        for n in range(duration+1):
            l = y.bit_length()-1
            k = s+l
            pair = freq[n].setdefault(k, [0, 0])
            pair[int(3*y+1 < 4 << l)] += 1
            y, e = odd_step(y)
            s += e
    B, lower = [], []
    for n, row in enumerate(freq):
        B.append(sum(Q(9**n*sum(pair), 4**k) for k, pair in row.items()))
        lower.append(sum(Q(9**n*pair[1], 4**k) for k, pair in row.items()))
    for n in range(duration):
        assert 16*B[n+1] == 9*B[n]+27*lower[n]
    for n in (13, 14, 15, 16, 33):
        # |truncated difference - full difference| <= 4/top.
        # For finite B, subtracting two nonnegative tails adds at most 2/Q.
        err = Q(4, top)+Q(2, 3**n)
        delta = B[n+1]-B[n]
        lo, hi = delta-err, delta+err
        if n in (13, 15):
            assert hi < 0
        else:
            assert lo > 0
        if n == 14:
            assert Q(18, 10000) < lo and hi < Q(21, 10000)
        print('n', n, 'B increment bounds x 10^8 (outward)',
              lo*10**8//1, -((-hi)*10**8//1))
    for a in (27, 31):
        y, s, t = a, 0, 0
        while y != 1 and t < 500:
            if t == 14:
                w = Q(9**t, 4**(s+y.bit_length()-1))
                assert 3*y+1 < 4 << (y.bit_length()-1)
                print('a', a, 'date 14 value', y, 'growth in contribution',
                      f'{float(5*w/4):.10f}')
            y, e = odd_step(y)
            s += e
            t += 1
        assert y == 1 and t > 14
        print('a', a, 'odd steps to 1', t)


def countermodel():
    # Finite truncation of the countermodel. Here c = 1 and c_(end+1)=1.
    first, end = 20, 120
    u, c = {}, {end+1: Q(1)}
    for i in range(end, first-1, -1):
        lower = 1 << ((i*i).bit_length()-1)
        z = 3**i
        target = Q(lower*z, 1 << (z.bit_length()-1))
        v = int(target)
        u[i] = min((x for x in range(v-6, v+7)
                    if lower <= x < 2*lower and gcd(x, 6) == 1),
                   key=lambda x: abs(target-x))
        assert abs(u[i]-target) <= 6
        c[i] = c[i+1]*(1+Q(1, 3*u[i]))**2
    masses = {i: c[i]*u[i]**2/3**i for i in u}
    spare = 1-sum(masses.values())
    assert spare > 0
    def rep(i, n):
        if i >= n:
            return 1+(u[i]-1) % (2*3**n)
        return u[i]+2*(3**n-3**i)

    prev, diss = None, None
    samples = []
    for n in range(first, 61):
        q = 3**n
        table = {2*q-1: spare}
        for i, mass in masses.items():
            y = rep(i, n)
            assert y % 2 and 0 < y < 2*q
            assert (rep(i, n+1)-y) in (0, 2*q, 4*q)
            table[y] = table.get(y, Q(0))+mass
        assert sum(table.values()) == 1
        moment = sum(q*m/y**2 for y, m in table.items())
        if prev is not None:
            err = abs(prev-moment-diss)
            assert prev > moment and err <= Q(100, q)
        diss = sum(q*m*(Q(1, y*y)-Q(9, (3*y+1)**2)) for y, m in table.items())
        prev = moment
        if n >= 40:
            samples.append((moment, sum(q*m*rounded(y) for y, m in table.items())))
    for tag, nums in zip(('unrounded', 'rounded'), zip(*samples)):
        print('finite model 40..60', tag, 'min/max',
              *(f'{float(v):.8f}' for v in (min(nums), max(nums))))


def block_check():
    # Construct every short word independently, then check (15b), even
    # when the last repetition ends part way through a period.
    def affine(word):
        coeff, const = 1, 0
        for i, bit in enumerate(word):
            if bit:
                coeff *= 3
                const = 3*const+(1 << i)
        return coeff, const

    def path(x, length):
        for _ in range(length):
            yield x % 2
            x = (3*x+1)//2 if x % 2 else x//2
        yield x

    words = periods = 0
    for l in range(1, 11):
        for bits in range(1 << l):
            w = tuple((bits >> i) & 1 for i in range(l))
            u, c = affine(w)
            assert c == sum(2**i*3**sum(w[i+1:]) for i in range(l) if w[i])
            suffix = max(Q(3**sum(w[i:]), 2**(l-i)) for i in range(l+1))
            assert c <= l*2**l*suffix
            z = 1+(-c*pow(u, -1, 2**l)-1) % (2**l)
            x = z+2**l
            source, actual = tuple(path(z, l)), tuple(path(x, l))
            assert source[:-1] == w == actual[:-1]
            assert c == 2**l*source[-1]-u*z == 2**l*actual[-1]-u*x
            assert actual[-1]-source[-1] == u
            words += 1
            for p in range(1, l+1):
                if w[p:] != w[:l-p]:
                    continue
                v, offset = affine(w[:p])
                b = 2**p-v
                start = Q(offset, b)
                tail_u, tail_c = affine(w[:l % p])
                end = (tail_u*start+tail_c)/2**(l % p)
                assert (end*b).denominator == 1
                assert 2**l*end-u*start == c
                assert (b*x-offset) % (2**l) == 0
                periods += 1
    print('shortcut words', words, 'word-period pairs', periods)


if __name__ == '__main__':
    for n in (4, 8, 12, 16, 24, 32, 48, 64):
        live, raw, jn = groups(n)
        print('n', n, 'groups', live, 'raw and J',
              *(f'{float(v):.10f}' for v in (raw, jn)))
    residue_check()
    sign_check()
    countermodel()
    block_check()
