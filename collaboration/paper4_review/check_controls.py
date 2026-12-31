"""Claude, 31 Dec 2026. Controls for check_framework.py: a wrong change rule must fail T4, and pairs without a win must exist."""
import random
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_framework as cf  # noqa: E402
n, k = 13, 9
B, Q, contrib, mark = cf.setup(n, k)
M = 2 ** (n - 3); rho = (M * pow(3, -k, 64)) % Q
rnd = random.Random(7)
for w in (1, 3):
    sigma = (3 ** k * w) % 8
    D = cf.votes(Q, B, w, contrib)
    s0 = cf.SUFFIXES[0]
    F = lambda a, x: D[s0][(x + (a + cf.ETA[s0]) * rho) % Q]
    bad = {"sign of sigma": 0, "3Y -> Y": 0}
    for x in rnd.sample(range(Q), 3000):
        if mark[x] is None:
            continue
        Y = mark[x]
        got = [F(a, (x + 1) % Q) - F(a, x) for a in range(64)]
        p1 = [0] * 64; p2 = [0] * 64
        for j in range(8):
            p1[(8 * j - 3 * Y) % 64] += cf.label((j - sigma) % 8) - cf.label(j)
            p2[(8 * j - Y) % 64] += cf.label((j + sigma) % 8) - cf.label(j)
        bad["sign of sigma"] += got != p1
        bad["3Y -> Y"] += got != p2
    nowin = 0; trials = 2000
    for _ in range(trials):
        x = rnd.randrange(Q)
        if not any(max(v) > 0 and min(v) < 0 for v in
                   ([D[s][(x + u * rho) % Q] for s in cf.SUFFIXES] for u in range(64))):
            nowin += 1
    print(f"w={w} sigma={sigma}: wrong rules caught {bad} (must be > 0); endpoints with no win among translates: {nowin}/{trials}")
