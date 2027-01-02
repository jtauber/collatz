"""Exact interval minimum using binary offsets. Run with assertions."""
from itertools import combinations
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
tables = run_path(str(Path(__file__).with_name("occupation.py")))["histograms"](9)
tests = count = 0


def offsets(t, b, u):
    M = 3**(b+1)
    for cuts in combinations(range(1, t), b-1):
        steps = (0,)+cuts+(t,)
        v = [j-i for i, j in zip(steps, steps[1:])]
        d = int(v[0] % 2 == 0)
        v[0] -= d
        N = 0
        for i, e in enumerate(v):
            N = 2**e*N+3**i
        q = 2**t*(3*u-1)-2**d*N+3**b
        h = (-(q//3)*pow(2**t, -1, 3**b)) % 3**b
        a, r = divmod(q+3*h*2**t, M)
        assert not r
        yield a


for b in range(1, 6):
    for t in range(b, 18):
        A = list(offsets(t, b, 0))
        assert len(set(x % 2**t for x in A)) == len(A) == comb(t-1, b-1)
        count += len(A)
    for n in range(b+1, 10):
        M = 3**(n-b-1)
        B = [tables[n-b][3*u-1] for u in range(M)]
        for r in range(3**b):
            target = [min(tables[n][(3*(3**b*z+r+h)-1) % 3**n]
                          for h in range(3**b)) for z in range(M)]
            ans = [999]*M
            # The all-ones prefix alone guarantees a cost <= b+max(B).
            for t in range(b, b+max(B)-min(B)+1):
                if t + min(B) >= max(ans):
                    break
                for a in offsets(t, b, r):
                    ans = [min(y, t+B[(2**t*z+a) % M]) for z, y in enumerate(ans)]
            assert ans == target
            tests += M
print("distinct offsets", count, "cyclic intervals", tests)
