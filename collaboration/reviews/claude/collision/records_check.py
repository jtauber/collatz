"""Independent exact check of the record decomposition statements in
collision/manuscript.md (sections 3.2, 4 and 8), written from the text.

Records are enumerated FORWARD: every composition (e_1..e_k) with
2^{d_k} < 3^k is generated and the record test A_k > A_i (all i<k) is
applied directly.  (The supplement builds records backwards by prepending.)
The coefficient q_r(t) of (15) is computed by a forward dynamic program on
the tilted walk.  Inner products <L_a u, L_b v> are evaluated in closed form
for test functions u, v of the first ternary digit.
"""
from fractions import Fraction as Q
from functools import lru_cache
from collections import defaultdict
import math
import sys
import time

N = 11


def records(k):
    """All records of length k as (word, d_k, A, B)."""
    if k == 0:
        return [((), 0, Q(1), Q(0))]
    dmax = max(d for d in range(2 * k + 2) if 2 ** d < 3 ** k)
    out = []

    def rec(prefix, d):
        i = len(prefix)
        if i == k:
            if d > dmax:
                return
            A = [Q(1)]
            dd = 0
            for e in prefix:
                dd += e
                A.append(Q(3 ** len(A), 2 ** dd))
            if all(A[k] > A[j] for j in range(k)):
                out.append((tuple(prefix), d, A[k], sum(A[1:], Q(0)) / 3))
            return
        for e in range(1, dmax - d - (k - i - 1) + 1):
            rec(prefix + [e], d + e)

    rec([], 0)
    return out


def res(x, mod):
    """3-adic residue of a rational with denominator prime to 3."""
    return x.numerator * pow(x.denominator, -1, mod) % mod


def ip(a, b, u, v):
    """<L_a u, L_b v> for |a| <= |b|, u, v functions of the first ternary digit."""
    wa, da, Aa, Ba = a
    wb, db, Ab, Bb = b
    i, j = len(wa), len(wb)
    if i and res(Bb, 3 ** i) != res(Ba, 3 ** i):
        return Q(0)
    delta = (Bb - Ba) / Aa      # a 3-adic integer: F_a^{-1}(B_b)
    c0 = res(delta, 3)
    w = Aa * Ab / 3 ** j
    if i < j:
        return w * u[c0] * Q(sum(v), 3)
    unit = 1 if (da - db) % 2 == 0 else 2   # A_b/A_a = 2^{d_a-d_b} mod 3
    return w * Q(sum(u[(unit * x + c0) % 3] * v[x] for x in range(3)), 3)


@lru_cache(None)
def q(r, t):
    """q_r(t) = P_*(2^{d_h} < t 3^h for 1<=h<=r), letters 3*4^-e."""
    states = {0: Q(1)}
    for h in range(1, r + 1):
        lim = t * 3 ** h
        nxt = defaultdict(Q)
        for d, p in states.items():
            e = 1
            while 2 ** (d + e) < lim:
                nxt[d + e] += p * Q(3, 4 ** e)
                e += 1
        states = nxt
    return sum(states.values(), Q(0))


