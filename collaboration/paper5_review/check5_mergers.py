"""Claude, 31 Dec 2026: where the 14 starts of fourteen.hex merge. Walk all 14 together for H steps and record the
first step at which two of them coincide; expect six mergers (pairs with equal rows R) and no others."""
from check5_fourteen import H, OFFS, R, U

xs = [U + j for j in OFFS]
merged = {}
for t in range(1, H + 1):
    xs = [(3 * x + 1) >> 1 if x & 1 else x >> 1 for x in xs]
    seen = {}
    for i, x in enumerate(xs):
        if x in seen:
            pair = (seen[x], i)
            merged.setdefault(pair, t)
        else:
            seen[x] = i
pairs = sorted(merged.items(), key=lambda kv: kv[1])
assert len(pairs) == 6 and all(R[a] == R[b] for (a, b), _ in pairs)
assert {a for (a, b), _ in pairs} | {b for (a, b), _ in pairs} == {i for i in range(14) if R.count(R[i]) == 2}
print("mergers (start indices, row, first common step):", [((a, b), R[a], t) for (a, b), t in pairs])
