"""Independent check of the reduction in SuffixCertificate.md section 1.

Written from the note's statements, without the author's code. Everything is
computed by iterating T(x) = x/2 or (3x+1)/2 on actual integers.

Part A (exhaustive, small): for several (prefix length L0, n, N), every
translate in a list, every cell (a, w) and every label v, the brute-force
count of sources in the cell with continuation v equals the number of
admissible prefixes u with X_u in the predicted arc. Also checks the phase
identity Z_u = X_u/2^N + C_u/(3^a 2^N) and the per-bit form of Z_u.

Part B (random, full scale): N = 517, L0 = 86, several n, random admissible
86-bit prefixes, random w, random translates up to 2^700. The actual source
in the translate is found and iterated 517 steps.

Run: python3 -B reduction_check.py
"""
import random
from fractions import Fraction as F
from itertools import product


def T(x):
    return (3*x+1)//2 if x & 1 else x//2


def word_of(x, m):
    bits = []
    for _ in range(m):
        bits.append(x & 1)
        x = T(x)
    return tuple(bits), x


def lift(bits):
    """The residue mod 2^len(bits) whose first parities are bits.

    Built bit by bit, choosing between the two lifts by iterating T.
    """
    x = 0
    for j, b in enumerate(bits):
        if word_of(x, j+1)[0][j] != b:
            x += 1 << j
        assert word_of(x, j+1)[0] == tuple(bits[:j+1])
    return x


def affine_constant(bits):
    """C with 2^L T^L x = 3^a x + C, read off from one representative."""
    x = lift(bits)
    _, y = word_of(x, len(bits))
    a = sum(bits)
    C = (y << len(bits)) - 3**a*x
    # The same constant for another representative.
    x2 = x + (1 << len(bits))*7
    _, y2 = word_of(x2, len(bits))
    assert (y2 << len(bits)) - 3**a*x2 == C
    return C


def phase_direct(C, a, N):
    m = 3**a
    return F(C*pow(2, -N, m) % m, m)


