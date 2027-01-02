"""Optimise first-hit counts by dynamic programming on the observed graph."""

from collections import Counter, deque

from math import ceil, floor, log2, sqrt
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O so validation is enabled")


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def graph(starts, t, f):
    # Edges outside the first t steps of all starts are dispensable.
    depth = {}
    succ = {}
    for x in starts:
        for i in range(t, 0, -1):
            if depth.get(x, 0) >= i:
                break
            depth[x] = i
            y = f(x)
            succ[x] = y
            x = y
        depth.setdefault(x, 0)
    return list(depth), succ


def exact(starts, reward, f=step):
    """Maximise total nonnegative reward for first visits. Starts are reusable.
    Return the value, one target set attaining it and graph vertex count.
    """
    assert reward and min(reward) >= 0
    t = len(reward) - 1
    counts = Counter(starts)
    V, succ = graph(starts, t, f)
    ins = Counter(succ.values())
    q = deque(u for u in V if not ins[u])
    # Label is distance to the first target, saturated at t+1.
    end = t + 1
    value = {u: [counts[u] * w for w in reward] + [0] for u in V}
    best = 0
    order = []
    selected = {}

    def label(d):
        return min(d + 1, end)

    # Each child can be targeted immediately or inherit its parent's label + 1.
    # Record the best choice for each possible parent label for reconstruction.
    while q:
        u = q.popleft()
        a = value.pop(u)
        if u not in succ:
            selected[u] = 0 if a[0] > a[-1] else end
            best += max(a[0], a[-1])
            continue
        v = succ[u]
        order.append((u, v, bytes(a[0] > a[label(i)] for i in range(t + 2))))
        b = value[v]
        for j in range(t + 2):
            b[j] += max(a[0], a[label(j)])
        ins[v] -= 1
        if not ins[v]:
            q.append(v)
    # Remaining components are cycles. Condition on the label at one site.
    while value:
        u = next(iter(value))
        cyc = [u]
        v = succ[u]
        while v != u:
            cyc.append(v)
            v = succ[v]
        winner = -1
        for anchor in range(t + 2):
            states = {anchor: value[u][anchor]}
            back = []
            for v in reversed(cyc[1:]):
                new = {}
                parent = {}
                for d, s in states.items():
                    for j in (0, label(d)):
                        b = s + value[v][j]
                        if b > new.get(j, -1):
                            new[j] = b
                            parent[j] = d
                states = new
                back.append(parent)
            for d, s in states.items():
                if anchor in (0, label(d)) and s > winner:
                    winner = s
                    labels = [anchor]
                    for parent in reversed(back):
                        labels.append(d)
                        d = parent[d]
                    assert d == anchor
        best += winner
        selected.update(zip(cyc, labels))
        for v in cyc:
            del value[v]
    for u, v, choose in reversed(order):
        d = selected[v]
        selected[u] = 0 if choose[d] else label(d)
    B = {x for x in selected if not selected[x]}
    # Only target points delivering positive reward are needed.
    first = Counter()
    for x in starts:
        for j, w in enumerate(reward):
            if x in B:
                if w:
                    first[x] += w
                break
            x = f(x)
    assert sum(first.values()) == best
    return best, set(first), len(V)


def score(starts, reward, B, f=step):
    ans = [0] * len(reward)
    for x in starts:
        for i in range(len(reward)):
            if x in B:
                ans[i] += 1
                break
            x = f(x)
    return sum(a * b for a, b in zip(ans, reward)), ans


def brute():
    rng = Random(76)
    for it in range(250):
        n = rng.randrange(1, 10)
        f = [rng.randrange(n) for _ in range(n)].__getitem__
        x = [rng.randrange(n) for _ in range(rng.randrange(1, 12))]
        w = [rng.randrange(4) for _ in range(rng.randrange(1, 12))]
        opt = max(
            score(x, w, {j for j in range(n) if (b >> j) & 1}, f)[0]
            for b in range(2**n)
        )
        calc, B, _ = exact(x, w, f)
        assert calc == opt == score(x, w, B, f)[0]
    print("Random finite maps checked against all target sets:", 250)
    count = 0
    for m in range(1, 5):
        for t in range(1, 9):
            V = range(1, 2**m + 1)
            endpoints = set()
            for u in V:
                for i in range(t):
                    if i == t - 1:
                        endpoints.add(u)
                    u = step(u)
                endpoints.add(u)
            pts = list(endpoints)
            w = [0] * (t - 1) + [1, 1]
            opt = max(
                score(V, w, {v for i, v in enumerate(pts) if (b >> i) & 1})[0]
                for b in range(2 ** len(pts))
            )
            best, B, _ = exact(V, w)
            assert best == opt == score(V, w, B)[0]
            count += 1
    print("Small Collatz checks against all subsets of the two endpoint sets:", count)


