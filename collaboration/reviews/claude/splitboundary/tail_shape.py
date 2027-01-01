"""Shape of the upper tail P_n(z) = Pr(C_n >= ceil(d_n) + z) from the archived histograms (SplitConverse/counts.txt).
Run: python3 -I -B tail_shape.py"""
import math
from collections import Counter, defaultdict
from pathlib import Path
root = Path(__file__).resolve().parents[3]
full = defaultdict(Counter)
for row in (root / "SplitConverse/counts.txt").read_text().splitlines()[1:]:
    n, s, count = map(int, row.split()[:3]); full[n][s] = count
lo, hi = 1.5, 1.7
for _ in range(200):
    a = (lo + hi) / 2
    if a * math.log(a) - (a - 1) * math.log(a - 1) < math.log(3): lo = a
    else: hi = a
theta = math.log(a / (a - 1)); beta = 3 / (2 * theta)
print(f"theta = {theta:.4f}, exp(-theta) = {math.exp(-theta):.4f}")
print(" n   ceil(d_n)   P_n(z) for z = 0, 1, 2, ...   (then ratios P(z+1)/P(z))")
for n in (8, 10, 12, 14, 16):
    d = math.ceil(a * n + beta * math.log(n + 1)); U = 2 * 3 ** (n - 1)
    P = [sum(v for c, v in full[n].items() if c >= d + z) / U for z in range(0, 9)]
    P = [p for p in P if p > 0]
    print(f"{n:2d}   {d:3d}   " + " ".join(f"{p:.2e}" for p in P))
    print("            " + " ".join(f"{P[i+1]/P[i]:.3f}" for i in range(len(P) - 1)))
