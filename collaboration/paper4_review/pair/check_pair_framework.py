"""Claude's end-to-end brute-force check of pair.md §2 and the §5 formula at small tied n (31 Dec 2026).

Uses my brute-force vote tables from ../eight/check8_framework.py (which already checks (1) and the
change rule at n <= 18) and my sign test from check_pair_signs.py. For each tied n and odd w:

  E1  soundness end to end: slide windows of left endpoints, read the ACTUAL marks of the departing
      positive weight-(k-1) prefixes, and whenever my sign test certifies the window, confirm that the
      ACTUAL votes have D_10 and D_01 of opposite strict sign at some placement e_h + (t+1) rho, with
      e_h a left endpoint of a selected stage. Windows hold up to 24 marks: natural windows at
      small n need 16-24 marks before the test certifies (pivots 0-3, z in -1..1 here). Also: votes are constant within a stage; parities.
  E2  the jump rule written as pair.md states it: the change of F_t when a mark y departs equals
      (l[j+sigma] - l[j]) at t = 3y+1-4j (raw units), zero elsewhere;
  E3  §5: F_t(x) = sum_r N_r g(r - t), N = histogram of r = 3 T^m(s) + 1 mod 32 over the positive
      weight-(k-1) prefixes s among the first M starts of the interval, p = 3^k mod 32, and
      g(z) = sum over 0 <= l < 4w with 4 | z + p l of l[(z + p l)/4 mod 8].
Usage: python3 -B check_pair_framework.py [nmax]
"""
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "eight"))
sys.path.insert(0, str(HERE))
from check8_framework import setup, tied, votes  # noqa: E402
from check_pair_signs import LAB, certificate, jumps  # noqa: E402


def g_table(p, w):
    g = []
    for z in range(32):
        s = 0
        for l in range(4 * w):
            v = (z + p * l) % 32
            if v % 4 == 0:
                s += LAB[(v // 4) % 8]
        g.append(s)
    return g


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    rnd = random.Random(2026)
    totals = dict(windows=0, even=0, certified=0, win_any=0, e3=0)
    for n, k in tied(9, nmax):
        B, Q, m, contrib, mark, pop = setup(n, k)
        M = 2 ** m
        rho = (-M * pow(3, -k, 32)) % Q
        p = pow(3, k, 32)
        # T^m(s) mod 32 for every s in [0, Q) with a positive weight-(k-1) prefix through m: mark[s]
        for w in (1, 3, 5, 7):
            sigma = (3 ** k * w) % 8
            D = votes(Q, B, w, contrib)
            D10, D01 = D[(1, 0)], D[(0, 1)]
            Fv = lambda x: [D10[(x + t * rho) % Q] for t in range(32)]
            g = g_table(p, w)
            # E3 at random placements
            for x in rnd.sample(range(Q), min(Q, 300)):
                N = [0] * 32
                for s in range(x, x + M):
                    if mark[s % Q] is not None:
                        N[(3 * mark[s % Q] + 1) % 32] += 1
                pred = [sum(N[r] * g[(r - t) % 32] for r in range(32)) for t in range(32)]
                assert pred == Fv(x), ("E3", n, w, x)
                totals["e3"] += 1
            # E1/E2 on windows
            for _ in range(150):
                x0 = rnd.randrange(Q)
                F0 = Fv(x0)
                par = {f % 2 for f in F0}
                assert len(par) == 1, ("mixed parities", n, w, x0)
                totals["windows"] += 1
                odd = par == {1}
                if odd:
                    # odd mixed population: some neighbours have opposite strict signs already
                    assert any(F0[t] * F0[(t + 1) % 32] < 0 for t in range(32))
                else:
                    totals["even"] += 1
                marks, firsts, vecs = [], [x0], [F0]
                x, cur = x0, F0
                while len(marks) < 24 and x - x0 < Q:
                    y = mark[x % Q]
                    nxt = Fv(x + 1)
                    if y is None:
                        assert nxt == cur, ("stage not constant", n, w, x)
                    else:
                        jy = jumps(y, sigma)
                        assert [b - a for a, b in zip(cur, nxt)] == [2 * v for v in jy], ("E2", n, w, x)
                        marks.append(y)
                        firsts.append(x + 1)
                        vecs.append(nxt)
                    cur, x = nxt, x + 1
                totals["e2_marks"] = totals.get("e2_marks", 0) + len(marks)
                if odd or not marks:
                    continue
                cert = certificate(marks, sigma, pivots=range(4), zs=(-1, 0, 1))
                actual = [h for h, F in enumerate(vecs) if any(F[t] > 0 > F[(t + 1) % 32] or F[t] < 0 < F[(t + 1) % 32] for t in range(32))]
                if actual:
                    totals["win_any"] += 1
                if cert:
                    totals["certified"] += 1
                    assert actual, ("UNSOUND: certified window without a win", n, w, x0, marks)
                    h = actual[0]
                    F = vecs[h]
                    t = next(t for t in range(32) if F[t] * F[(t + 1) % 32] < 0)
                    place = (firsts[h] + (t + 1) * rho) % Q
                    assert D01[place] == F[t] and D10[place] == F[(t + 1) % 32] and D01[place] * D10[place] < 0
        print(f"n={n} k={k} populations(11,10,01,00)={tuple(pop[s] for s in pop)} running totals {totals}", flush=True)
    assert totals["certified"] > 0
    print("ALL END-TO-END FRAMEWORK CHECKS PASSED")


if __name__ == "__main__":
    main()
