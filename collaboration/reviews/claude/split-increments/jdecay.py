"""Decay of the truncated differences in (10)-(11), binary64. Claude review code.

Uses the transfer in orbit_scores.py. Run from this folder: python3 -B jdecay.py
"""
import sys
sys.path.insert(0, '.')
import orbit_scores as O
from math import fsum
N = 11
f = [1.0]; tails = [[1.0]]; rows = {0: [[1.0]]}
for n in range(1, N+1):
    f = O.transfer(f, 1, False)
    tails = [[x*x for x in f]] + [O.transfer(t, 2, False) for t in tails]
    rows[n] = [[max(0.0, a-b) for a, b in zip(tails[i], tails[i+1])] for i in range(n)] + [tails[n]]
def L(col, d): return sum(sorted(col, reverse=True)[:d])
def proj(rr, h):
    n = len(rr)-1; m = 3**h; k = 3**(n-h)
    return [[fsum(row[x::m])/k for x in range(m)] for row in rr]
def J(n, h, d, j, P, PP):
    m = 3**h
    A = [L([P[i][x] for i in range(j+1)], d) for x in range(m)]
    if j == 0: return A
    g = [L([PP[i][y] for i in range(j)], d) for y in range(3**(h-1))]
    B = O.transfer(g, 2, False)
    return [a-b for a, b in zip(A, B)]
print("full depth: int|J_j - J_{j-1}| at j = n-1 and j = n, for n = 4..11")
for d in (1, 2, 3, 5):
    out = []
    for n in range(4, N+1):
        P = rows[n]; PP = rows[n-1]
        Js = {j: J(n, n, d, j, P, PP) for j in (n-2, n-1, n)}
        a = fsum(abs(x-y) for x, y in zip(Js[n-1], Js[n-2]))/3**n
        b = fsum(abs(x-y) for x, y in zip(Js[n], Js[n-1]))/3**n
        out.append(f"{a:.3f}/{b:.3f}")
    print(f" d={d}:", " ".join(out))
print("fixed j, growing n (uniformity in n), d=3: int|J_j - J_{j-1}| for j=4..8 and n = j+1..11")
for j in range(4, 9):
    out = []
    for n in range(j+1, N+1):
        P = rows[n]; PP = rows[n-1]
        a = fsum(abs(x-y) for x, y in zip(J(n, n, 3, j, P, PP), J(n, n, 3, j-1, P, PP)))/3**n
        out.append(f"{a:.4f}")
    print(f" j={j}:", " ".join(out))
print("(11) at full depth: int|J - J_{h-1}| for h = 2..11, d = 1, 2, 3, 5")
for d in (1, 2, 3, 5):
    out = []
    for h in range(2, N+1):
        P = rows[h]; PP = rows[h-1]
        a = fsum(abs(x-y) for x, y in zip(J(h, h, d, h, P, PP), J(h, h, d, h-1, P, PP)))/3**h
        out.append(f"{a:.4f}")
    print(f" d={d}:", " ".join(out))
