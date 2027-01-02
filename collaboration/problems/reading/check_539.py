"""Two local transitions for Cassian Mahler's 539 v1. Python 3, no downloads."""
from collections import Counter
from functools import lru_cache


def children(p):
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


def transitions(p):
    # Stop on the first new fixed point. Monotonicity and contraction
    # rule out nontrivial cycles (539, Theorem 1).
    for q in children(p):
        if fixed(q):
            yield (q,)
        else:
            for path in transitions(q):
                yield (q,) + path


def local():
    for g in (1, 2):
        p = 16*(2**g-1), 4+g, 4
        seen, todo = {p}, [p]
        while todo:
            for q in children(todo.pop()):
                if q not in seen:
                    seen.add(q)
                    todo.append(q)
        counts = Counter(path[-1] for path in transitions(p))
        assert counts == {(-1, 0, 1): 2, (-3, 0, 2): 2}
        assert {q for q in seen if fixed(q)} == set(counts) | {p}
        print("gap", g, "reachable", len(seen), "first new fixed points", sorted(counts.items()))
        # On the arm ending at level 0 the two choices of target gap
        # append one or two zero levels to exactly the same histories.
        families = Counter()
        for path in transitions(p):
            first = tuple(q[1] for q in path)
            key = first[:-1] if path[-1][0] == -1 else first[:-2]
            assert first == key+(0,)*(1 if path[-1][0] == -1 else 2)
            families[key, path[-1][0]] += 1
        assert len(families) == 4 and len({key for key, _ in families}) == 2
        for key in sorted({key for key, _ in families}):
            assert families[key, -1] == families[key, -3] == 1
            print("  common arm levels before the last choice", key)
    assert not list(children((-1, 0, 1)))
    assert list(children((-3, 0, 2))) == [(-2, 0, 0)]
    assert not list(children((-2, 0, 0)))
    assert list(children((1, 2, 0))) == [(1, 1, 0)]


@lru_cache(None)
def spectrum(p):
    # Count all possible stops, by number of fixed points and displacement.
    c, _, _ = p
    inc = int(fixed(p))
    result = Counter([(inc, abs(c))])
    for q in children(p):
        for (f, gap), count in spectrum(q).items():
            result[f+inc, gap] += count
    return result


def direct(k):
    e = 4*k+2
    table = Counter()
    for v in range(e-2, -1, -2):
        table.update(spectrum(((2**e - 2**v)//3, e, v)))
    top = {r: count for (f, r), count in table.items() if f == k+1}
    assert max(f for f, r in table) == k+1
    assert top == {1: 1} if k == 0 else top == {j: 2*4**(k-1) for j in (1, 2, 3)}
    seven = {f: count for (f, r), count in table.items() if r == 7}
    if k >= 2:
        assert max(seven) == k
    if k == 2:
        assert seven == {0: 3328, 1: 2755, 2: 310}
    print("e", e, "top", sorted(top.items()), "displacement 7", sorted(seven.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local()
    for k in range(4):
        direct(k)
