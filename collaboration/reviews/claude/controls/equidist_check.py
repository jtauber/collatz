"""Finite look at the arc estimate used in controls.md section 2.

For each weight u in {k-1, k} and each actual mark y mod 8d, compare the fraction
of positive length-m prefixes with z/M in an arc I and mark y with |I|/(8d).
This is only a finite illustration of Paper 4, Theorem 3 (audited); it proves nothing.
Written for the second review; shares no code with controls.py.
Run: python3 -B equidist_check.py
"""
import sys


def barriers(N):
    c, a, p3 = [], 0, 1
    for i in range(N + 1):
        while p3 < (1 << i):
            a += 1
            p3 *= 3
        c.append(a)
    return c


C = barriers(200)
sys.setrecursionlimit(10000)


def run(n, L, K=64):
    k = C[n]
    m = n - L
    d = 2 ** L
    D8 = 8 * d
    lo, hi = k - 1, k
    counts = {u: [[0] * K for _ in range(D8)] for u in (lo, hi)}

    def dfs(j, r, val, A, p3):
        if j == m:
            if A >= lo:
                counts[A][val % D8][(r * K) >> m] += 1
            return
        for b in (0, 1):
            A2 = A + b
            if A2 < C[j + 1] or A2 > hi or A2 + (m - j - 1) < lo:
                continue
            v = (val + b) & 1
            r2 = r + (v << j)
            x = val + p3 * v
            if b:
                dfs(j + 1, r2, (3 * x + 1) >> 1, A2, p3 * 3)
            else:
                dfs(j + 1, r2, x >> 1, A2, p3)
    dfs(0, 0, 0, 0, 1)
    out = []
    for u in (lo, hi):
        tot = sum(sum(row) for row in counts[u])
        worst = 0.0
        for y in range(D8):
            # sup over bin-aligned intervals [a,b) of |count/tot - (b-a)/(K*8d)|
            cum = [0.0]
            for q in range(K):
                cum.append(cum[-1] + counts[u][y][q] / tot - 1.0 / (K * D8))
            worst = max(worst, max(cum) - min(cum))
        out.append((u, tot, worst * D8))
    return out


def verify_small():
    """Cross-check the DFS residues against direct iteration at n=10."""
    n, L = 10, 1
    k, m, d = C[n], n - L, 2
    direct = {}
    for z in range(2 ** m):
        x, A, ok = z, 0, True
        for j in range(m):
            A += x & 1
            x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
            if A < C[j + 1]:
                ok = False
                break
        if ok and A in (k - 1, k):
            direct[z] = (A, x % (8 * d))
    got = {}

    def dfs(j, r, val, A, p3):
        if j == m:
            if A in (k - 1, k):
                got[r] = (A, val % (8 * d))
            return
        for b in (0, 1):
            A2 = A + b
            if A2 < C[j + 1]:
                continue
            v = (val + b) & 1
            r2 = r + (v << j)
            x = val + p3 * v
            dfs(j + 1, r2, (3 * x + 1) >> 1 if b else x >> 1, A2, p3 * 3 if b else p3)
    dfs(0, 0, 0, 0, 1)
    assert got == direct, "DFS residues"
    return len(got)


if __name__ == "__main__":
    print("DFS cross-check at n=10:", verify_small(), "prefixes agree with direct iteration")
    print("columns: n, L, weight u, P_{m,u}, max over marks of sup_I |freq - |I|/(8d)| * 8d")
    for n in (18, 21, 24, 29, 32):
        for L in (1, 2):
            for (u, tot, disc) in run(n, L):
                print(n, L, u, tot, "%.4f" % disc, flush=True)
    print("done")
