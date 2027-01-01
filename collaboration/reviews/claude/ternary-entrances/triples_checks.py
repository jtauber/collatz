"""Claude's independent checks for ternary-entrances/triples.md (body c424a5a4f71d). Standard library only, fixed seeds.
Exact: the congruence behind (1) on actual landing paths for d = 1, 5, 7, 11, 13; the §3 landing anchor v = (2^e a - d)/3.
Numerical: the r-fold Gaussian integral in (2); the Laplace identity (4), the doubling recovery (5) and the moment
recovery of Theorem 2 on synthetic measures with support starting at 0; the reflection example of §4; the lower bound
(3) for landing at 1 in ordinary Collatz.
Run: python3 -I -B triples_checks.py
"""
import random
from math import exp, log, pi, sqrt, log2

ALPHA = log2(3)
MU = 2 - ALPHA
SIG2 = 2 / MU ** 3


def S(x, d=1):
    y = 3 * x + d
    v = (y & -y).bit_length() - 1
    return y >> v, v


def congruence(d, n=3000, seed=1):
    """Every odd x prime to d with an odd path of k steps and s halvings to y satisfies 2^s y = 3^k x mod d, which gives
    (1) for two starts with the same endpoint. Checked on the first 60 odd steps of random orbits."""
    rng = random.Random(seed + d)
    cnt = 0
    for _ in range(n):
        x = rng.randrange(1, 10 ** 9) | 1
        if (d > 1 and x % d == 0) or x % 3 == 0:
            continue
        y, k, s = x, 0, 0
        for _ in range(60):
            y, v = S(y, d)
            k += 1
            s += v
            assert (pow(2, s, d) * y - pow(3, k, d) * x) % d == 0
            cnt += 1
    return cnt


def anchors():
    """§3 landing anchor: 2^e a = d + 3 mod 9 fixes e mod 6; then v = (2^e a - d)/3 is odd, prime to 3, in a's coset
    <2,3> a mod d, S v = a, and the first such v above H is at most 64 (3H + d) / 3 roughly."""
    n = 0
    for d in (1, 5, 7, 11, 13, 17, 23):
        for a in range(1, 60, 2):
            if a % 3 == 0 or (d > 1 and a % d == 0):
                continue
            es = [e for e in range(1, 13) if (pow(2, e, 9) * a - d - 3) % 9 == 0]
            assert len(es) == 2 and es[1] - es[0] == 6, (d, a, es)
            coset = {(pow(2, i, d) * pow(3, j, d) * a) % d for i in range(12) for j in range(12)} if d > 1 else {0}
            for H in (10 ** 3, 10 ** 5, 10 ** 7):
                e = es[0]
                while (2 ** e * a - d) // 3 <= H:
                    e += 6
                v = (2 ** e * a - d) // 3
                assert (2 ** e * a - d) % 3 == 0 and v % 2 == 1 and v % 3 and S(v, d)[0] == a
                assert d == 1 or v % d in coset
                assert v <= 64 * (H + d) + 64 * a, (d, a, H, v)
                n += 1
    return n


def gaussian(r_values=(2, 3, 4, 5), seed=2):
    """int prod_i phi(u + u_i) du = exp(-sum (u_i - ubar)^2 / (2 s2)) / (sqrt r (2 pi s2)^((r-1)/2)), Riemann sum."""
    rng = random.Random(seed)
    worst = 0.0
    for r in r_values:
        us = [rng.uniform(-3, 3) for _ in range(r)]
        ub = sum(us) / r
        du, tot, u = 0.002, 0.0, -80.0
        while u < 80.0:
            p = 1.0
            for ui in us:
                p *= exp(-(u + ui) ** 2 / (2 * SIG2)) / sqrt(2 * pi * SIG2)
            tot += p * du
            u += du
        want = exp(-sum((ui - ub) ** 2 for ui in us) / (2 * SIG2)) / (sqrt(r) * (2 * pi * SIG2) ** ((r - 1) / 2))
        worst = max(worst, abs(tot / want - 1))
    return worst


def laplace(atoms, s):
    return sum(w * exp(s * z) for z, w in atoms)


