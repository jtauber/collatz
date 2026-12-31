"""Cross-check pass/fail of rowgmp (ref and chain) against the verbatim Python `pairs`."""
import random, subprocess, json, sys
from pairs_ref import passes
from extend_table import hmin_w1

EXE = "./rowgmp"
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
n = mism = 0
npass = 0
cases = []
for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 400):
    B = random.choice([random.randint(3, 300), random.randint(300, 5000), random.randint(5000, 60000)])
    g = random.choice([1, 2, 3, 5, 8, 16, 32, 32, 32, 64, 128])
    if g > B:
        continue
    lo, _ = hmin_w1(B, g)
    H = max(B+1, lo + random.randint(-5, 60))
    cases.append((B, H, g))
for B, H, g in cases:
    p = passes(B, H, g)
    r = json.loads(subprocess.run([EXE, "ref", str(B), str(H), str(g)], capture_output=True, text=True).stdout)["pass"]
    c = json.loads(subprocess.run([EXE, "chain", str(B), str(H), str(g)], capture_output=True, text=True).stdout)["pass"]
    n += 1
    npass += p
    if not (p == r == c):
        mism += 1
        print("MISMATCH", B, H, g, p, r, c)
print(f"{n} cases, {npass} passing, {mism} mismatches")
