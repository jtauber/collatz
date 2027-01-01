"""Small exact checks for vote-rate.md. All dates use integer comparisons."""
from math import comb, isqrt


def order(x):
    return (x & -x).bit_length() - 1


def step(x):
    z = 3*x+1
    e = order(z)
    return z >> e, e


def clock(m):
    n = 0
    while 4**(n+1) <= 3**(n+1) << m:
        n += 1
    return n


def prefix(x, t):
    count = 0
    for _ in range(t):
        count += x % 2
        x = (3*x+1)//2 if x % 2 else x//2
    return count, x


def trace(x, n):
    assert x % 2
    y, s, seen = [x], [0], {}
    first = None
    while first is None or len(y) <= n:
        k = len(y)-1
        assert k < 500
        seen.setdefault(y[-1], k)
        z, e = step(y[-1])
        y.append(z)
        s.append(s[-1]+e)
        if first is None and z in seen:
            first = k+1
            r = seen[z]
            # One circuit. The rational product telescopes exactly.
            num, den = 1, 1
            for v in y[r:first]:
                num *= 3*v+1
                den *= 3*v
            assert num * 3**(first-r) == den << (s[first]-s[r])
            assert num > den
    return first, y, s


def octave(m):
    n = clock(m)
    yes = simple = misses = maximum = early = pairs = 0
    delay = {}
    for x in range((1 << (m-1))+1, 1 << m, 2):
        f, y, s = trace(x, n)
        g = trace(y[1], 0)[0]
        assert f-1 <= g <= f
        v = x if x % 3 else y[1]
        assert v <= 2*x and v % 3
        win = s[n] <= 2*n
        assert win == (prefix(x, 2*n+1)[0] > n)
        yes += win
        simple += n < f
        if n < f and not win:
            misses += 1
            maximum = max(maximum, y[n])
        for h in (31, 127):
            j = next((k for k in range(n+1) if y[k] <= h), None)
            if j is None:
                early += 1
                assert win and n < f
            else:
                r = trace(y[j], 0)[0]
                assert r <= f
                if n < f and (not win or y[n] <= 31):
                    pairs += 1
                    assert delay.setdefault((h, y[j], y[n]), n-j) == n-j
                    assert n-j < r
    print(m, n, 1 << (m-2), yes, simple, misses, maximum, early, pairs, len(delay))


def sliced(m):
    t = clock(2*m)
    h = 1+isqrt(m*(m-1).bit_length()-1)
    low = (m-h)//2
    size = wins = 0
    for x in range(1, (1 << m)+1):
        q, y = prefix(x, m)
        j = order(y)
        s = 0
        a = y >> j
        for _ in range(clock(m)-q):
            a, e = step(a)
            s += e
        win = s < t-m-j
        assert win == (2*prefix(x, t)[0] > t)
        if q == low:
            size += 1
            wins += win
    assert size == comb(m, low)
    return m, low, size, wins


if __name__ == '__main__':
    print('m n size yes simple simple_misses max_miss_y pre_entry post_small_or_miss distinct_keys')
    for m in range(3, 17):
        octave(m)
    print('All suffix votes checked for m=2..16. Low slice: m q size yes')
    for m in range(2, 17):
        print(*sliced(m))
