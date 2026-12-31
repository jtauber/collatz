"""Claude's independent check of pair.md §7 (the n = 67 eleven-mark window), 31 Dec 2026.

  N1  n = 67, k = 43 is a tie: 2^68 < 3^43 and 3^44 < 2^70;
  N2  exact populations of the four two-bit cells at count k (positive length-67 words with 43 ones,
      by last two bits), by a direct dynamic programme over words: all four even;
  N3  every start in [3036330031 - 2023, 3036357119 + 2591] stepped 65 times: the positive words of
      weight 42 give the departures; their marks T^65(x) mod 32 in order and the stage lengths;
  N4  my sign test (check_pair_signs.py) certifies the derived marks at every shift 1, 3, 5, 7.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_pair_signs import certificate  # noqa: E402

n, k = 67, 43
m = n - 2
assert 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)
print(f"N1 ok: n = {n}, k = {k} is a tie")


def barrier(t):
    A, p = 0, 1
    while p < 2 ** t:
        p *= 3
        A += 1
    return A


bars = [barrier(t) for t in range(n + 1)]
# DP: counts[(A, last2)] of positive words of length t
dp = {(0, ()): 1}
for t in range(1, n + 1):
    nxt = {}
    for (A, last), c in dp.items():
        for b in (0, 1):
            A2 = A + b
            if A2 < bars[t]:
                continue
            key = (A2, (last + (b,))[-2:])
            nxt[key] = nxt.get(key, 0) + c
    dp = nxt
pops = {s: dp.get((k, s), 0) for s in ((1, 1), (1, 0), (0, 1), (0, 0))}
assert all(v % 2 == 0 for v in pops.values()), pops
print(f"N2 ok: populations at count k by suffix (11, 10, 01, 00) = {tuple(pops.values())}, all even")

lo, hi = 3036330031 - 2023, 3036357119 + 2591
deps = []
for x in range(lo, hi + 1):
    y, A, ok = x, 0, True
    for t in range(1, m + 1):
        A += y & 1
        y = (3 * y + 1) >> 1 if y & 1 else y >> 1
        if A < bars[t]:
            ok = False
            break
    if ok and A == k - 1:
        deps.append((x - lo, y % 32))
offsets = [d for d, _ in deps]
marks = [y for _, y in deps]
assert marks == [9, 16, 31, 30, 22, 1, 0, 22, 9, 23, 24], marks
assert offsets == [2023, 4691, 6175, 10015, 12063, 19383, 21075, 21459, 24671, 28647, 29111], offsets
edges = [-1] + offsets + [hi - lo + 1]
stages = [b - a for a, b in zip(edges, edges[1:])]
print(f"N3 ok: departures at offsets {offsets}, marks {marks}; stage lengths {stages}, shortest {min(stages)}")
assert min(stages) == 384 and len(stages) == 12

for sigma in (1, 3, 5, 7):
    c = certificate(marks, sigma)
    assert c, sigma
    print(f"N4 ok: sigma = {sigma}: pivot {c[0]}, z = {c[1]}, contradictions {c[2]} {c[3]}")
print("ALL n = 67 CHECKS PASSED")
