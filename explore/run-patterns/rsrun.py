"""Compute the bounds in Python (dfs.Search.bootstrap) and run the Rust search on them."""
import sys, math, subprocess, time
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dfs
BIN = os.path.join(HERE, "rs/target/release/wall")

def params(K, P, m, sig=1):
    S = dfs.Search(K, P, m, sig)
    if S.bootstrap() is None:
        return S, None
    S.y1hi = math.log2(S.S1HI + sig)
    near, far = {}, {}
    for j in range(0, m + 2):
        nr, fr = 0, 0.0
        for i in range(max(j + 1, 2), m + 1):
            if S.g[i] > S.y1hi + 1:
                fr += 2.0 ** (1 - S.g[i]) if S.g[i] < 1000 else 0.0
            else:
                nr += 1
        near[j], far[j] = nr, fr
    out = [repr(float(K)), str(m), str(sig), repr(S.lam), str(S.S1LO), str(S.S1HI), repr(S.EPS),
           repr(S.y1hi), repr(dfs.DELTA), repr(dfs.A15)]
    out += [repr(S.g[j]) for j in range(2, m + 1)]
    for j in range(0, m + 2):
        out += [repr(float(near[j])), repr(far[j])]
    return S, " ".join(out)

def run(K, P, m, sig=1):
    if sig * (P * dfs.LN2 - K * dfs.LN3) <= 0:
        return "Lam <= 0: no cycle at all"
    S, p = params(K, P, m, sig)
    if p is None:
        return "killed by the budget alone"
    res = subprocess.run([BIN], input=p, capture_output=True, text=True)
    return (f"s1 in 2^[{math.log2(S.S1LO):.2f}, {math.log2(S.S1HI):.2f}]: "
            + (res.stdout.strip() or res.stderr.strip()[-300:]))

if __name__ == "__main__":
    a = sys.argv[1:]
    print(run(int(a[0]), int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1))
