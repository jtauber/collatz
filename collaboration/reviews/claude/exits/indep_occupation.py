"""Independent check of exits.md section 6: M = max(M_n, V) on [1, Y].

M(y): largest gain of any path ending at odd y, empty path included
      (forward orbits of all odd x <= y, first visits only).
M_n(y): the same over paths of at most n = floor(log_3 Y) odd steps, found
      by depth-first search of the integer inverse map from y (no barrier).
V(y): largest g_j(x) with x eligible, j >= 1, S^j x = y and g_i(x) > 1 for
      all 1 <= i <= j (forward, paths may leave [1, Y]).
Written without reusing exits.py. Standard library only; writes nothing.
"""
import time
from fractions import Fraction as F

import indep_forward as fw


def log3floor(Y):
    return fw.log3floor(Y)


def M_short(y, n):
    """Best gain over inverse words of length <= n at y (empty word: 1)."""
    best = F(1)
    stack = [(y, 0, F(1))]
    while stack:
        z, k, g = stack.pop()
        if k == n or z % 3 == 0:
            continue
        rest = F(3, 2) ** (n - k - 1)   # most that later letters can add
        l = 1
        while g * F(3, 2 ** l) * rest > best:
            t = (z << l) - 1
            if t % 3 == 0:
                g2 = g * F(3, 2 ** l)
                if g2 > best:
                    best = g2
                stack.append((t // 3, k + 1, g2))
            l += 1
    return best


def full_and_V(Y, elig):
    M, V = {}, {}
    for x in range(1, Y + 1, 2):
        z, g, live, j = x, F(1), elig[x], 0
        seen = set()
        while z not in seen:
            seen.add(z)
            if z <= Y and g > M.get(z, 0):
                M[z] = g
            if live and j >= 1 and z <= Y and g > V.get(z, 0):
                V[z] = g
            z, v = fw.odd_step(z)
            g *= F(3, 2 ** v)
            j += 1
            live = live and g > 1
    return M, V


def main():
    t0 = time.time()
    Ymax = 19683
    elig = [False] + [fw.eligible(x) for x in range(1, Ymax + 1)]
    print("Y  n  positive V  mean M  mean V")
    for Y in (80, 81, 82, 729, 2187, 6561, 19683):
        n = log3floor(Y)
        M, V = full_and_V(Y, elig)
        N = (Y + 1) // 2
        assert len(M) == N
        for y in range(1, Y + 1, 2):
            mn = M_short(y, n)
            v = V.get(y, F(0))
            assert M[y] == max(mn, v), (Y, y, M[y], mn, v)
            for R in (1, 2, 5, 17, 100):
                lhs = max(M[y] - R, 0) - v
                assert -min(v, R) <= lhs <= max(mn - R, 0)
        meanM = sum(M.values(), F(0)) / N
        meanV = sum(V.values(), F(0)) / N
        print(Y, n, len(V), f"{float(meanM):.10f}", f"{float(meanV):.10f}",
              f"({time.time()-t0:.1f} s)")


if __name__ == "__main__":
    main()
