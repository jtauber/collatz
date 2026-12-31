"""Negative controls for exact3.py: each altered identity must fail somewhere."""
import sys; sys.path.insert(0, sys.argv[1])
from exact3 import sgn, tables, killed, Fr
import random
def rhs3(w, x0, y0, n, k, Bt, Qp, Qm, strict_d=False, strict_v=False):
    tot = Fr(0)
    for i in range(n):
        for kd, cd in Qm[i].items():
            s = sgn(x0 + i, y0 + kd)
            if s < 0 or (strict_d and s == 0): continue
            for j in range(n - i):
                for kv, cv in Qp[j].items():
                    s2 = sgn(x0 + n - j, y0 + k - kv)
                    if s2 < 0 or (strict_v and s2 == 0): continue
                    tot += cd * cv * Bt[n-i-j].get(k - kd - kv, 0)
    return tot
rnd = random.Random(1); w = [Fr(rnd.randint(1, 9), rnd.randint(1, 9)) for _ in range(4)]
Bt, Qp, Qm = tables(w, 9)
fails = {"strict d<a": 0, "strict v<z": 0, "factor n+1": 0}; checked = 0
for x0, y0 in [(0, 0), (1, 1), (-2, -4), (0, -1)]:
    K = killed(w, x0, y0, 9)
    for n in range(1, 10):
        for k, val in K[n].items():
            checked += 1
            fails["strict d<a"] += n * val != rhs3(w, x0, y0, n, k, Bt, Qp, Qm, strict_d=True)
            fails["strict v<z"] += n * val != rhs3(w, x0, y0, n, k, Bt, Qp, Qm, strict_v=True)
            fails["factor n+1"] += (n + 1) * val != rhs3(w, x0, y0, n, k, Bt, Qp, Qm)
print(checked, "cases;", fails)
assert all(fails.values()), "a control did not fail"
print("controls fail as they should")
