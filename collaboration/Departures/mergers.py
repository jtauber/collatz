"""Finite checks for mergers.md. Run python3 -B mergers.py. Counts, not estimates."""
from collections import Counter
from itertools import combinations

from bounds import simple_path
from check import T


def iterate(x, h):
    for _ in range(h):
        x = T(x)
    return x


def floors():
    # Forward invariant unions including overlapping tails and the 1,2 cycle.
    paths = {x: simple_path(x)[0] for x in range(1, 257)}
    for path in paths.values():
        assert set(path[-2:]) == {1, 2}
    examined = 0
    for heads in [(1,), (27,), (41, 85), (27, 41, 54), (3, 5, 7, 9)]:
        union = set().union(*(paths[x] for x in heads))
        assert all(T(v) in union for v in union)
        for j in range(1, 9):
            A = 1 << j
            for low in (1, A//2):
                interval = set(range(low, A))
                for h in range(1, 2*j+1):
                    images = {iterate(v, h) for v in interval}
                    assert len(union & interval) <= len(heads)*h + len(images)
                    examined += 1
            for path in paths.values():
                first = next(i for i, v in enumerate(path) if v < A)
                contact = any(v in union for v in path[:first])
                if contact:
                    assert A//2 <= path[first] < A and path[first] in union
    print("orbit image inequalities", examined, "floor tests", 5*8*len(paths))
    # Build W_A two ways, by incoming edges and by the last edge added
    # when each new path meets the old union or closes a cycle.
    for j in range(1, 9):
        A = 1 << j
        low, forks = set(), set()
        for x in range(1, A):
            v = x
            while v not in low:
                low.add(v)
                w = T(v)
                if w in low and (2*w in low and w % 3 == 2 and (2*w-1)//3 in low):
                    forks.add(w)
                v = w
        indegree = Counter(T(v) for v in low)
        assert forks == {v for v in indegree if indegree[v] == 2}
        assert len(forks) <= A-1
        for path in paths.values():
            idx = next(i for i, v in enumerate(path) if v < A)
            assert low.issuperset(path[idx:])
    print("fork sets for dyadic A through 256 verified")


def first_repeat(x, k):
    # Directly evaluate the implication used in the forward half of (29).
    a, _ = simple_path(x)
    if len(a) <= 12*k:
        return 0
    i = next(i for i in range(6*k) if a[i] % 2 and a[i+1] % 2)
    p = a[i+1]
    assert p <= 2*x and p % 6 == 5
    q = 16*p+5
    assert a[i+2] == iterate(q, 5)
    assert min(len(simple_path(u)[0]) for u in (p, q, a[i+2])) > 5*k
    return 1


def traces(k):
    K, t = 1 << k, 5*k
    cover, left, right, incoming = (Counter() for _ in range(4))
    simple = 0
    short = {}
    example = [[], []]
    for x in range(1, K+1):
        # Compute the simple prefix only. Use full paths for the small controls.
        u, path, seen = x, [], set()
        for _ in range(t+1):
            if u in seen:
                break
            path.append(u)
            seen.add(u)
            u = T(u)
        if k <= 9:
            a, _ = simple_path(x)
            assert path == a[:t+1]
        if len(path) <= t:
            continue
        simple += 1
        cover.update(path)
        if k <= 9:
            short[x] = seen
        # Forward rule (26). Right inputs are exactly 85 modulo 96.
        first = {v for v in path[:-1] if v % 6 == 5}
        second = {(v-5)//16 for v in path[:-5] if v % 96 == 85}
        assert first.isdisjoint(second)
        left.update(first)
        right.update(second)
        # Reconstruct independently from the merger vertex and its incoming edges.
        for i, y in enumerate(path):
            if y % 9 != 8 or not i:
                continue
            p = (2*y-1)//3
            if path[i-1] % 2:
                assert path[i-1] == p
                incoming[p, 1] += 1
            elif i >= 5 and path[i-5] % 2:
                assert path[i-5:i] == [16*p+5, 16*y, 8*y, 4*y, 2*y]
                incoming[p, 5] += 1
        if k == 16:
            for index, sources in enumerate((first, second)):
                if 2729 in sources:
                    example[index].append(x)
    assert incoming == Counter({(p, 1): n for p, n in left.items()}) + Counter(
        {(p, 5): n for p, n in right.items()})
    if short:
        assert max(cover.values()) == max(sum(v in a for a in short.values())
                                           for v in set().union(*short.values()))
        assert sum(len(a & b) for a, b in combinations(short.values(), 2)) == sum(
            n*(n-1)//2 for n in cover.values())
    g = max(cover.values(), default=0)
    score, neg_p = max(((min(left[p], right[p]), -p)
                         for p in left.keys() & right.keys() if p <= K), default=(0, 0))
    p = -neg_p
    assert 2*score <= g <= simple
    if p:
        assert left[p]+right[p] <= cover[T(p)]
    print(k, K, simple, g, score, p, left[p], right[p])
    if k == 16:
        assert list(map(len, example)) == [275, 16]
        # Verify the full later climb for every visitor and the first intersection
        # between the two branches. No path in this check escapes.
        y = 4094
        tail, _ = simple_path(y)
        peak = max(tail)
        before = [set(), set()]
        for group, xs in enumerate(example):
            for x in xs:
                a, loop = simple_path(x)
                assert set(a[loop:]) == {1, 2}
                n = a.index(y)
                assert n <= t and a[n:] == tail
                before[group].update(a[:n])
        assert before[0].isdisjoint(before[1])
        print("p q y left right peak steps_to_peak")
        print(2729, 16*2729+5, y, *map(len, example), peak, tail.index(peak))


if __name__ == "__main__":
    floors()
    print("long-path implication checks", sum(
        first_repeat(x, k) for k in range(3, 13) for x in range(1, (1 << k)+1)))
    print("k K simple K*G K*J(R=K) p left right")
    for k in range(4, 17):
        traces(k)