def phase_per_bit(bits, N):
    z, k = F(0), 0
    for i, b in enumerate(bits):
        if b:
            m = 3**(k+1)
            z += F(pow(2, i-N, m), m)
            k += 1
    return z - (z.numerator//z.denominator)


def frac(q):
    return q - (q.numerator//q.denominator)


def admissible(bits, C0):
    """Even-date tests 2^j < C0 (1+j)^2 3^{a_j} for j = 2, 4, ..., len."""
    k = 0
    for j, b in enumerate(bits, 1):
        k += b
        if j % 2 == 0 and not F(2**j) < C0*(1+j)**2*3**k:
            return False
    return True


def part_a():
    cases = cells = labels = 0
    configs = [(6, 10, 13, F(1, 2)), (8, 12, 16, F(1, 2)), (8, 13, 15, F(1, 2)),
               (6, 9, 14, F(1, 4)), (10, 14, 17, F(1, 2)), (4, 4, 9, F(1, 2))]
    for L0, n, N, C0 in configs:
        s = N-n
        H = 1 << s
        table = {}
        for x in range(1 << N):
            table[word_of(x, N)[0]] = x
        assert len(table) == 1 << N
        pref = [u for u in product((0, 1), repeat=L0) if admissible(u, C0)]
        X, Z, A = {}, {}, {}
        for u in pref:
            a = sum(u)
            C = affine_constant(u)
            assert 0 <= C < 3**a*2**L0
            Xu = -C*pow(3, -a, 1 << N) % (1 << N)
            # X_u is the residue of the 2-adic source with T^L0 x = 0.
            assert word_of(Xu, L0)[0] == u
            Zu = phase_direct(C, a, N)
            assert Zu == phase_per_bit(u, N)
            corr = frac(Zu - F(Xu, 1 << N))
            assert 0 <= corr < F(1, 2**(N-L0)) and corr == F(C, 3**a*2**N)
            X[u], Z[u], A[u] = Xu, Zu, a
        rng = random.Random(L0*1000+n)
        translates = [0, 1, (1 << n)-1, (1 << N)-3, rng.randrange(1 << 40),
                      rng.randrange(1 << 70)]
        for x0 in translates:
            tally = {}
            where = {}
            for x in range(x0, x0+(1 << n)):
                bits = word_of(x, N)[0]
                u, w, v = bits[:L0], bits[L0:n], bits[n:]
                if u not in X:
                    continue
                key = (A[u], w)
                tally.setdefault(key, {}).setdefault(v, 0)
                tally[key][v] += 1
                where[(u, w)] = (x, v)
            for (a, w), dist in tally.items():
                cells += 1
                us = [u for u in pref if A[u] == a]
                assert sum(dist.values()) == len(us)
                Uw0 = table_lift(w+(0,)*s, table, N)
                K = (1 << L0)*pow(3, -a, 1 << N)*Uw0 % (1 << N)
                kw = a+sum(w)
                for u in us:
                    x, v = where[(u, w)]
                    Lv = table_lift(v, table, N) * pow(3, -kw, H) % H
                    assert (X[u]+K+(Lv << n)) % (1 << N) == x % (1 << N)
                    cases += 1
                for v in product((0, 1), repeat=s):
                    labels += 1
                    Lv = table_lift(v, table, N) * pow(3, -kw, H) % H
                    # Discrete arc for X_u: x0 - K - 2^n L_v + j, j < 2^n.
                    start = (x0-K-(Lv << n)) % (1 << N)
                    pred = sum(1 for u in us
                               if (X[u]-start) % (1 << N) < (1 << n))
                    assert pred == dist.get(v, 0), (L0, n, N, x0, a, w, v)
                    # Half-step real arc, enlarged on the right, contains Z_u.
                    lo = F(2*start-1, 2 << N)
                    for u in us:
                        if (X[u]-start) % (1 << N) < (1 << n):
                            off = frac(Z[u]-lo)
                            assert off < F(1, H)+F(1, 2**(N-L0))
                # Distinct labels.
                assert len({table_lift(v, table, N)*pow(3, -kw, H) % H
                            for v in product((0, 1), repeat=s)}) == H
    print("Part A:", cases, "source identities,", cells, "cells,", labels,
          "label counts matched exactly")


def table_lift(z, table, N):
    """U_z from the exhaustive table: residue mod 2^|z| with first parities z."""
    m = len(z)
    if m == 0:
        return 0
    # Every residue mod 2^N lifts some residue mod 2^m; find one by the bit lift
    # and confirm against the exhaustive table.
    x = lift(z)
    assert table[word_of(x, N)[0]] % (1 << m) == x
    return x


def part_b(samples=40):
    N, L0 = 517, 86
    rng = random.Random(20261231)
    C0 = 4096
    done = 0
    for n in [86, 87, 300, 504, 510, 512, 515, 516]:
        s = N-n
        H = 1 << s
        for _ in range(samples//8):
            while True:
                u = tuple(int(rng.random() < 0.64) for _ in range(L0))
                if admissible(u, C0):
                    break
            a = sum(u)
            w = tuple(rng.randrange(2) for _ in range(n-L0))
            x0 = rng.randrange(1 << 700)
            r = lift(u+w)
            x = x0+((r-x0) % (1 << n))
            bits, _ = word_of(x, N)
            assert bits[:n] == u+w
            v = bits[n:]
            C = affine_constant(u)
            assert 0 <= C < 3**a*2**L0
            Xu = -C*pow(3, -a, 1 << N) % (1 << N)
            K = (1 << L0)*pow(3, -a, 1 << N)*lift(w+(0,)*s) % (1 << N)
            Lv = lift(v)*pow(3, -(a+sum(w)), H) % H
            assert (Xu+K+(Lv << n)) % (1 << N) == x % (1 << N), "identity"
            # Every other label falls outside the translate.
            for L in [Lv]+[rng.randrange(H) for _ in range(20)]:
                cand = (Xu+K+(L << n)) % (1 << N)
                inside = (cand-x0) % (1 << N) < (1 << n)
                assert inside == (L == Lv)
            Zu = phase_direct(C, a, N)
            assert Zu == phase_per_bit(u, N)
            corr = frac(Zu-F(Xu, 1 << N))
            assert 0 <= corr < F(1, 2**431)
            done += 1
    print("Part B:", done, "random full-scale sources (N=517) checked exactly")


if __name__ == "__main__":
    part_a()
    part_b()
