"""Brute-force cross-check of the method in anc.c (review sanity check).

For y <= 4000: m(y) by testing every start's orbit, M(y) by following every
start for 400 shortcut steps with exact rational gains (this passes through
the 1-2 cycle).  Compared with the dip-stopped walks used in anc.c and
finite.py.  Also lists the targets where {W > B} and {M >= B} differ for some
integer B in [2, 64], with their least ancestors (cf. threshold.md (1)).
Run from this folder:  python3 -B brute.py
"""

from fractions import Fraction as Fr
import finite

N = 4000
T = finite.T

orbits = {}
for x in range(1, N + 1):
    s, v = {x}, x
    for _ in range(400):
        v = T(v)
        s.add(v)
    orbits[x] = s
m_brute = [0] + [min(x for x in range(1, y + 1) if y in orbits[x]) for y in range(1, N + 1)]
m_walk = finite.least_ancestors(N, T)
print("m mismatches (brute vs walk):", sum(m_brute[y] != m_walk[y] for y in range(1, N + 1)))

M_brute = [Fr(1)] * (N + 1)
M_walk = [Fr(1)] * (N + 1)
for x in range(1, N + 1):
    v, K, n = x, 0, 0
    for _ in range(400):
        K += v % 2
        v = T(v)
        n += 1
        if v <= N:
            M_brute[v] = max(M_brute[v], Fr(3 ** K, 2 ** n))
    v, K, n = x, 0, 0
    while True:
        K += v % 2
        v = T(v)
        n += 1
        if v <= x:
            break
        if v <= N:
            M_walk[v] = max(M_walk[v], Fr(3 ** K, 2 ** n))
print("M mismatches (brute vs walk):", sum(M_brute[y] != M_walk[y] for y in range(1, N + 1)))
print("M <= W violations (exact):", sum(M_brute[y] * m_brute[y] > y for y in range(1, N + 1)))
dis = sorted({y for B in range(2, 65) for y in range(1, N + 1)
              if (B * m_brute[y] < y) != (M_brute[y] >= B)})
print("targets <= 4000 where W > B and M >= B differ for some B in 2..64:", len(dis))
print("  their least ancestors:", sorted({m_brute[y] for y in dis}))
