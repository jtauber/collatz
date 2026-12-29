import sys, json
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import dfs
K, P, m, path = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
S = dfs.Search(K, P, m); print(S.run(), "dfs checked", len(S.checked))
mine = set(json.load(open(path)))
print("independent candidates", len(mine), "; not checked by dfs:", sorted(mine - S.checked)[:20])
print("dfs-only (dfs looser):", len(S.checked - mine))
def T(n): return n >> 1 if n & 1 == 0 else (3 * n + 1) >> 1
for s in sorted(mine - S.checked)[:5]:
    x = s; runs = []
    for _ in range(4):
        k = 0
        while x & 1: x = T(x); k += 1
        l = 0
        while x & 1 == 0: x = T(x); l += 1
        runs.append((k, l))
    print("  ", s, runs)