def main():
    t0 = time.time()
    R = [records(k) for k in range(N + 1)]
    counts = [len(x) for x in R]
    print('record counts', *counts)
    assert counts == [1, 1, 2, 3, 7, 12, 30, 85, 173, 476, 961, 2652]

    # Reversal: tilted mass of records of length k equals q_k(1)
    for k in range(N + 1):
        mass = sum(A * A / 3 ** k for _, _, A, _ in R[k])
        assert mass == q(k, Q(1)), k
    print('tilted record mass equals q_k(1) (reversal) for k <=', N,
          '; q_11(1) =', format(float(q(N, Q(1))), '.6f'))

    # Section 8 witness
    w1 = [x for x in R[2] if x[0] == (2, 1)][0]
    w2 = [x for x in R[6] if x[0] == (2, 3, 1, 1, 1, 1)][0]
    assert (w1[2], w1[3], w2[2], w2[3]) == (Q(9, 8), Q(5, 8), Q(729, 512), Q(761, 512))
    assert res(w1[3], 9) == res(w2[3], 9) == 4
    assert q(1, Q(3, 2)) == Q(15, 16) and q(1, Q(1)) == Q(3, 4)
    print('witness: A = 9/8, 729/512; B = 5/8, 761/512, both 4 mod 9; q_1(3/2) = 15/16, q_1(1) = 3/4')

    tests = [((1, 1, 1), (1, 1, 1)), ((-2, 1, 4), (5, -3, 2)),
             ((1, -1, 0), (0, 3, -3)), ((3, 0, -1), (-1, 2, 2)), ((0, 0, 1), (1, 0, 0))]
    for u, v in tests:
        ok = recmis = basemis = knz = 0
        for m in range(N + 1):
            for mp in range(m, N + 1):
                d = mp - m
                # direct inner product of R_m u and R_{m'} v
                groups = defaultdict(list)
                for b in R[mp]:
                    groups[res(b[3], 3 ** m) if m else 0].append(b)
                lhs = sum((ip(a, b, u, v) for a in R[m]
                           for b in groups[res(a[3], 3 ** m) if m else 0]), Q(0))
                rhs = rec_only = no_base = Q(0)
                for i in range(m + 1):
                    j = i + d
                    gb = defaultdict(list)
                    for b in R[j]:
                        gb[res(b[3], 3 ** i) if i else 0].append(b)
                    Kpart = Q(0)
                    for a in R[i]:
                        for b in gb[res(a[3], 3 ** i) if i else 0]:
                            if i and j and a[0][0] == b[0][0]:
                                continue
                            x = ip(a, b, u, v)
                            if x == 0:
                                continue
                            t = min(a[2], b[2])
                            rhs += q(m - i, t) * x
                            rec_only += q(m - i, Q(1)) * x
                            if i > 0:
                                no_base += q(m - i, t) * x
                            Kpart += x
                    if i == m and m > 0 and Kpart != 0:
                        knz += 1
                assert lhs == rhs, ('identity (16)', m, mp, u, v)
                ok += 1
                recmis += rec_only != lhs
                basemis += no_base != lhs
        print(f'u={u} v={v}: (16) exact on {ok} depth pairs; nonzero K_(i,j), i>=1: {knz};'
              f' record-only prefix mismatches {recmis}; omitted empty-suffix mismatches {basemis}')
        if u == v == (1, 1, 1):
            assert (ok, knz, recmis) == (78, 55, 44)
        sys.stdout.flush()

    # Numerics for (11), Lemma 1 and Lemma 3 with u = v = 1
    print('k  P*(record)  E*[1_rec(1+V)^2]  E*[1_rec(1+V)^4]  ||R_k 1||_2^2')
    for k in range(N + 1):
        m2 = m4 = Q(0)
        cyl = defaultdict(Q)
        for wd, d, A, B in R[k]:
            P = A * A / 3 ** k
            V = B / A
            m2 += P * (1 + V) ** 2
            m4 += P * (1 + V) ** 4
            cyl[res(B, 3 ** k) if k else 0] += A
        norm = sum(s * s for s in cyl.values()) / 3 ** k
        print(k, format(float(q(k, Q(1))), '.6f'), format(float(m2), '.4f'),
              format(float(m4), '.4f'), format(float(norm), '.4f'))
    one = (1, 1, 1)
    print('C_{i,i+d}(1,1) = <R_i 1, R_{i+d} 1>: rows d, columns i')
    for d in range(0, N + 1):
        row = []
        for i in range(0, N + 1 - d):
            groups = defaultdict(list)
            for b in R[i + d]:
                groups[res(b[3], 3 ** i) if i else 0].append(b)
            row.append(float(sum((ip(a, b, one, one) for a in R[i]
                                  for b in groups[res(a[3], 3 ** i) if i else 0]), Q(0))))
        print(f'd={d:2d}', ' '.join(format(x, '.4f') for x in row))
    print(f'records_check PASS  [{time.time() - t0:.1f}s]')


if __name__ == '__main__':
    main()
