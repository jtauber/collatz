"""Independent direct checks for the illustrative interval and merger table.

Python 3.9+, no imports from the main checker. Run beside fourteen.hex.
"""
from collections import Counter
from pathlib import Path


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def example(h):
    votes = [Counter() for _ in range(3)]
    for start in range(232, 1256):
        x = start
        bits = []
        for j in range(1, 11+h):
            bits.append(x % 2)
            x = step(x)
            if x < start:
                break
        if j <= 10:
            continue
        for depth, counts in enumerate(votes):
            group = sum(bits[:10]), tuple(bits[10-depth:10])
            counts[group, x < start] += 1
    cells = votes[2]
    totals = [sum(max(c[g, False], c[g, True]) for g in {g for g, _ in c})
              for c in votes]
    rows = [(cells[(7, s), True], cells[(7, s), False])
            for s in ((0, 0), (0, 1), (1, 0), (1, 1))]
    if (sum(cells.values()), totals, rows) != (
            64, [47, 47, 50], [(4, 2), (8, 4), (5, 7), (0, 0)]):
        raise ArithmeticError("opening example")
    print("horizon", h, "out of 64:", *totals, "count seven (drop, stay):", rows)


def mergers():
    u = int(Path(__file__).with_name("fourteen.hex").read_text(), 16)
    # Positivity of every prefix through the first 43 steps.
    live = {j: (u+j, 0) for j in range(-32, 1541)}
    for t in range(1, 44):
        current = {}
        for j, (x, a) in live.items():
            a += x % 2
            if 3**a > 2**t:
                current[j] = step(x), a
        live = current
    offsets = (0, 100, 292, 356, 740, 896, 1060, 1092, 1172, 1252,
               1284, 1380, 1492, 1508)
    if tuple(live) != offsets:
        raise ArithmeticError("isolation by step 43")
    # Walk the full integers from step zero. Retain one path per exact
    # (value, odd count) state once the first meeting has been recorded.
    states = {(u+j, 0): j for j in offsets}
    events = []
    barrier = 1
    minimum = 0
    for t in range(1, 55819):
        while barrier < (1 << t):
            barrier *= 3
            minimum += 1
        new = {}
        for (x, a), j in states.items():
            a += x % 2
            if a < minimum:
                raise ArithmeticError("positive prefix failed")
            pair = step(x), a
            if pair in new:
                events.append((t, a, new[pair], j))
            else:
                new[pair] = j
        states = new
    expected = [(3784, 2389, 896, 1092), (10639, 6713, 740, 1172),
                (21272, 13423, 356, 1284), (31552, 19908, 292, 1508),
                (41941, 26464, 100, 1492), (51031, 32198, 0, 1380)]
    if events != expected:
        raise ArithmeticError("merger times")
    origin = min(x for x, _ in states)
    rows = (3, 5, 4, 7, 2, 0, 6, 0, 2, 1, 7, 3, 5, 4)
    gaps = (0, 4, 52, 84, 100, 192, 228, 292)
    for (x, a), j in states.items():
        if a != 35218 or x-origin != gaps[rows[offsets.index(j)]]:
            raise ArithmeticError("final row")
    print("step, odd count, first offset, second offset")
    for event in events:
        print(*event)
    print("14 positive paths, 8 final states, all 1559 other starts excluded by step 43.")


if __name__ == "__main__":
    example(3)
    example(4)
    mergers()
