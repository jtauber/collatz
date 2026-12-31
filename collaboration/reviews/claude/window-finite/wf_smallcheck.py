"""Small-scale checks of the logic of window-finite.md, Sections 2.1-2.2.

Part A: brute-force Y_a(h) over all admissible 18-bit prefixes, computing
        Z_u = [C_u 2^-N]_{3^a}/3^a from C_u obtained by iterating the affine
        maps, and compare with the C column recursion (wf_fourier dump).
Part B: end-to-end check with actual iterates of T on translated intervals:
        the parity map is a bijection; for a fixed observation (a, w) every
        admissible prefix u occurs exactly once; the continuation v of the
        start with prefix uw is v exactly when X_u/2^N lies in the arc of 2^n
        grid points determined by (x0, w, v); and Z_u - X_u/2^N lies in
        [0, 2^(L-N)).
"""
import cmath
import random
import sys
from fractions import Fraction as Fr
from itertools import product

sys.path.insert(0, ".")
from wf_table import small_lowr  # only the artificial barrier for Part A


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def parities(x, m):
    out = []
    for _ in range(m):
        out.append(x & 1)
        x = T(x)
    return tuple(out)


def affine_c(word):
    """2^m T^m x = 3^k x + c for x with parity prefix `word`."""
    c = 0
    for i, b in enumerate(word):
        if b:
            c = 3 * c + 2**i
    return c


def part_a(dumpfile, L=18, N=47, H=64):
    lowr = small_lowr(L)
    Y = {}
    count = {}
    for u in product((0, 1), repeat=L):
        J = 0
        ok = True
        for t in range(1, L + 1):
            J += u[t - 1]
            if J < lowr[t]:
                ok = False
                break
        if not ok:
            continue
        a = J
        C = affine_c(u)
        M = 3**a
        Z = Fr(C * pow(2**N, -1, M) % M, M)
        X = (-C * pow(3**a, -1, 2**N)) % 2**N
        diff = Z - Fr(X, 2**N)
        diff -= int(diff) if diff >= 0 else int(diff) - 1  # reduce mod 1
        assert 0 <= diff < Fr(1, 2**(N - L)), "phase correction range"
        assert diff == Fr(C, M * 2**N), "correction equals C/(3^a 2^N)"
        count[a] = count.get(a, 0) + 1
        z = float(Z)
        for h in range(1, H + 1):
            Y[(h, a)] = Y.get((h, a), 0) + cmath.exp(2j * cmath.pi * h * z)
    worst = 0.0
    n = 0
    with open(dumpfile) as f:
        for line in f:
            if not line.startswith("Y "):
                continue
            _, h, a, re, im = line.split()
            h, a = int(h), int(a)
            got = complex(float(re), float(im))
            want = Y.get((h, a), 0)
            worst = max(worst, abs(got - want) / max(1, count.get(a, 1)))
            n += 1
    print("Part A: %d (h, a) pairs, %d prefixes, max |C - brute|/P_a = %.3e"
          % (n, sum(count.values()), worst))
    assert n == H * len(count) and worst < 1e-9


def part_b(trials=4, n=14, L=6, s=3, seed=1):
    rng = random.Random(seed)
    N = n + s
    # residue of each parity word, built by direct iteration (no formula)
    res = {m: {} for m in (s, n - L + s, N)}
    for m in res:
        for r in range(2**m):
            res[m][parities(r, m)] = r
    lowr = [0] * (n + 1)
    for t in range(1, n + 1):
        lowr[t] = next(J for J in range(t + 1) if 2**t < 6 * (1 + min(t, n - t)) * 3**J)
    dates_prefix = [t for t in range(2, L + 1, 2)]
    dates_after = list(range(L + 1, n + 1))
    cases = 0
    for trial in range(trials):
        x0 = rng.choice([0, 5, 2**20 + 12345, 10**30 + 7, rng.randrange(2**60)])
        seen = set()
        groups = {}
        for x in range(x0, x0 + 2**n):
            b = parities(x, N)
            seen.add(b[:n])
            J = [0]
            for bit in b[:n]:
                J.append(J[-1] + bit)
            if any(J[t] < lowr[t] for t in dates_prefix + dates_after):
                continue
            u, w, v = b[:L], b[L:n], b[n:]
            a = J[L]
            groups.setdefault((a, w), []).append((u, v, x))
        assert len(seen) == 2**n, "parity bijection"
        # admissible prefixes of each weight
        Pset = {}
        for u in product((0, 1), repeat=L):
            J = 0
            ok = True
            for t in range(1, L + 1):
                J += u[t - 1]
                if t in dates_prefix and J < lowr[t]:
                    ok = False
            if ok:
                Pset.setdefault(sum(u), set()).add(u)
        for (a, w), items in groups.items():
            us = [it[0] for it in items]
            assert len(us) == len(set(us)) and set(us) == Pset[a], "all P_a prefixes once"
            kw = sum(w)
            for u, v, x in items:
                C = affine_c(u)
                X = (-C * pow(3**a, -1, 2**N)) % 2**N
                for vv in product((0, 1), repeat=s):
                    const = (2**L * pow(3**a, -1, 2**N) * res[n - L + s][w + (0,) * s]
                             + 2**n * pow(3**(a + kw), -1, 2**N) * res[s][vv]) % 2**N
                    # (2.2): U_{uwv} = X_u + const
                    assert (X + const) % 2**N == res[N][u + w + vv], "(2.2)"
                    # arc test: X lies in {x0 + t - const : 0 <= t < 2^n} mod 2^N
                    in_arc = (X + const - x0) % 2**N < 2**n
                    assert in_arc == (vv == v), "arc test"
                    cases += 1
    print("Part B: %d (start, continuation) cases on %d translates: all passed"
          % (cases, trials))


if __name__ == "__main__":
    part_a(sys.argv[1])
    part_b()
