"""Audit the 49-bit continuation result using integer congruences and T.

Run with python3 -B collaboration/continuation_audit.py. No file output.
The formal proof of coverage is in ContinuationSound.lean.
"""

from collections import Counter
from window_audit import pair


def candidates(B=49, H=48, L=14, P=56):
    # Solve the single combined equation for r. This uses a direct modular
    # inverse of 3^(k+m) and a signed numerator, unlike the Lean checker.
    assert B < H + 2 and B + 2 <= H + L and pair(B, P) is None
    for k in range(1, B + 1):
        p = H + L - k
        for m in range(1, P + 1 - k):
            inv = pow(3, -k-m, 2**p)
            a, b = 3**m, 2**m
            for q in range(2, p + 1):
                D = H + min(q, L) - k
                assert B - k < D <= p
                for l in range(1, q + (q == p)):
                    num = a*(1-2**l) + b*(2**l-2**q)
                    r = (inv*num) % 2**D
                    if r <= 2**(B-k):
                        assert r % 2 == 1
                        yield (r << k) - 1


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def trajectory(x):
    lengths, falls, valleys = [], [], []
    for _ in range(6):
        assert x % 2
        k = d = 0
        while x % 2:
            k += 1
            x = step(x)
        while x % 2 == 0:
            d += 1
            x = step(x)
        lengths.append(k)
        falls.append(d)
        valleys.append(x)
    return lengths, falls, valleys


def first_one(x):
    for i in range(712):
        if x == 1:
            return i
        x = step(x)
    raise AssertionError(x)


def restored_starts(data):
    # Each allowed d is a shift inside the first rise of a qualifying y.
    # Conversely every such shift has exactly that y as its restoration.
    expanded = set()
    pairs = 0
    for y, (a,b) in data.items():
        ks, _, vs = trajectory(y)
        x = y
        for d in range(ks[0]):
            assert x % 2 and (x+1)*2**d == (y+1)*3**d
            assert (x+1) % (2*3**d) == 0
            assert (x+1)//(2*3**d) <= 2**(48-d)
            lengths, _, valleys = trajectory(x)
            assert sum(lengths[:3])+d == a and sum(lengths[3:]) == b
            assert valleys == vs and first_one(x)+d <= 711
            expanded.add(x)
            pairs += 1
            x = step(x)
    assert pairs == 35598 and len(expanded) == 24048
    assert max(expanded) == 2*3**48-1
    above = {x for x in expanded if x >= 2**49}
    assert len(above) == 20095 and sum(x >= 2**71 for x in above) == 123
    assert max((first_one(x),x) for x in above) == (709,740989951967231)
    print(pairs, 'restorations,', len(expanded), 'odd inputs,', len(above), 'at or above 2^49')


def main():
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    raw = set(candidates())
    assert len(raw) == 2171
    data = {}
    merged, removed, longest = [], [], []
    for x in sorted(raw):
        ks, ds, vs = trajectory(x)
        a, b = sum(ks[:3]), sum(ks[3:])
        time = first_one(x)
        assert a+b <= 72 and b <= 17
        assert (a == 60) == (a+b == 72) == (x in (101003068178431, 202006136356863))
        assert (b == 17) == (x == 426778719944703)
        if a < 48:
            continue
        data[x] = a, b
        if time == 711:
            longest.append(x)
        assert (vs[1] == 10894187986304368639) == (a >= 54 and a+b >= 68)
        if vs[1] == 10894187986304368639:
            merged.append((x, a, b))
        if ks[0] >= 2 and ds[0] == 2:
            kk, dd, vv = trajectory(x//2)
            assert kk == [ks[0]-1, ks[1]+1] + ks[2:]
            assert dd == [1] + ds[1:] and vv[1:] == vs[1:]
            assert data[x//2] == data[x]
            removed.append(x)
    assert len(data) == 2126 and len(removed) == 485
    assert longest == [329328867540991]
    assert len(merged) == 8 and sum(a+b > 68 for _, a, b in merged) == 7
    pairs = Counter(data.values())
    front = sorted((a,b) for a,b in pairs if not any(
        c >= a and d >= b and (a,b) != (c,d) for c,d in pairs))
    assert front == [(50,17), (52,16), (53,15), (60,12)]
    print(len(raw), 'candidates,', len(data), 'qualify,', len(removed), 'reducible')
    print('Pareto frontier (first three, next three):', front)
    for vertex in front:
        print(vertex, [x for x,v in data.items() if v == vertex])
    print('Common second valley:', merged)
    print('Last arrival at 1 on step 711:', longest)
    restored_starts(data)


if __name__ == '__main__':
    main()
