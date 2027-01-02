"""Independent recount for the response to rStation 539 (multiplier 3). Written from the paper's Theorem 1
definition of the carry graph, without reading Astra's check_539.py.
Vertex (c, w, v), c != 0. Edge to (c2, w2, v2) when w2 <= w, v2 <= v and 3*c2 = 2*c + 2**w2 - 2**v2.
A fixed point has c = 2**w - 2**v (its only cycle is the self-loop). Skeletons are loop-free walks."""
import sys
from collections import defaultdict

def out(vx):
    c, w, v = vx
    for w2 in range(w + 1):
        for v2 in range(v + 1):
            n = 2 * c + (1 << w2) - (1 << v2)
            if n and n % 3 == 0:
                nx = (n // 3, w2, v2)
                if nx != vx:
                    yield nx

fixed = lambda vx: vx[0] == (1 << vx[1]) - (1 << vx[2])

def reach(sources):
    seen, todo = set(sources), list(sources)
    while todo:
        for nx in out(todo.pop()):
            if nx not in seen:
                seen.add(nx); todo.append(nx)
    return seen

def order(vs):  # a topological order: levels can only fall; at equal levels the carry moves toward the fixed carry
    return sorted(vs, key=lambda x: (-(x[1] + x[2]), -abs(x[0] - ((1 << x[1]) - (1 << x[2])))))

# 1. the two local searches: loop-free paths from a fixed point to the first later fixed point
for src in ((16, 5, 4), (48, 6, 4)):
    assert fixed(src)
    vs = reach([src])
    ways = defaultdict(int); ways[src] = 1; hits = {}
    for x in order(vs):
        if not ways[x]:
            continue
        if fixed(x) and x != src:
            hits[x] = ways[x]       # stop here: this is the next fixed point on the path
            continue
        for nx in out(x):
            ways[nx] += ways[x]
    allfixed = sorted(x for x in vs if fixed(x))
    print("from", src, "| reachable", len(vs), "| fixed points reachable", allfixed, "| paths to the next fixed point", sorted(hits.items()))

# 2. what can follow the last fixed points
for x in ((-1, 0, 1), (-3, 0, 2), (-2, 0, 0)):
    print("edges out of", x, "(self-loop excluded):", list(out(x)))

# 3. full graphs: skeletons from the initial set by (fixed points visited, |final carry|)
for e in map(int, sys.argv[1:]):
    init = [(((1 << e) - (1 << v)) // 3, e, v) for v in range(e) if (e - v) % 2 == 0]
    vs = reach(init)
    cnt = {x: defaultdict(int) for x in vs}
    for x in init:
        cnt[x][1 if fixed(x) else 0] += 1
    tally = defaultdict(int)
    for x in order(vs):
        for f, n in cnt[x].items():
            tally[(f, abs(x[0]))] += n
            for nx in out(x):
                cnt[nx][f + (1 if fixed(nx) else 0)] += n
    top = max(f for f, _ in tally)
    print(f"e={e}: reachable {len(vs)}, most fixed points {top},",
          "skeletons with that many by |final carry|:", {d: n for (f, d), n in sorted(tally.items()) if f == top},
          "| total", sum(n for (f, d), n in tally.items() if f == top),
          "| |final carry| 7 by fixed points:", {f: n for (f, d), n in sorted(tally.items()) if d == 7})