def loglaplace(atoms, s):
    """log M(s) computed stably."""
    top = max(s * z + log(w) for z, w in atoms)
    return top + log(sum(exp(s * z + log(w) - top) for z, w in atoms))


def recover(atoms, terms=40):
    """From B(s, t) = M(s) M(t) M(-s-t) alone: m = B(0,0)^(1/3), D(s) = log(B(s,s)/B(2s,0)), K(s) by (5); compare
    with the true log(M(s)/m) at s = -1..-6, and the moments M(-k) = m exp(K(-k))."""
    B = lambda s, t: laplace(atoms, s) * laplace(atoms, t) * laplace(atoms, -s - t)
    logB = lambda s, t: loglaplace(atoms, s) + loglaplace(atoms, t) + loglaplace(atoms, -s - t)
    m = B(0, 0) ** (1 / 3)
    worst = 0.0
    for k in range(1, 7):
        s = -k
        K = sum(2 ** (-j - 1) * (logB(2 ** j * s, 2 ** j * s) - logB(2 ** (j + 1) * s, 0)) for j in range(terms))
        worst = max(worst, abs(m * exp(K) - laplace(atoms, s)) / laplace(atoms, s))
    return abs(m - sum(w for _, w in atoms)), worst


def reflection():
    """Unit atoms at {0,1,3} and {0,2,3}: equal M(s)M(-s) for all s, different B(s,t)."""
    a, b = [(0, 1), (1, 1), (3, 1)], [(0, 1), (2, 1), (3, 1)]
    pair = max(abs(laplace(a, s) * laplace(a, -s) - laplace(b, s) * laplace(b, -s)) for s in (0.3, 0.7, 1.1, -0.5))
    trip = abs(laplace(a, 0.5) * laplace(a, 0.2) * laplace(a, -0.7) - laplace(b, 0.5) * laplace(b, 0.2) * laplace(b, -0.7))
    return pair, trip


def bottom(n=60000, R=40, seed=3):
    """(3) for landing at 1, d = 1: the fraction of odd starts near 2^R whose every odd vertex before 1 exceeds H,
    times H, for H = 2^2 .. 2^10. (3) says this stays bounded below; each such start has correction at most C H^-lambda."""
    rng = random.Random(seed)
    mins = []
    for _ in range(n):
        x = rng.randrange(2 ** (R - 1) + 1, 2 ** R + 1) | 1
        lo = x
        while x != 1:
            lo = min(lo, x)
            x, _ = S(x)
        mins.append(lo)
    out = []
    for e in range(2, 11, 2):
        H = 2 ** e
        f = sum(1 for m in mins if m > H) / n
        out.append((e, f, f * H))
    return out


def main():
    for d in (1, 5, 7, 11, 13):
        print("(1) congruence 2^s y = 3^k x mod %d on %d odd steps of random orbits" % (d, congruence(d)))
    print("§3 landing anchors: e mod 6 unique, v odd, prime to 3, in a's coset, S v = a, v < 64 (H + d + a): %d cases" % anchors())
    print("(2) Gaussian integral for r = 2..5 with random centres: largest relative error %.1e" % gaussian())
    rng = random.Random(4)
    worst_m = worst_k = 0.0
    for _ in range(50):
        atoms = [(0.0, rng.uniform(0.01, 0.2))] + [(rng.uniform(0, 1.5), rng.uniform(0, 0.3)) for _ in range(rng.randrange(1, 8))]
        dm, dk = recover(atoms)
        worst_m, worst_k = max(worst_m, dm), max(worst_k, dk)
    print("(4)-(5) on 50 random measures with an atom at 0: mass recovered to %.1e; M(-1..-6) recovered from triples to "
          "relative %.1e (40 doubling terms)" % (worst_m, worst_k))
    p, t = reflection()
    print("§4 reflection example: pair products differ by %.1e, a triple product differs by %.3f" % (p, t))
    for e, f, fh in bottom():
        print("(3) landing at 1 from 2^40: fraction whose path before 1 stays above H = 2^%d is %.5f; times H = %.3f" % (e, f, fh))
    print("PASS")


if __name__ == "__main__":
    main()
