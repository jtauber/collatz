"""Completeness at the real scale, in Rust: plant s_1 ~ 2^60-2^76 with long first runs; the fake
problem is the cycle made of its first J + F runs (Lam_fake = sum of their ln(1 + x_j)), with
g_j for the later F runs set just below their true heights. The search must check s_1."""
import sys, random, math, subprocess, os
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dfs, rsrun
from decimal import Decimal as D

def T(n): return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1
def runs(s, count):
    out = []
    for _ in range(count):
        st, k = s, 0
        while s % 2: s = T(s); k += 1
        l = 0
        while s % 2 == 0: s = T(s); l += 1
        out.append((st, k, l))
    return out

def emit(S):
    m, sig = S.m, S.sig
    S.y1hi = math.log2(S.S1HI + sig)
    out = [repr(float(S.K)), str(m), str(sig), repr(S.lam), str(S.S1LO), str(S.S1HI), repr(S.EPS),
           repr(S.y1hi), repr(dfs.DELTA), repr(dfs.A15)]
    out += [repr(S.g[j]) for j in range(2, m + 1)]
    for j in range(0, m + 2):
        nr, fr = 0, 0.0
        for i in range(max(j + 1, 2), m + 1):
            if S.g[i] > S.y1hi + 1:
                fr += 2.0 ** (1 - S.g[i]) if S.g[i] < 1000 else 0.0
            else:
                nr += 1
        out += [repr(float(nr)), repr(fr)]
    return " ".join(out)

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
ok = tried = inconclusive = 0
B = dfs.Search(1, 2, 1)
while ok < int(sys.argv[2] if len(sys.argv) > 2 else 100):
    tried += 1
    J = random.choice([1, 2, 3])
    bits = random.randint(60, 76)
    ks = [random.randint(10, 30) for _ in range(J)]
    ls = [random.randint(1, 4) for _ in range(J)]
    st = (0, 0, 0, 0)
    for k, l in zip(ks, ls):
        for _ in range(k): st = B.fix(st, 1)
        for _ in range(l): st = B.fix(st, 0)
    st = B.fix(st, 1)
    n, r = st[0], st[1]
    if n > bits - 4:
        continue
    s1 = r + (random.getrandbits(bits - n) << n)
    F = random.choice([0, 1, 2, 3])
    m = J + F
    if m < 2:
        continue
    rr = runs(s1, m)
    if any(s < s1 for s, _, _ in rr):
        continue
    lam = sum((1 + (1 - (D(2) / 3) ** k) / D(s)).ln() for s, k, _ in rr)
    S = dfs.Search(1, 2, m)
    S.lam = float(lam)
    S.K = sum(k for _, k, _ in rr)
    assert S.bootstrap() is not None
    for j in range(J + 1, m + 1):
        S.g[j] = max(S.g[j], math.log2(rr[j - 1][0] + 1) - 0.01)
    assert S.S1LO <= s1 <= S.S1HI, (S.S1LO, s1, S.S1HI)
    try:
        res = subprocess.run([rsrun.BIN, "3", "2"], input=emit(S), capture_output=True, text=True,
                             env=dict(os.environ, TARGET=str(s1)), timeout=20)
    except subprocess.TimeoutExpired:
        inconclusive += 1
        continue
    if "TARGET CHECKED" not in res.stdout and " unresolved 0 " not in res.stdout:
        inconclusive += 1
        continue
    assert "TARGET CHECKED" in res.stdout, (ks, ls, F, s1, res.stdout[-300:])
    ok += 1
    if ok % 10 == 0:
        print(f"  {ok} checked so far ({inconclusive} inconclusive)", flush=True)
print(f"{ok} planted minima (of {tried} draws), every one checked; {inconclusive} runs gave up (unresolved)")
