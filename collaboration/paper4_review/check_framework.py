"""Claude's independent brute-force check of seven.md §§2-3 at small tied n (31 Dec 2026).

Nothing here is taken from seven.py. For each tied n it enumerates every residue modulo
Q = 2^(n+3), computes the actual vote sums D_s(x) over intervals of w*2^n starts, and tests:
  T1  the three cell labels: drop within three steps (from the parity word itself) = label of T^n mod 8;
  T2  F_a(x) = D_s(x + (a + eta_s) rho) is the same for the three one-odd-step suffixes s;
  T3  sum_j F_{8j}(x) = 0                                            (seven.md (1));
  T4  moving the left endpoint by one changes F exactly as seven.md (3) says;
  T5  the alternating-path lemma, in its component form, against actual votes: whenever the
      changes between two endpoints satisfy its hypothesis, one endpoint has two strictly
      opposite one-odd-step cells at one of its 64 translates.
Usage: python3 -B check_framework.py [nmax]
"""
import random
import sys

ETA = {(1, 0, 0): -1, (0, 1, 0): -2, (0, 0, 1): -4}
SUFFIXES = list(ETA)


def step(y):
    return (3 * y + 1) // 2 if y % 2 else y // 2


def label(r):
    """+1 if a state with residue r mod 8 has fewer than two odd steps among the next three."""
    ones = 0
    for _ in range(3):
        ones += r % 2
        r = step(r)
    return 1 if ones < 2 else -1


def tied(nmin, nmax):
    out = []
    for n in range(nmin, nmax + 1):
        k = 0
        while 3 ** k < 2 ** n:
            k += 1
        if 3 ** k > 2 ** (n + 1) and 3 ** (k + 1) < 2 ** (n + 3):
            out.append((n, k))
    return out


def setup(n, k):
    B, m = 2 ** n, n - 3
    Q = 8 * B
    contrib = {s: [0] * Q for s in SUFFIXES}
    mark = [None] * Q
    for y0 in range(B):
        y, A, pos, Am, ym, posm, bits = y0, 0, True, None, None, None, []
        for t in range(1, n + 1):
            b = y % 2
            bits.append(b)
            A += b
            y = step(y)
            if 3 ** A < 2 ** t:
                pos = False
            if t == m:
                Am, ym, posm = A, y, pos
        suffix = tuple(bits[m:])
        for i in range(8):
            yy = y0 + i * B
            if posm and Am == k - 1:
                mark[yy] = (ym + i * 8 * 3 ** Am) % 64
            if pos and A == k and suffix in ETA:
                lab = label((y + i * 3 ** A) % 8)
                # T1: the label against the actual next three parities of yy.
                z, AA, drop = y + i * 3 ** A, A, False
                for t in range(n + 1, n + 4):
                    AA += z % 2
                    z = step(z)
                    if 3 ** AA < 2 ** t:
                        drop = True
                        break
                assert lab == (1 if drop else -1), ("T1", n, yy)
                contrib[suffix][yy] = lab
    return B, Q, contrib, mark


def votes(Q, B, w, contrib):
    """D[s][x] = sum of contrib[s][y] for x <= y < x + w*B (indices mod Q)."""
    D = {}
    for s in SUFFIXES:
        c = contrib[s]
        pre = [0] * (2 * Q + 1)
        for i in range(2 * Q):
            pre[i + 1] = pre[i] + c[i % Q]
        full = pre[Q]
        width = w * B
        reps, rest = divmod(width, Q)
        D[s] = [reps * full + pre[x + rest] - pre[x] for x in range(Q)]
    return D


def components_ok(delta):
    """Component form of the alternating-path lemma's hypothesis, for either sign of S.

    Sites a, b are adjacent when their cyclic distance is at most 3. For sign sgn, S is a set of
    sites with sgn*delta < 0 that is connected through sites with sgn*delta > 0 (alternately);
    it must contain a multiple of 8 and lie within distance 3 of every multiple of 8."""
    nb = [[(a + d) % 64 for d in range(-3, 4) if d] for a in range(64)]
    for sgn in (1, -1):
        neg = {a for a in range(64) if sgn * delta[a] < 0}
        posi = {a for a in range(64) if sgn * delta[a] > 0}
        seen = set()
        for start in neg:
            if start in seen:
                continue
            comp, stack = {start}, [start]
            seen.add(start)
            while stack:
                a = stack.pop()
                for b in nb[a]:
                    if b in posi:
                        for c in nb[b] + [b]:
                            if c in neg and c not in seen:
                                seen.add(c)
                                comp.add(c)
                                stack.append(c)
            if any(a % 8 == 0 for a in comp) and all(
                    any(min((a - b) % 64, (b - a) % 64) <= 3 for a in comp) for b in range(0, 64, 8)):
                return True
    return False


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 15
    rnd = random.Random(20261231)
    for n, k in tied(8, nmax):
        B, Q, contrib, mark = setup(n, k)
        M = 2 ** (n - 3)
        rho = (M * pow(3, -k, 64)) % Q
        qual = sum(1 for y in mark if y is not None)
        stats = dict(T2=0, T3=0, T4=0, T5_hyp=0, T5_win=0)
        for w in (1, 3, 5, 7, 9, 11):
            sigma = (3 ** k * w) % 8
            D = votes(Q, B, w, contrib)
            F = lambda a, x, s: D[s][(x + (a + ETA[s]) * rho) % Q]
            xs = range(Q) if Q <= 2 ** 14 else rnd.sample(range(Q), 3000)
            for x in xs:
                for a in range(64):
                    v = F(a, x, SUFFIXES[0])
                    assert all(F(a, x, s) == v for s in SUFFIXES[1:]), ("T2", n, w, x, a)
                    stats["T2"] += 1
                assert sum(F(8 * j, x, SUFFIXES[0]) for j in range(8)) == 0, ("T3", n, w, x)
                stats["T3"] += 1
                # T4: endpoint x -> x+1 removes start x and adds x + wB.
                pred = [0] * 64
                if mark[x] is not None:
                    Y = mark[x]
                    for j in range(8):
                        pred[(8 * j - 3 * Y) % 64] += label((j + sigma) % 8) - label(j)
                got = [F(a, (x + 1) % Q, SUFFIXES[0]) - F(a, x, SUFFIXES[0]) for a in range(64)]
                assert got == pred, ("T4", n, w, x, got, pred)
                stats["T4"] += 1
            # T5: random endpoint pairs a short distance apart.
            for _ in range(1500):
                xm = rnd.randrange(Q)
                xp = xm + rnd.randrange(1, 4 * M)
                delta = [F(a, xp % Q, SUFFIXES[0]) - F(a, xm, SUFFIXES[0]) for a in range(64)]
                if not components_ok(delta):
                    continue
                stats["T5_hyp"] += 1
                win = False
                for x in (xm, xp % Q):
                    for u in range(64):
                        vals = [D[s][(x + u * rho) % Q] for s in SUFFIXES]
                        if max(vals) > 0 and min(vals) < 0:
                            win = True
                assert win, ("T5", n, w, xm, xp)
                stats["T5_win"] += 1
        print(f"n={n} k={k} Q=2^{n+3} qualifying starts per period={qual} checks={stats}", flush=True)
    print("ALL FRAMEWORK CHECKS PASSED")


if __name__ == "__main__":
    main()
