"""Finite-size checks for the reply on 240. Only the graph rule is imported."""
from collections import Counter
from functools import lru_cache
from math import comb
from check_539 import children, fixed


@lru_cache(None)
def skeletons(p):
    c, x, y = p
    larger = x if c < 0 else y
    current = int(fixed(p))
    out = []
    # Keep both arms until the final sign is known.
    if abs(c) in (1, 2, 3):
        out.append((current, abs(c), c < 0, (larger,)))
    for v in children(p):
        for f, d, first, levels in skeletons(v):
            out.append((current+f, d, first, (x if first else y,)+levels))
    return out


def graph(k):
    e = 4*k+2
    triples = Counter()
    polys = {d: Counter() for d in (1, 2, 3)}
    for v in range(0, e, 2):
        for f, d, first, levels in skeletons(((2**e - 2**v)//3, e, v)):
            if f == k+1:
                zeros = {1: 2, 3: 3, 2: 4}[d]
                assert levels[-zeros:] == (0,)*zeros and levels[-zeros-1] != 0
                triples[levels[:-zeros], d] += 1
                polys[d][len(levels)] += 1
    assert len(triples) == 6*4**(k-1) and set(triples.values()) == {1}
    for prefix, _ in triples:
        assert all(triples[prefix, d] == 1 for d in (1, 2, 3))
    poly = Counter({7: 1, 8: 1})
    for _ in range(k-1):
        poly = Counter(a+b for a in poly.elements() for b in (3, 4, 8, 8))
    assert poly == polys[2]
    for d, shift in ((1, 2), (3, 1), (2, 0)):
        assert Counter({a+shift: b for a, b in polys[d].items()}) == poly
    print("e", e, "triples", len(triples)//3, "numerator", sorted(poly.items()))
    return poly


def run(x, t):
    odds = 0
    history = []
    for _ in range(t):
        history.append(x)
        odds += x % 2
        x = (x*(1+2*(x % 2)) + x % 2)//2
    return x, odds, history


def direct(k, s):
    e = 4*k+2
    t = s+e
    # Histories over one period, including the three starts crossing the seam.
    # This includes configurations with fewer fixed points too.
    count = 0
    last = []
    for x in range(-3, 2**t):
        y, o, h = run(x, t)
        last.append((y, o, h))
        last = last[-4:]
        if x >= 0 and o == s and all(z == y and r == s for z, r, _ in last):
            if all(a != h[-1] for a in [r[-1] for _, _, r in last[:-1]]):
                count += 1
    return count


if __name__ == "__main__":
    assert __debug__
    for k in (1, 2):
        poly = graph(k)
        if k == 1:
            for s in range(6, 11):
                expected = sum(c*comb(s-i+k, k) for i, c in poly.items() if s >= i)
                got = direct(k, s)
                assert got >= expected
                print("s", s, "maximal triple words", expected, "all triples primitive against top", got)
    for x, t in ((2852127, 23), (241283071, 28)):
        rows = [run(x-d, t) for d in range(4)]
        assert len({(y, o) for y, o, _ in rows}) == 1
        first = {(a,b): next((i for i,(u,v) in enumerate(zip(rows[a][2],rows[b][2]))
                             if u == v), t)
                 for a in range(3) for b in range(a+1, 4)}
        assert all(first[0,b] == t for b in (1, 2, 3))
        assert first[2,3] == 3 and first[1,2] == first[1,3] == (7 if t == 23 else 14)
        print("first meetings, indexed by displacements", sorted(first.items()))
        print("top", x, "time", t, "common endpoint and odd count", rows[0][:2],
              "top minimum after start", min(rows[0][2][1:] + [rows[0][0]]))
