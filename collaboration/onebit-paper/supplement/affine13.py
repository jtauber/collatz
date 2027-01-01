"""Independent check of all 2^30 depth-three assignments at the tie n=13.

Use inverse affine residues, literal forecast labels and threshold bitsets.
No imports from the other replay. Finding one win eliminates an assignment.
"""
from collections import Counter
from itertools import combinations

B = 8192
Q = 8*B
LABEL = (1, -1, 1, -1, 1, 1, -1, -1)


def histories():
    for ones in combinations(range(13), 9):
        if any(3**sum(i < t for i in ones) < 2**t for t in range(1, 14)):
            continue
        X = -sum(2**i*pow(3, -j, Q) for j, i in enumerate(ones, 1)) % Q
        prefix = tuple(i for i in ones if i < 10)
        yield X, int(12 in ones), prefix if len(prefix) == 7 else None


def vote(X, x, w):
    first = -((X-x)//B)
    return sum(LABEL[3**9 * i % 8] for i in range(first, first+w))


def totals(delta, offset=0):
    a = [offset]
    for v in delta:
        a += [s+v for s in a]
    return a


def cell(rows, keys, x, w):
    delta = Counter()
    base = 0
    for X, key in rows:
        a = vote(X, x, w)
        base += a
        if key is not None:
            delta[key] += vote((X+4*B)%Q, x, w) - a
    left = totals([delta[k] for k in keys[::2]], base)
    right = totals([delta[k] for k in keys[1::2]])
    buckets = {v: bytearray(len(right)//8) for v in set(right)}
    for i, v in enumerate(right):
        buckets[v][i//8] |= 1 << (i%8)
    masks = {v: int.from_bytes(b, 'little') for v, b in buckets.items()}
    # Strict inequalities on each coordinate leave ties available.
    signs = {a: (sum(b for v, b in masks.items() if v > -a),
                 sum(b for v, b in masks.items() if v < -a)) for a in set(left)}
    return left, signs


def run(w):
    rows = list(histories())
    assert len(rows) == len({X%B for X, _, _ in rows}) == 173
    counts = Counter(k for _, _, k in rows if k is not None)
    keys = sorted(counts)
    assert len(keys) == 30 and set(counts.values()) == {3}
    cells = [[(X, k) for X, b, k in rows if b == t] for t in (0, 1)]
    full = (1 << (1 << 15)) - 1
    live = dict.fromkeys(range(1 << 15), full)
    # Try grid points first. No pairing or assumption about a 4B translate.
    grid = [i*B//32 + j*B for i in range(32) for j in (0, 3, 6, 1, 4, 7, 2, 5)]
    extra = [X%B+1+j*B for X, _, _ in rows for j in range(8)]
    for num, x in enumerate(dict.fromkeys(grid+extra), 1):
        (L, S), (R, T) = [cell(c, keys, x, w) for c in cells]
        keep = {(a, b): full ^ ((p & m) | (q & r))
                for a, (p, q) in S.items() for b, (r, m) in T.items()}
        for i in list(live):
            live[i] &= keep[L[i], R[i]]
            if not live[i]:
                del live[i]
        if not live:
            break
    print(w, len(rows), sum(counts.values()), 2**len(keys), num,
          sum(b.bit_count() for b in live.values()))
    if live:
        raise ArithmeticError("surviving assignments")


if __name__ == "__main__":
    print("w histories switched_histories assignments cuts failures")
    for w in (1, 3):
        run(w)
    print("PASS")
