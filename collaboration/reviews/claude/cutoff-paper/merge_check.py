from collections import Counter
m = 16; N = 2 ** m
h = Counter(range(4 * N // 5 + 1, N + 1))
T = lambda x: x // 2 if x % 2 == 0 else (3 * x + 1) // 2
def step(h):
    g = Counter()
    for x, c in h.items(): g[T(x)] += c
    return g
for _ in range(160): h = step(h)
g = step(h)
tot = sum(h.values())
print("starts", tot, "| date 160 at 1, 2, 4:", h[1], h[2], h[4], "| date 161 at 1, 2:", g[1], g[2])
pos = lambda a, b: {x: a[x] - b[x] for x in a if a[x] > b[x]}
for name, a, b in (("from date 160", h, g), ("from date 161", g, h)):
    p = pos(a, b); s = sum(p.values())
    print(name, "unmatched", s, f"= {s/tot:.5f}", "| at 1:", p.get(1, 0), "at 2:", p.get(2, 0), "off the cycle:", s - p.get(1, 0) - p.get(2, 0))
print("overlap off {1,2}:", sum(min(h[x], g[x]) for x in h if x not in (1, 2)))
print("signed contrast at 160: nu(2)-nu(1) =", h[2] - h[1])
