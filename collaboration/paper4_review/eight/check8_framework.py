"""Claude's brute-force check of eight.md §3 at small tied n (31 Dec 2026). Independent code.

For each tied n it enumerates every residue modulo Q = 2^(n+3), computes the actual vote sums
D_s(x) for the four two-bit suffixes s in [x, x + w 2^n), and tests:
  T1  at a tie the barriers at n+1..n+4 are k, k+1, k+2, k+2, and for every survivor at count k
      the label (drop within three steps) equals drop within three AND within four steps;
  T2  F_t(x) = D_10(x + t rho) = D_01(x + (t+1) rho), rho = -M 3^(-k) mod Q;
  T3  (2): sum_j F_(r+4j)(x) = 0 for every r;
  T4  the change rule of §3: F_t(x+1) - F_t(x) = (incoming - outgoing) evaluated from the mark
      y of start x at states y - t/3 and y - t/3 + 4 sigma/3 (mod 32), sigma = 3^k w mod 8;
  T5  the extreme cells: D_11(x) = w P_(m,k-2) and D_00(x) = w P_(m,k) modulo 2, at every x.
Usage: python3 -B check8_framework.py [nmax]
"""
import random
import sys

SUFFIXES = ((1, 1), (1, 0), (0, 1), (0, 0))


def step(y):
    return (3 * y + 1) // 2 if y % 2 else y // 2


def barrier(t):
    A, p = 0, 1
    while p < (1 << t):
        p *= 3
        A += 1
    return A


def label(r):
    ones = 0
    for _ in range(3):
        ones += r % 2
        r = step(r)
    return 1 if ones < 2 else -1


def mixed10(y):
    """Value of a start whose state at m is y (mod 32) in cell 10: its label, or 0."""
    b0 = y % 2
    y1 = step(y)
    b1 = y1 % 2
    y2 = step(y1)
    return label(y2 % 8) if (b0, b1) == (1, 0) else 0


def tied(nmin, nmax):
    out = []
    for n in range(nmin, nmax + 1):
        k = barrier(n)
        if 3 ** k > 2 ** (n + 1) and 3 ** (k + 1) < 2 ** (n + 3):
            out.append((n, k))
    return out


def setup(n, k):
    B, m = 2 ** n, n - 2
    Q = 8 * B
    assert [barrier(n + j) for j in range(1, 5)] == [k, k + 1, k + 2, k + 2], "T1 barriers"
    contrib = {s: [0] * Q for s in SUFFIXES}
    mark = [None] * Q
    pop = {s: 0 for s in SUFFIXES}
    for y0 in range(B):
        y, A, pos, bits, Am, ym, posm = y0, 0, True, [], None, None, None
        for t in range(1, n + 1):
            b = y % 2
            bits.append(b)
            A += b
            y = step(y)
            if 3 ** A < 2 ** t:
                pos = False
            if t == m:
                Am, ym, posm = A, y, pos
        s = tuple(bits[m:])
        if pos and A == k:
            pop[s] += 1
        for i in range(8):
            yy = y0 + i * B
            if posm and Am == k - 1:
                mark[yy] = (ym + i * 4 * 3 ** Am) % 32
            if pos and A == k:
                z, AA, d3, d4 = y + i * 3 ** A, A, False, False
                for t in range(n + 1, n + 5):
                    AA += z % 2
                    z = step(z)
                    if 3 ** AA < 2 ** t:
                        d4 = True
                        d3 = d3 or t <= n + 3
                        break
                lab = label((y + i * 3 ** A) % 8)
                assert lab == (1 if d3 else -1) and d3 == d4, ("T1", n, yy)
                contrib[s][yy] = lab
    return B, Q, m, contrib, mark, pop


def votes(Q, B, w, contrib):
    D = {}
    for s in SUFFIXES:
        c = contrib[s]
        pre = [0] * (2 * Q + 1)
        for i in range(2 * Q):
            pre[i + 1] = pre[i] + c[i % Q]
        reps, rest = divmod(w * B, Q)
        D[s] = [reps * pre[Q] + pre[x + rest] - pre[x] for x in range(Q)]
    return D


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 18
    rnd = random.Random(31)
    inv3 = pow(3, -1, 32)
    for n, k in tied(8, nmax):
        B, Q, m, contrib, mark, pop = setup(n, k)
        M = 2 ** m
        rho = (-M * pow(3, -k, 8 * 4)) % Q          # -M 3^(-k) mod Q (Q/M = 32)
        stats = dict(T2=0, T3=0, T4=0, T5=0)
        for w in (1, 3, 5, 7, 9, 11):
            sigma = (3 ** k * w) % 8
            D = votes(Q, B, w, contrib)
            F = lambda t, x: D[(1, 0)][(x + t * rho) % Q]
            xs = range(Q) if Q <= 2 ** 16 else rnd.sample(range(Q), 4000)
            for x in xs:
                for t in range(32):
                    assert F(t, x) == D[(0, 1)][(x + (t + 1) * rho) % Q], ("T2", n, w, x, t)
                    stats["T2"] += 1
                for r in range(4):
                    assert sum(F(r + 4 * j, x) for j in range(8)) == 0, ("T3", n, w, x, r)
                stats["T3"] += 1
                for t in range(32):
                    pred = 0
                    if mark[x] is not None:
                        y = (mark[x] - t * inv3) % 32
                        pred = mixed10((y + 4 * sigma * inv3) % 32) - mixed10(y)
                    assert F(t, (x + 1) % Q) - F(t, x) == pred, ("T4", n, w, x, t)
                stats["T4"] += 1
                assert D[(1, 1)][x] % 2 == (w * pop[(1, 1)]) % 2 and D[(0, 0)][x] % 2 == (w * pop[(0, 0)]) % 2, ("T5", n, w, x)
                stats["T5"] += 1
        print(f"n={n} k={k} Q=2^{n+3} populations(11,10,01,00)={tuple(pop[s] for s in SUFFIXES)} checks={stats}", flush=True)
    print("ALL TWO-BIT FRAMEWORK CHECKS PASSED")


if __name__ == "__main__":
    main()
