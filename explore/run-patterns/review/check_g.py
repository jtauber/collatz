"""Independent check of dfs.Mf (upper bound on M) and of the bootstrap (g_j, S1LO, S1HI)
with 60-digit Decimal arithmetic, at the real points."""
import sys, json, math
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import dfs
from decimal import Decimal as D, getcontext
getcontext().prec = 80
LN2, LN3 = D(2).ln(), D(3).ln()
def log2(x): return D(x).ln() / LN2
def f(y):  # exact growth bound, log2(3^y/2 + 1/2)
    if y > 200:
        return y * LN3 / LN2 - 1 + (D(3) ** (-y)) / LN2  # upper bound: log2(1+e) <= e/ln2
    return log2((D(3) ** y) / 2 + D(1) / 2)
DEL = LN3 / LN2
TINY = D(2) ** -150      # 3^-y / ln 2 < 2^-150 for y > 100
def M(y, r):
    """sum y_0..y_{r-1}, y_{i+1} = f(y_i); above y = 100, f(y) <= DEL y - 1 + TINY (an upper bound)"""
    t = D(0)
    while r > 0 and y <= 100:
        t += y; y = f(y); r -= 1
    if r <= 0: return t
    ys = (1 - TINY) / (DEL - 1)          # fixed point of z -> DEL z - 1 + TINY
    return t + r * ys + (y - ys) * (DEL ** r - 1) / (DEL - 1)
# 1. Mf >= M on a grid
worst = None
for r in [1, 2, 3, 5, 10, 30, 60, 90, 94, 95]:
    for y in [1, 1.5, 2, 5, 10, 30, 59.9, 60, 60.1, 61, 70, 71.67, 73.34, 75, 77.3, 121.5, 200, 1e3, 1e6, 1e12, 1e18]:
        mf = dfs.Mf(y, r, 1); mx = M(D(y), r)
        rel = (D(mf) - mx) / mx
        if worst is None or rel < worst[0]:
            worst = (rel, y, r)
        assert D(mf) >= mx, (y, r, mf, mx)
print("Mf >= exact M on the grid; least relative slack", f"{float(worst[0]):.3e}", "at y, r =", worst[1:])
# 2. bootstrap, exactly, for every surviving point
surv = json.load(open(os.path.join(HERE, "review/surv.json")))
def ginv(need, r):
    lo, hi = D(0), D(10) ** 25
    if M(hi, r) < need: return hi
    for _ in range(200):
        mid = (lo + hi) / 2
        if M(mid, r) >= need: hi = mid
        else: lo = mid
    return lo
for n, pts in surv.items():
    m = int(n)
    for K, p in pts:
        lam = p * LN2 - K * LN3
        if lam <= 0: continue
        S = dfs.Search(K, p, m)
        if S.bootstrap() is None:
            y1max = log2(D(m) / lam + 1)
            print(f"m={m} K={K:.4e}: dfs says budget alone; exact M(Y1max={float(y1max):.3f}, m) = {float(M(y1max, m)):.6e} vs K = {K:.6e} ->", M(y1max, m) < K)
            continue
        s1max = D(m) / lam + 1
        s1min = 1 / (3 * (lam.exp() - 1))
        for it in range(60):
            y1max = log2(s1max + 1)
            g = {j: ginv(K - M(y1max, j - 1), m + 1 - j) for j in range(2, m + 1)}
            tot = 1 + sum((D(1) if g[j] < 1 else min(D(1), s1max / (D(2) ** g[j] - 1))) if g[j] < 3000 else D(0) for j in range(2, m + 1))
            new = tot / lam
            if new >= s1max * (1 - D(10) ** -40): break
            s1max = new
        badg = [(j, S.g[j], float(g[j])) for j in range(2, m + 1) if D(S.g[j]) > g[j]]
        print(f"m={m} K={K:.4e}: S1LO {S.S1LO} vs exact {float(s1min):.6e} ({'ok' if S.S1LO <= s1min else 'BAD'}); "
              f"S1HI {S.S1HI} vs exact {float(s1max):.6e} ({'ok' if S.S1HI >= s1max else 'BAD'}); "
              f"g_j above exact: {badg[:5]}; g2..g4 dfs {[round(S.g[j], 4) for j in (2, 3, 4)]} exact {[round(float(g[j]), 4) for j in (2, 3, 4)]}")
