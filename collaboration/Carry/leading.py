"""Leading skeleton counts for rStation 539 v1. Standard library only."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import comb


def out(p):
    c, x, y = p
    for i in range(x+1):
        for j in range(y+1):
            t = 2*c + (1 << i) - (1 << j)
            if t and t % 3 == 0:
                v = t//3, i, j
                if v != p:
                    yield v


def fixed(p):
    c, w, v = p
    return c == 2**w - 2**v


def point(g, r):
    return (2**g-1)*2**r, g+r, r


@lru_cache(None)
def dest(p):
    """Stop at first fixed point. Only endings of minimum zero count."""
    if fixed(p):
        c, x, y = p
        return Counter() if min(x, y) else Counter([abs(x-y)])
    ans = Counter()
    for q in out(p):
        ans.update(dest(q))
    return ans


@lru_cache(None)
def tails(p):
    ans = Counter([abs(p[0])])
    for q in out(p):
        if not fixed(q):
            ans.update(tails(q))
    return ans


def initial(r):
    e = r+2
    ans = Counter()
    for v in range(e-2, -1, -2):
        ans.update(dest(((2**e-2**v)//3, e, v)))
    return ans


@lru_cache(None)
def transition(g, r):
    ans = Counter()
    for q in out(point(g, r+4)):
        ans.update(dest(q))
    return ans


def table():
    # Earliest possible cumulative excess at each input gap.
    first = {1: 0, 2: 0, 3: 1, 4: 3}
    assert [initial(r) for r in range(4)] == [{1: 1}, {}, {}, {}]
    for r in range(4):
        rows, stop = [], []
        for g in first:
            if first[g]+r > 3:
                rows.append([0]*4)
                stop.append(0)
                continue
            counts = transition(g, r)
            assert all(first[q] <= first[g]+r for q in counts)
            rows.append([counts[k] for k in first])
            stop.append(sum(tails(point(g, r)).values()))
        print("extra", r, "matrix", rows, "terminal", stop)


def classes(kmax):
    a = [initial(i) for i in range(4)]
    for k in range(kmax+1):
        result = [Counter() for _ in range(4)]
        nxt = [Counter() for _ in range(4)]
        for i, layer in enumerate(a):
            for g, n in layer.items():
                for r in range(4-i):
                    for t, v in tails(point(g, r)).items():
                        result[i+r][t] += n*v
                    for h, v in transition(g, r).items():
                        nxt[i+r][h] += n*v
        yield [set(layer) for layer in a], result
        a = nxt


def polynomial(r, k):
    diffs = [(3, 0, 0, 0), (123, 51, 0, 0),
             (3660, 2967, 867, 0), (95144, 112752, 65331, 14739)]
    return Fraction(sum(a*comb(k-2, j) for j, a in enumerate(diffs[r])),
                    (2, 8, 32, 128)[r])


def full(e):
    """Independently count stops of maximum fixed-vertex count at actual budget e."""
    @lru_cache(None)
    def count(c, x, y):
        high, ends = 0, Counter([abs(c)])
        for i in range(x+1):
            for j in range(y+1):
                u, rem = divmod(2*c+2**i-2**j, 3)
                if rem or not u or (u, i, j) == (c, x, y):
                    continue
                degree, more = count(u, i, j)
                if degree > high:
                    ends.clear()
                    high = degree
                if degree == high:
                    ends.update(more)
        return high+int(c == 2**x-2**y), ends

    result = Counter()
    best = (e+2)//4
    for j in range(e):
        c, rem = divmod(2**e-2**j, 3)
        if not rem:
            high, ends = count(c, e, j)
            assert high <= best
            if high == best:
                result.update(ends)
    count.cache_clear()
    return result


def local_pairs(p):
    for q in out(p):
        if fixed(q):
            if min(q[1:]) == 0:
                yield (q,)
        else:
            for path in local_pairs(q):
                yield (q,)+path


def triple_check():
    for g in (1, 2):
        paths = list(local_pairs(point(g, 4)))
        assert len(paths) == 4
        data = Counter()
        for path in paths:
            assert path[-1] in ((-1, 0, 1), (-3, 0, 2))
            endings = [path]
            if path[-1][0] == -3:
                endings.append(path+((-2, 0, 0),))
            for ending in endings:
                q = tuple(w for c, w, v in ending)
                trunk = tuple(i for i in q if i)
                r = len(q)-len(trunk)
                d = -ending[-1][0]
                assert q == trunk+(0,)*r
                assert r == {1: 2, 2: 4, 3: 3}[d]
                assert 3**(len(trunk)+4) < 2**(len(trunk)+4+g+4)
                data[trunk, d] += 1
        assert len(data) == 6 and len({t for t, d in data}) == 2
        print("incoming gap", g, "nonzero levels on larger arm", sorted({t for t, d in data}))
    assert list(out((-3, 0, 2))) == [(-2, 0, 0)]
    assert not list(out((-2, 0, 0))) and not list(out((-1, 0, 1)))


def main():
    table()
    triple_check()
    spectra = [set(range(1, hi+1)) for hi in (3, 7, 14, 22)]
    spectra[-1].update((24, 26, 28, 29))
    all_rows = list(classes(12))
    reached = [tuple(row) for row, _ in all_rows]
    assert reached[2] == reached[3]
    print("stable gap sets", [sorted(g) for g in reached[2]])
    for k, (_, rows) in enumerate(all_rows):
        for r, hist in enumerate(rows):
            e = 4*k+2+r
            if e <= 14:
                assert full(e) == hist
            if k >= 1:
                assert set(hist) == spectra[r]
            if k >= 2:
                assert 4**k * polynomial(r, k) == sum(hist.values())
        if k <= 6:
            print("k", k, "totals", [sum(hist.values()) for hist in rows])
    for r in range(4):
        # The rational generating function has denominator (1-4t)^(r+1)
        # and numerator degree at most 2r+1. Check also its extreme coefficients.
        for k in range(2*r+2, 12):
            q = Counter()
            for j in range(r+2):
                for v, m in all_rows[k-j][1][r].items():
                    q[v] += (-4)**j * comb(r+1, j)*m
            assert not any(q.values())
        diff = Counter()
        for j in range(r+1):
            for v, m in all_rows[5+j][1][r].items():
                diff[v] += Fraction((-1)**(r-j)*comb(r, j)*m, 4**(5+j))
        assert {v: n for v, n in diff.items() if n} == {
            v: Fraction(1, 2)*Fraction(17, 4)**r for v in (1, 2, 3)}
        print("r", r, "leading displacements", sorted(spectra[r]))
    print("All 13 full graphs and the polynomial tests passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main()