def advance(x, k, f=step):
    for _ in range(k):
        x = f(x)
    return x


def check_delays():
    # Finite check of (R) on a different map with genuinely infinite paths.
    # Seeds 1 and 4 reach a three-cycle. Seeds 2, 3 and 5 merge with
    # the increasing ray at different indices. Seed 6 lies on a two-cycle.
    edges = {1: 11, 11: 12, 12: 1, 4: 16, 16: 17, 17: 11, 6: 7, 7: 6,
             2: 15, 15: 30, 3: 34, 5: 18, 18: 19, 19: 20, 20: 30}
    def f(x):
        return x + 1 if x >= 30 else edges[x]

    checks = 0
    for k in range(10, 101):
        targets = {advance(e, k, f) for e in range(1, 7)}
        # T^k(5) = k+26 is first on the common ray. The offsets for
        # starts 2, 3 and 5 follow separately from their entry dates.
        for start, r in [(2, k-2), (3, k-7), (5, k)]:
            path = [start]
            for _ in range(k):
                path.append(f(path[-1]))
            assert next(j for j, x in enumerate(path) if x in targets) == r
            checks += 1
        for start in (1, 4, 6, 7, 11, 12, 16, 17):
            path = [start]
            for _ in range(10):
                path.append(f(path[-1]))
            tau = path.index(min(path))
            r = next(j for j, x in enumerate(path) if x in targets)
            assert abs(r - tau) <= 3
            checks += 1
    print("Toy map, cycle and merging-ray delay checks:", checks)


def windows():
    c = 2 / (2 - log2(3))
    print("m t h k H construction best_singleton exact")
    for m in (9, 12):
        X = range(1, 2**m + 1)
        h = floor(sqrt(c*m))
        for t in (floor(c*m), floor(c*m) + h, 5*m, 10*m):
            u = t - h / 2
            w = [0] * (t + 1 - h) + [1] * h
            if u <= c*m:
                # The earlier construction is a single threshold.
                k = 0
                H = floor(2**(m - u/c + u**0.25))
                hit = score(X, w, set(range(1, H+1)))[0]
            else:
                k = floor(u - c*m) + ceil((c*m)**0.25)
                targets = set()
                hit, H = -1, 0
                for e in range(1, m + 1):
                    targets.add(advance(e, k))
                    a = score(X, w, targets)[0]
                    if a > hit:
                        hit, H = a, e
            opt, B, _ = exact(X, w)
            assert hit <= opt == score(X, w, B)[0]
            # Direct singleton optimum. Each new value in the window
            # contributes one start, and a repeat precludes new values.
            counts = Counter()
            for start in X:
                x = start
                seen = set()
                for j in range(t + 1):
                    if x in seen:
                        break
                    seen.add(x)
                    if w[j]:
                        counts[x] += 1
                    x = step(x)
            y = max(counts, key=counts.get, default=1)
            assert counts[y] == score(X, w, {y})[0] <= opt
            print(m, t, h, k, H, hit, counts[y], opt)


if __name__ == "__main__":
    brute()
    print(
        "m t solo_t-1 solo_t joint joint_at_t-1 joint_at_t joint/solo_t joint/sum scaled_solo"
    )
    for m in (9, 12, 15, 17):
        X = range(1, 2**m + 1)
        t = 2 * m
        results = []
        for w in ([0] * (t - 1) + [1], [0] * t + [1], [0] * (t - 1) + [1, 1]):
            best, B, _ = exact(X, w)
            a, ans = score(X, w, B)
            assert a == best
            results.append(best)
        prev, solo, both = results
        assert max(prev, solo) <= both <= prev + solo
        print(
            m,
            t,
            *results,
            *ans[-2:],
            f"{both / solo:.7f}",
            f"{both / (prev + solo):.7f}",
            f"{solo * sqrt(t) / len(X):.7f}",
            flush=True,
        )
    check_delays()
    windows()
