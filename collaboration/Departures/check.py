"""Exact forward/reverse cross-check. Run with python3 check.py. No dependencies."""
from collections import Counter, deque


def T(x):
    return (3*x + 1)//2 if x & 1 else x//2


def survives(u, H, length):
    for _ in range(length):
        u = T(u)
        if u <= H:
            return False
    return True


def closure(H):
    # All vertices needed by any start out to time H+m.
    found = set(range(1, H+1))
    frontier = found.copy()
    for _ in range(H + H.bit_length()-1):
        frontier = {T(x) for x in frontier} - found
        if not frontier:
            break
        found.update(frontier)
    return found


def reverse(root, H, graph, stop):
    # Fully expand outside [1,H] too. Do not pass an earlier departure
    # when counting first sites. BFS handles cycles by minimum distance.
    todo = deque([(root, 0)])
    seen = {root}
    while todo:
        y, i = todo.popleft()
        if i == H:
            continue
        parents = [2*y]
        if y % 3 == 2:
            parents.append((2*y-1)//3)
        for x in parents:
            assert T(x) == y
            if x in graph and x not in seen and x not in stop:
                seen.add(x)
                todo.append((x, i+1))
    return sum(x <= H for x in seen)


def check(m):
    H = 1 << m
    B = {u for u in range(1, H+1) if survives(u, H, m)}
    assert all(u & 1 and 3*u+1 > 2*H for u in B)
    any_visits, first_visits = Counter(), Counter()
    seen_targets = set()
    crossed = 0
    for start in range(1, H+1):
        path = [start]
        seen = set()
        while len(path) <= H+m and path[-1] not in seen:
            seen.add(path[-1])
            path.append(T(path[-1]))
        if len(path) <= H+m:
            # Complete only the m-step lookahead where a repeat intervened.
            for _ in range(m):
                path.append(T(path[-1]))
        last = min(len(seen)-1, H)
        prev = None
        first = None
        low = 0
        for i in range(last+1):
            u = path[i]
            if u > H:
                continue
            if first is None:
                assert prev is None or i-prev <= m
                prev = i
                low += 1
            if u not in B:
                continue
            assert min(path[i+1:i+1+m]) > H
            seen_targets.add(u)
            any_visits[u] += 1
            if first is None:
                assert i <= m*(low-1)
                first = u
                first_visits[u] += 1
            if max(path[:i+1]) > H:
                crossed += 1
        if first is None:
            assert last < m*low
    assert seen_targets == B
    graph = closure(H)
    assert {u: reverse(u, H, graph, set()) for u in B} == any_visits
    assert {u: reverse(u, H, graph, B) for u in B} == first_visits
    peak = max(any_visits.values(), default=0)
    winner = min((u for u in B if any_visits[u] == peak), default=0)
    return (m, len(B), sum(first_visits.values()), sum(any_visits.values()),
            peak, max(first_visits.values(), default=0), winner, crossed)


if __name__ == "__main__":
    print("m sites union incidences max_any max_first least_maximiser prior_overshoots")
    for m in range(1, 17):
        print(*check(m))
