"""Small exact checks for cut.md. Standard library only."""
from collections import Counter
from functools import cache


def step(x):
    v = 3*x+1
    d = (v & -v).bit_length()-1
    return v >> d, d


def trace(x, n):
    path = [(x, 0)]
    p = 0
    for _ in range(n):
        x, h = step(x)
        p += h
        path.append((x, p))
    return path


@cache
def coefficient(n, y, s):
    if s < n or n == 0:
        return int(s == n == 0)
    total = 0
    for e in range(1, s-n+2):
        z, r = divmod((y << e)-1, 3)
        if not r:
            total += coefficient(n-1, z % (3**(n-1)), s-e)
    return total


def predecessors(k, y, cap):
    # Work with actual positive lifts, not residue representatives.
    if k == 0:
        yield y, 0
        return
    for d in range(1, cap-k+2):
        z, r = divmod((y << d)-1, 3)
        if r == 0:
            for a, s in predecessors(k-1, z, cap-d):
                yield a, s+d


def check():
    levels, depth = 9, 12
    actual = Counter()
    seen = Counter()
    for x in range(1, 1 << levels, 2):
        path = trace(x, depth+1)
        for m in range(1, levels+1):
            if x >= 1 << m:
                continue
            for n in range(depth+1):
                y, s = path[n]
                v, w = path[n+1]
                if (y << s) < (3**n << m) and (v << w) >= (3**(n+1) << m):
                    seen[m] += 1
                    for b, (z, p) in enumerate(path[:n+1]):
                        actual[m, n, s-m, b, z, p] += 1
                    break
            else:
                y, s = path[-1]
                assert (y << s) < (3**(depth+1) << m)
    inverse = Counter()
    cuts = 0
    for n in range(depth+1):
        for j in range(1, (3**n).bit_length()):
            y, r = divmod(3**n, 1 << j)
            if y % 2 == 0 or 3*r > 1 << j:
                continue
            for m in range(1, levels+1):
                s = m+j
                target = coefficient(n, y, s)
                for b in range(n+1):
                    k = n-b
                    total = 0
                    visited = set()
                    for z, q in predecessors(k, y, s-b):
                        assert z not in visited
                        visited.add(z)
                        p = s-q
                        mult = coefficient(b, z % (3**b), p)
                        if mult:
                            assert ((z+1)*3**k-2**k) << p < (3**n << m)
                            assert trace(z, k)[-1] == (y, q)
                            if b >= m:
                                assert z < 3**b
                            inverse[m, n, j, b, z, p] += mult
                            total += mult
                    assert total == target
                    cuts += 1
    assert inverse == actual
    print('depth', depth, 'levels', levels, 'cuts including zeros', cuts)
    print('positive middle states', len(actual), 'with multiplicity', sum(actual.values()))
    print('level, crossed, unfilled')
    for m in range(1, levels+1):
        print(m, seen[m], (1 << (m-1))-seen[m])
    for a in (1, 5, 11):
        y, p = trace(a, 4)[-1]
        print('level 4, cut 4, start', a, 'endpoint', y, 'halvings', p,
              'crosses on next step', (y << p) < (3**4 << 4) <= ((3*y+1) << p)//3)


if __name__ == '__main__':
    check()
