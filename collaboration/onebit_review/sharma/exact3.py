"""Independent exact test of sharma.md (3), the minimum split and both Euler identities.
Steps xi = kappa - A, kappa = log2 3, A in {1..L} with arbitrary positive rational weights
(not a probability law: every identity tested is pathwise). Heights are x*kappa - y, compared exactly."""
from fractions import Fraction as Fr
from collections import defaultdict
import random, sys

def sgn(x, y):           # sign of x*kappa - y, exactly (never 0 unless x == y == 0)
    l, r = 3**max(x, 0) * 2**max(-y, 0), 3**max(-x, 0) * 2**max(y, 0)
    return (l > r) - (l < r)

def tables(w, T):
    L = len(w)
    Bt = [defaultdict(Fr) for _ in range(T + 1)]; Bt[0][0] = Fr(1)
    Qp = [defaultdict(Fr) for _ in range(T + 1)]; Qp[0][0] = Fr(1)   # S_1..S_i > 0, end (i, k)
    Qm = [defaultdict(Fr) for _ in range(T + 1)]; Qm[0][0] = Fr(1)   # -S_1..-S_i > 0
    for i in range(1, T + 1):
        for k0, c in Bt[i-1].items():
            for l in range(1, L + 1): Bt[i][k0 + l] += c * w[l-1]
        for k0, c in Qp[i-1].items():
            for l in range(1, L + 1):
                if sgn(i, k0 + l) > 0: Qp[i][k0 + l] += c * w[l-1]
        for k0, c in Qm[i-1].items():
            for l in range(1, L + 1):
                if sgn(i, k0 + l) < 0: Qm[i][k0 + l] += c * w[l-1]
    return Bt, Qp, Qm

def killed(w, x0, y0, T):  # K_n(a, z) from a = x0*kappa - y0 >= 0; key = k, z = (x0+n, y0+k)
    L = len(w); K = [defaultdict(Fr) for _ in range(T + 1)]; K[0][0] = Fr(1)
    for n in range(1, T + 1):
        for k0, c in K[n-1].items():
            for l in range(1, L + 1):
                if sgn(x0 + n, y0 + k0 + l) >= 0: K[n][k0 + l] += c * w[l-1]
    return K

def run(seed, L, T, starts):
    rnd = random.Random(seed)
    w = [Fr(rnd.randint(1, 9), rnd.randint(1, 9)) for _ in range(L)]
    Bt, Qp, Qm = tables(w, T)
    tests = 0
    for i in range(1, T + 1):                      # Euler identities, both signs
        for k, val in Qp[i].items():
            rhs = sum(Qp[j][v] * Bt[i-j][k-v] for j in range(i) for v in Qp[j] if sgn(i - j, k - v) > 0 and (k - v) in Bt[i-j])
            assert i * val == rhs, ("euler+", i, k); tests += 1
        for k, val in Qm[i].items():
            rhs = sum(Qm[j][v] * Bt[i-j][k-v] for j in range(i) for v in Qm[j] if sgn(i - j, k - v) < 0 and (k - v) in Bt[i-j])
            assert i * val == rhs, ("euler-", i, k); tests += 1
    for x0, y0 in starts:
        assert sgn(x0, y0) >= 0
        K = killed(w, x0, y0, T)
        for n in range(1, T + 1):
            for k, val in K[n].items():
                split = sum(Qm[l][kd] * Qp[n-l][k-kd] for l in range(n + 1) for kd in Qm[l]
                            if sgn(x0 + l, y0 + kd) >= 0 and (k - kd) in Qp[n-l])
                assert val == split, ("split", x0, y0, n, k); tests += 1
                rhs = Fr(0)
                for i in range(n):
                    for kd, cd in Qm[i].items():
                        if sgn(x0 + i, y0 + kd) < 0: continue              # d <= a
                        for j in range(n - i):
                            for kv, cv in Qp[j].items():
                                if sgn(x0 + n - j, y0 + k - kv) < 0: continue  # v <= z
                                rhs += cd * cv * Bt[n-i-j].get(k - kd - kv, 0)
                assert n * val == rhs, ("(3)", x0, y0, n, k); tests += 1
    return tests

if __name__ == "__main__":
    total = 0
    for seed, L, T, starts in [(1, 4, 9, [(0, 0), (1, 1), (2, 3), (0, -1), (-2, -4)]),
                               (2, 6, 8, [(0, 0), (3, 4), (5, 7), (1, 0)]),
                               (3, 3, 11, [(0, 0), (1, 1), (4, 6)])]:
        t = run(seed, L, T, starts); total += t
        print(f"seed {seed}: steps 1..{L}, up to {T} steps, starts {starts}: {t} exact identities hold")
    print("PASS", total)
