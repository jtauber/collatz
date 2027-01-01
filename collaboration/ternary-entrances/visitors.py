"""Integer controls for visitors.md. Run with python3 -I -B visitors.py."""
from collections import Counter
from functools import cache


def shortcut(x):
    return (3*x+1)//2 if x % 2 else x//2


def oddpart(x):
    return x//(x & -x)


def step(x):
    return oddpart(3*x+1)


@cache
def path(x):
    if x == 1:
        return (1,)
    return (x,) + path(step(x))


def shells():
    # Compute failing sites once for each shell, then check the first failure
    # decomposition against the original shortcut orbit.
    failing = {}
    sites = words_checked = 0
    for j in range(3, 14):
        H = 1 << j
        words, failing[j] = set(), set()
        for z in range(H, 2*H):
            y, word, stayed = z, 0, True
            for i in range(j):
                word |= (y % 2) << i
                y = shortcut(y)
                stayed &= y >= H
            assert y*(1 << j) <= z*3**word.bit_count()+3**j
            words.add(word)
            if stayed:
                assert H*H <= 2*H*3**word.bit_count()+3**j
                failing[j].add(z)
        assert len(words) == H
        sites += len(failing[j])
        words_checked += H

    failed = finished = 0
    for m in range(8, 14):
        for x in range(1 << m, 2 << m):
            y, time, q = x, 0, 0
            for j in range(m, 2, -1):
                H = 1 << j
                assert H <= y < 2*H
                # All earlier vertices exceed H. Check the multiplicative
                # ratio with the stronger rational bound (1+1/(3H))^time.
                assert x*3**q <= y << time
                assert (y << time)*(3*H)**time <= x*3**q*(3*H+1)**time
                if y in failing[j]:
                    failed += 1
                    break
                while y >= H:
                    q += y % 2
                    time += 1
                    y = shortcut(y)
            else:
                assert y < 8 and oddpart(y) < 8
                finished += 1
            assert time <= (m+1)**2
    print('parity words / failing sites / first failures / completed', words_checked, sites, failed, finished)


def landing(x, M):
    return next((z, j) for j, z in enumerate(path(x)) if z <= M)


def protected(M):
    vertices = set()
    for w in range(1, M+1, 2):
        vertices.add(w)
        y = step(w)
        while y > M:
            vertices.add(y)
            y = step(y)
        vertices.add(y)
    return vertices


def visitors():
    # The forward paths are enumerated through 1 for the finite experiment.
    # An unguarded visitor to a later vertex may have landed elsewhere first.
    cap = 1 << 14
    starts = list(range(cap//2+1, cap, 2))
    hits = Counter(z for x in starts for z in path(x))
    print('M a / exception vertices / threshold / naive violations / tests / multiples of 3')
    violations = unit_reductions = 0
    for M, a in [(1, 1), (13, 5), (13, 13), (21, 5), (31, 23), (63, 19)]:
        data = {x: landing(x, M) for x in range(1, cap, 2)}
        exc = protected(M)
        threshold = max((landing(z, M)[1] for z in exc if landing(z, M)[0] == a), default=0)
        naive, guarded, multiples = 0, 0, 0
        successful = Counter(d for x in starts for y, d in [data[x]] if y == a)
        for z in starts:
            y, d = data[z]
            for i, v in enumerate(path(z)):
                if v <= M:
                    continue
                dest, delay = landing(v, M)
                if dest != a:
                    continue
                if y != a or d != i+delay:
                    naive += 1
                    assert v in exc and delay <= threshold
                if v not in exc:
                    assert y == a and d == i+delay
        for x, (y, d) in data.items():
            if y != a or d <= threshold+1:
                continue
            v = x if x % 3 else step(x)
            assert v % 3 and v <= 2*x and v not in exc
            assert landing(v, M) == (a, d-(v != x))
            if hits[v]:
                # Use the largest integer threshold allowed by (4).
                assert hits[v] <= sum(n for t, n in successful.items() if t > d-2)
                guarded += 1
                multiples += x % 3 == 0
        violations += naive
        unit_reductions += multiples
        print(M, a, len(exc), threshold, naive, guarded, multiples)
    assert violations and unit_reductions


def split():
    n = 15
    direct = Counter()
    for x in range(1, (1 << n)+1):
        a, t = landing(oddpart(x), 13)
        direct[a, t] += 1
    reconstructed = Counter({(1, 0): n+1})
    for j in range(2, n+1):
        for x in range((1 << (j-1))+1, 1 << j, 2):
            reconstructed[landing(x, 13)] += n-j+1
    assert direct == reconstructed
    print('all starts / landing and duration cells via odd parts', direct.total(), len(direct))


if __name__ == '__main__':
    shells()
    visitors()
    split()
