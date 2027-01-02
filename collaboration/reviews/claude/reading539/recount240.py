"""Claude's check of the draft reply to the comment on rStation post 240 (problems/reading/follow-up-240.md).
Uses the carry graph of 539 Theorem 1 as in recount539.py; written without reading check_240.py.
1. Lists every loop-free initial walk that visits the largest possible number of fixed points, at budgets e = 4k+2,
   and groups them by the level list of the arm that sits at level zero at the end, with trailing zeros removed.
2. Replays the two numerical examples by direct iteration."""
import sys
from collections import defaultdict
from functools import lru_cache
from recount539_graph import out, fixed

sys.setrecursionlimit(100000)

@lru_cache(maxsize=None)
def best(x):                     # most fixed points on a loop-free walk starting at x, counting x
    return (1 if fixed(x) else 0) + max((best(n) for n in out(x)), default=0)

def walks(x, need, path):        # all loop-free walks from x that collect `need` more fixed points, and their extensions
    path.append(x); need -= 1 if fixed(x) else 0
    if need == 0:
        yield tuple(path)
    for n in out(x):
        if need == 0 or best(n) >= need:
            if need > 0 or not fixed(n):
                yield from walks(n, need, path)
    path.pop()

for e in map(int, sys.argv[1:]):
    init = [(((1 << e) - (1 << v)) // 3, e, v) for v in range(e) if (e - v) % 2 == 0]
    top = max(best(x) for x in init); groups = defaultdict(dict); zeros = defaultdict(set); n = 0
    for x in init:
        if best(x) == top:
            for p in walks(x, top, []):
                n += 1; d = abs(p[-1][0]); last = p[-1] if p[-1][1] != p[-1][2] else p[-2]
                arm = 1 if last[1] == 0 else 2; assert last[arm] == 0
                levels = [q[arm] for q in p]; z = 0
                while levels and levels[-1] == 0: levels.pop(); z += 1
                assert d not in groups[(arm, tuple(levels))]; groups[(arm, tuple(levels))][d] = z; zeros[d].add(z)
    print(f"e={e}: {n} maximal skeletons ({top} fixed points) in {len(groups)} groups by the stripped zero-arm list;",
          "displacements per group:", sorted({tuple(sorted(g)) for g in groups.values()}),
          "| vertices at level zero at the end, by displacement:", {d: sorted(z) for d, z in sorted(zeros.items())},
          "| zero arm is", sorted({"w" if a == 1 else "v" for a, _ in groups}))

T = lambda x: x // 2 if x % 2 == 0 else (3 * x + 1) // 2
for x0, steps in ((2852127, 23), (241283071, 28)):
    orb = []
    for d in range(4):
        v = x0 - d; o = [v]
        for _ in range(steps): v = T(v); o.append(v)
        orb.append(o)
    meet = lambda a, b: next((i for i in range(steps + 1) if orb[a][i] == orb[b][i]), None)
    print(f"{x0}: values at step {steps}: {sorted({o[steps] for o in orb})}; odd steps of the largest: {sum(v & 1 for v in orb[0][:steps])};",
          "first meetings with the largest:", [meet(0, d) for d in (1, 2, 3)], "| among the others (1-2, 1-3, 2-3):", [meet(1, 2), meet(1, 3), meet(2, 3)],
          f"| least value of the largest orbit at steps 1..{steps}: {min(orb[0][1:])} ({'above' if min(orb[0][1:]) > x0 else 'below'} its start)")
