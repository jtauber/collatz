"""SplitHorizon (4), (6) and Pi_L omega = 2/3, exactly through depth five (Claude, 1 Jan 2027).
Reuses the independent exact transfer code written for the split-paper review (reviews/claude/split-paper/rows_exact.py).
"""
import sys, pathlib
from fractions import Fraction as F
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "split-paper"))
from rows_exact import rows, lift, up

N = 5
f, t, G, p = rows(N)
M = [sum(x * x for x in f[j]) / 3**j for j in range(N + 1)]

def cellavg(g, k, h):  # Pi_h of a depth-k function, as a depth-h function
    out = [F(0)] * 3**h
    for y, v in enumerate(g): out[y % 3**h] += v
    return [v / 3**(k - h) for v in out]

ok6 = True; ratio_f = []; ratio_G = []
for h in range(0, N + 1):
    for r in range(0, N - h + 1):
        PG = cellavg(G[h + r], h + r, h)
        ok6 &= all(PG[y] <= M[r] * G[h][y] for y in range(3**h))
        if h >= 1:
            Gh = up(G[h], h, h + r); fh = up(f[h], h, h + r)
            ratio_G.append(min(G[h + r][y] / Gh[y] for y in range(3**(h + r)) if Gh[y] > 0))
            ratio_f.append(min(f[h + r][y] / fh[y] for y in range(3**(h + r)) if fh[y] > 0))
            ok6 &= all(G[h + r][y] == 0 for y in range(3**(h + r)) if y % 3 == 0)
print("(6) Pi_h G_{h+r} <= M_r G_h on every cell, h+r <= 5:", ok6)
print("(4) min f_{h+r}/f_h = %.6f, min G_{h+r}/G_h = %.6f over h>=1, h+r<=5" % (float(min(ratio_f)), float(min(ratio_G))))
print("    G_r >= b on units: min over r=1..5 =", "%.6f" % float(min(min(G[r][y] for y in range(3**r) if y % 3) for r in range(1, N + 1))))
# omega = T^L 1_units / t_L has cell average 2/3 on depth-L cells where t_L > 0
for L in range(1, N):
    units = [F(int(y % 3 != 0)) for y in range(3**(N - L))]
    g, k = units, N - L
    for _ in range(L): g = lift(g, k, True); k += 1
    tL = up(t[L], L, N)
    avg = cellavg([g[y] for y in range(3**N)], N, L)
    print("L=%d: Pi_L(T^L 1_units) / t_L = 2/3 on all cells with t_L>0:" % L,
          all(avg[c] == F(2, 3) * t[L][c] for c in range(3**L) if t[L][c] > 0))
