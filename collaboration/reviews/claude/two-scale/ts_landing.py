#!/usr/bin/env python3
"""Claude's finite check of the bookkeeping in two-scale.md §4 (not of confined.md).

For a cap Y and the two samples I_4 = {x odd in (Y/2,Y], x = 5 mod 32} and
I_6 = {x = 21 mod 128}, take odd targets a (3 does not divide a) whose own orbit
exits above Y.  With M = a, call a start "confined at a" if its first odd
iterate in [1,M] is a and every odd iterate strictly between lies in (M,3Y/8].
Checks:
  L1  every start confined at a has first exit label
      (y_a, k1 + k_a, s1 + s_a), where (k1,s1) is its landing clock pair and
      (y_a,k_a,s_a) is a's own first exit: the continuation preserves both
      clocks' agreement;
  L2  for one target per exit, the cell sum  sum_cells c4*c6/(|I4||I6|)  is at
      most the label-collision probability restricted to that exit, and the
      contributions of different exits add (disjoint labels);
  L3  odd steps from a to its exit >= log_(3/2)((Y+1)/(a+1)).
Finite sizes only: the late cutoff k >= 4 log2 Y is never met here.

Run from the repository root:
  python3 -I -B collaboration/reviews/claude/two-scale/ts_landing.py
"""
from collections import Counter
from math import log, log2


def S(x):
    t = 3 * x + 1
    v = 0
    while t % 2 == 0:
        t //= 2
        v += 1
    return t, v


def exit_label(x, Y):
    z, k, s, seen = x, 0, 0, set()
    while z <= Y:
        if z in seen:
            return None
        seen.add(z)
        z, v = S(z)
        k += 1
        s += v
    return z, k, s


def landings(x, top):
    """All (a, k1, s1) such that x is confined at a with M = a: a is a strict
    running minimum of the odd iterates after x, reached before any iterate
    exceeds top.  (Every iterate strictly between is then in (a, top].)"""
    out = []
    z, k, s = x, 0, 0
    low = None
    seen = set()
    while True:
        z, v = S(z)
        k += 1
        s += v
        if z > top or z in seen:
            return out
        seen.add(z)
        if low is None or z < low:
            out.append((z, k, s))
            low = z


def run(Y, amax):
    I = {4: [x for x in range(Y // 2 + 1, Y + 1) if x % 32 == 5],
         6: [x for x in range(Y // 2 + 1, Y + 1) if x % 128 == 21]}
    lab = {v: {x: exit_label(x, Y) for x in I[v]} for v in I}
    hist = {v: Counter(l for l in lab[v].values() if l is not None) for v in I}
    n4, n6 = len(I[4]), len(I[6])
    top = 3 * Y // 8
    rec = {v: {} for v in I}
    for v in I:
        for x in I[v]:
            for a, k1, s1 in landings(x, top):
                rec[v].setdefault(a, []).append((x, k1, s1))
    by_exit = {}
    checked = 0
    targets = sorted(set(rec[4]) | set(rec[6]))
    for a in targets:
        assert a % 2 == 1 and a % 3 != 0
        ea = exit_label(a, Y)
        if ea is None:
            continue
        ya, ka, sa = ea
        assert ka >= log((Y + 1) / (a + 1)) / log(1.5) - 1e-9          # L3
        cells = {}
        for v in I:
            c = Counter()
            for x, k1, s1 in rec[v].get(a, []):
                assert lab[v][x] == (ya, k1 + ka, s1 + sa), (Y, a, x)    # L1
                checked += 1
                c[(k1, s1)] += 1
            cells[v] = c
        shared = cells[4].keys() & cells[6].keys()
        csum = sum(cells[4][q] * cells[6][q] for q in shared)
        if a <= amax:
            by_exit.setdefault(ya, []).append((a, len(shared), csum, ka))
    total_cells = 0
    total_q = 0
    rows = []
    for ya, lst in by_exit.items():
        a, npairs, csum, ka = min(lst)            # one target per exit
        qy = sum(hist[4][l] * hist[6][l] for l in hist[4] if l[0] == ya)
        assert csum <= qy                                               # L2
        total_cells += csum
        total_q += qy
        rows.append((a, ya, npairs, csum, qy, ka))
    qall = sum(hist[4][l] * hist[6][l] for l in hist[4])
    assert total_cells <= total_q <= qall
    late = sum(hist[4][l] * hist[6][l] for l in hist[4] if l[1] >= 4 * log2(Y))
    rows.sort(key=lambda r: -r[3])
    print(f"Y={Y}: |I4|={n4} |I6|={n6}; L1 checked for {checked} (start, target) pairs "
          f"over all exiting targets; L2 uses targets a <= {amax}: "
          f"{sum(len(v) for v in by_exit.values())} with an exit, {len(by_exit)} distinct exits")
    print("     a        y_a  shared cells  cell pairs  exit pairs  k_a")
    for r in rows[:6]:
        print(f"  {r[0]:5d} {r[1]:9d} {r[2]:12d} {r[3]:11d} {r[4]:11d} {r[5]:4d}")
    print(f"  sum over exits: cell pairs {total_cells} <= exit pairs {total_q} "
          f"<= all label pairs {qall}; pairs with k >= 4 log2 Y: {late}")


def main():
    print("python3 -I -B collaboration/reviews/claude/two-scale/ts_landing.py")
    for Y, amax in ((2 ** 14, 2 ** 11), (2 ** 16, 2 ** 12), (2 ** 18, 2 ** 13), (2 ** 20, 2 ** 14)):
        run(Y, amax)
    print("L1-L3 hold.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O")
    main()
