"""Claude's independent exact test of sharp.md (4), written without reading sharp.py.

Heights live on the lattice i*kappa - s (i ones after s steps, kappa = log2 3).
Positivity i*kappa - s >= 0 is tested exactly as 3**i >= 2**s.  Steps: a one
(weight wp) raises i; a zero (weight wq) leaves i.  Both walks use the same
weights, so tail swapping preserves weight.  g is an arbitrary integer terminal
weight and G = K_t g plays the role of the harmonic function h.
"""
import random
from collections import defaultdict

def pos(i, s):
    return 3**i >= 2**s

def kernel(i0, s0, t, wp, wq):
    row = {i0: 1}
    for s in range(s0 + 1, s0 + t + 1):
        new = defaultdict(int)
        for i, w in row.items():
            for j, x in ((i + 1, wp), (i, wq)):
                if pos(j, s):
                    new[j] += w * x
        row = new
    return row

def pair(iu, iv, s0, t, wp, wq, strict=True):
    row = {(iu, iv): 1}
    for s in range(s0 + 1, s0 + t + 1):
        new = defaultdict(int)
        for (a, b), w in row.items():
            for a2, xa in ((a + 1, wp), (a, wq)):
                if not pos(a2, s):
                    continue
                for b2, xb in ((b + 1, wp), (b, wq)):
                    if not pos(b2, s):
                        continue
                    if (a2 < b2) if strict else (a2 <= b2):
                        new[(a2, b2)] += w * xa * xb
        row = new
    return row

def run(seed, variant):
    rng = random.Random(seed)
    tests = fails = negative_nonzero = 0
    for _ in range(160):
        wp, wq = rng.randint(1, 9), rng.randint(1, 9)
        s0 = rng.randint(0, 9); t = rng.randint(1, 14)
        starts = [i for i in range(0, s0 + 2) if pos(i, s0)]
        if len(starts) < 2:
            continue
        iu, iv = sorted(rng.sample(starts, 2))
        ends = range(0, s0 + t + 2)
        g = {y: rng.randint(-20, 20) for y in ends}
        Ku, Kv = kernel(iu, s0, t, wp, wq), kernel(iv, s0, t, wp, wq)
        Gu = sum(w * g[y] for y, w in Ku.items()); Gv = sum(w * g[y] for y, w in Kv.items())
        P = pair(iu, iv, s0, t, wp, wq, strict=(variant != "nonstrict"))
        for z in ends:
            if not pos(z, s0 + t):
                continue
            lhs = Ku.get(z, 0) * Gv - Gu * Kv.get(z, 0)
            plus = sum(g[y] * P.get((z, y), 0) for y in ends if y > z)
            minus = sum(g[y] * P.get((y, z), 0) for y in ends if y < z)
            rhs = plus - (0 if variant == "no-negative" else minus)
            tests += 1; negative_nonzero += minus != 0; fails += lhs != rhs
    return tests, negative_nonzero, fails

if __name__ == "__main__":
    for variant in ("as stated", "no-negative", "nonstrict"):
        T = N = F = 0
        for seed in range(6):
            a, b, c = run(seed, variant); T += a; N += b; F += c
        print(f"{variant:12s} tests {T}  with nonzero negative term {N}  failures {F}")
