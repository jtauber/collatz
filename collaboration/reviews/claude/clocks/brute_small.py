"""Brute-force checks at small sizes for FiniteCover.md, against the bounds from
cover_independent.py (this review's own recursion, not finite_cover.py).

1. Restricted tails: for r <= 14 the count of sources off 3Z with at least k odd steps in a
   window of 2^r integers depends only on x0 mod 3*2^r, so all translates are checked.
2. Width lemma: images of each odd-count class lie in w_a consecutive integers, off 3Z if a > 0.
3. Labelled image counts at clocks jn (j <= 5, n <= 12) and restricted counts, on many
   translates, against U_j(n) and V_j(n).
4. Halving counts (n <= 16) against the halving bound.
Run: python3 -B brute_small.py
"""
import random
import sys
import time

from cover_independent import run, cover_note, half_cutoff

FAILS = []


def odd_count(x, r):
    a = 0
    for _ in range(r):
        if x & 1:
            a += 1
            x = (3 * x + 1) // 2
        else:
            x //= 2
    return a


def restricted_tails(R):
    Q = [1, 0]
    worst = 0
    for r in range(1, R + 1):
        cr = (1 << r) - (1 << r) // 3
        Q = [cr] + [min(cr, Q[k] + Q[k - 1]) for k in range(1, r + 1)] + [0]
        size = 1 << r
        oc = [odd_count(x, r) for x in range(size)]  # depends on x mod 2^r
        span = 3 * size + size
        for k in range(0, r + 2):
            ind = [1 if (x % 3 and oc[x % size] >= k) else 0 for x in range(span)]
            s = sum(ind[:size])
            best = s
            for x0 in range(1, 3 * size):
                s += ind[x0 + size - 1] - ind[x0 - 1]
                best = max(best, s)
            if best > Q[k]:
                FAILS.append(("Q", r, k, best, Q[k]))
            if Q[k]:
                worst = max(worst, best / Q[k])
    print(f"1. restricted tails, all translates, r <= {R}: max (actual max)/Q_r(k) = {worst:.4f}")


def widths(samples):
    rng = random.Random(7)
    checked = 0
    for n in range(1, 13):
        for _ in range(samples):
            x0 = rng.choice([rng.randrange(0, 200), rng.randrange(0, 1 << 40), rng.randrange(0, 3 ** 30)])
            cls = {}
            for x in range(x0, x0 + (1 << n)):
                y, a = x, 0
                for _ in range(n):
                    if y & 1:
                        a += 1
                        y = (3 * y + 1) // 2
                    else:
                        y //= 2
                cls.setdefault(a, []).append(y)
            for a, ys in cls.items():
                w = 1 if a == 0 else 3 ** a + (3 ** a >> a)
                if max(ys) - min(ys) + 1 > w or (a == 0 and len(ys) > 1) or (a > 0 and any(v % 3 == 0 for v in ys)):
                    FAILS.append(("width", n, x0, a))
                checked += 1
    print(f"2. width lemma: {checked} (translate, class) pairs checked")


def labelled(Nmax, U, V, starts):
    worstU = worstV = 0.0
    count = 0
    per = {}
    for n in range(1, Nmax + 1):
        size = 1 << n
        for x0 in starts(n):
            xs = list(range(x0, x0 + size))
            ys = xs[:]
            ks = [0] * size
            for j in range(1, 6):
                for _ in range(n):
                    for i in range(size):
                        y = ys[i]
                        if y & 1:
                            ks[i] += 1
                            ys[i] = (3 * y + 1) // 2
                        else:
                            ys[i] = y >> 1
                g = len(set(zip(ys, ks)))
                gr = len({(ys[i], ks[i]) for i in range(size) if xs[i] % 3})
                if g > U[j][n] or gr > V[j][n]:
                    FAILS.append(("labelled", n, x0, j, g, U[j][n], gr, V[j][n]))
                worstU = max(worstU, g / U[j][n])
                worstV = max(worstV, gr / V[j][n])
                if n >= 10:
                    per.setdefault((n, j), [0, 0, U[j][n], V[j][n]])
                    per[(n, j)][0] = max(per[(n, j)][0], g)
                    per[(n, j)][1] = max(per[(n, j)][1], gr)
            count += 1
    print(f"3. labelled images: {count} translates, n <= {Nmax}, clocks n..5n: "
          f"max G/U_j(n) = {worstU:.4f}, max restricted/V_j(n) = {worstV:.4f}")
    for (n, j), (g, gr, u, v) in sorted(per.items()):
        print(f"   n={n} clock {j}n: max G seen {g} <= U {u}; max restricted seen {gr} <= V {v}")


def halving(Nmax, starts):
    worst = 0.0
    count = 0
    top = {}
    for n in range(1, Nmax + 1):
        bound, _ = half_cutoff(n)
        for x0 in starts(n):
            c = 0
            for x in range(max(1, x0), x0 + (1 << n)):
                y = x
                ok = True
                for _ in range(n):
                    y = (3 * y + 1) // 2 if y & 1 else y >> 1
                    if 2 * y < x:
                        ok = False
                        break
                c += ok
            if c > bound:
                FAILS.append(("halving", n, x0, c, bound))
            worst = max(worst, c / bound)
            count += 1
            if n >= 12:
                top[n] = max(top.get(n, (0, bound))[0], c), bound
    print(f"4. halving: {count} translates, n <= {Nmax}: max count/bound = {worst:.4f}")
    for n, (c, b) in sorted(top.items()):
        print(f"   n={n}: max count seen {c} <= bound {b} (2^n = {1 << n})")


def main():
    T = time.time()
    restricted_tails(14)
    widths(30)
    U, V = run(16, 5, cover_note)
    rng = random.Random(2026)

    def starts(n):
        base = list(range(0, 40)) + [(1 << n) - 1, 5 * (1 << n) + 1, 3 ** 40 - 15, 2 ** 64 - 7]
        return base + [rng.randrange(0, 1 << 60) for _ in range(40)] + [3 ** rng.randrange(10, 40) + rng.randrange(-50, 50) for _ in range(10)]

    labelled(12, U, V, starts)

    def hstarts(n):
        return [0, 1, 2, (1 << n) - 1] + [rng.randrange(0, 1 << 50) for _ in range(12)]

    halving(16, hstarts)
    print("FAILS:", FAILS if FAILS else "none", f"  total {time.time()-T:.1f}s")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
