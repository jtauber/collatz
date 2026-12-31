"""Claude's independent check of pair.md §§4-6 (the local obstruction for shifts +-3), 31 Dec 2026.

All code written afresh; only the labels and the six §6 orders are taken from pair.md.

  O1  §4 enumeration: lists of 7, 8, 9 marks (shift 3) whose affected sites contain a run of 27,
      up to translation: expect 0, 2 and 188 classes;
  O2  every such class has an inactive u and an adjacent pair v, v+1 at circular distance >= 12
      from u, each changed exactly once, both in the same direction; and §4's explicit no-win
      assignments, BUILT and CHECKED stage by stage for random orders of every class, plus random
      short lists (the case of two inactive sites at distance >= 5);
  O3  §5: g takes the values claimed; columns of the circulant have zero class sums and rank 28
      over Q for every p = 3^k mod 32 and w mod 8; projected sign triples at (0, v, v+1);
  O4  §6: ten-mark classes with a 27-run (expect 7039); singleton-pair cut at distance >= 5
      (expect 18 left); then an exhaustive search over orders with the pair-split condition
      (expect exactly six classes with surviving orders, equal to the six listed).
Usage: python3 -B check_pair_obstruction.py
"""
import itertools
import random
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_pair_signs import LAB, certificate, jumps  # noqa: E402

SIGMA = 3
JUMP = [jumps(y, SIGMA) for y in range(32)]
SITES = [frozenset(t for t in range(32) if JUMP[y][t]) for y in range(32)]
CLASS_OF = [next(iter(SITES[y])) % 4 for y in range(32)]
assert all({t % 4 for t in SITES[y]} == {CLASS_OF[y]} and len(SITES[y]) == 4 for y in range(32))


def cdist(a, b):
    d = (a - b) % 32
    return min(d, 32 - d)


def canon(ms):
    return min(tuple(sorted((y + c) % 32 for y in ms)) for c in range(32))


def affected(ms):
    s = set()
    for y in ms:
        s |= SITES[y]
    return s


def has_run27(ms):
    inactive = [t for t in range(32) if t not in affected(ms)]
    return all(cdist(a, b) <= 4 for a in inactive for b in inactive)


def classes_with_run(n_marks):
    """Multisets with the run 0..26 affected, canonicalised under translation."""
    by_class = {c: [y for y in range(32) if CLASS_OF[y] == c] for c in range(4)}
    need = {c: {t for t in range(27) if t % 4 == c} for c in range(4)}
    opts = {}
    for c in range(4):
        for size in range(1, n_marks + 1):
            opts[(c, size)] = [ms for ms in itertools.combinations_with_replacement(by_class[c], size)
                               if need[c] <= affected(ms)]
    found = set()
    for sizes in itertools.product(range(1, n_marks + 1), repeat=4):
        if sum(sizes) != n_marks:
            continue
        lists = [opts[(c, sizes[c])] for c in range(4)]
        if any(not l for l in lists):
            continue
        for combo in itertools.product(*lists):
            found.add(canon(sum(combo, ())))
    # cross-check: every class found has a 27-run and nothing outside these sizes can
    assert all(has_run27(ms) for ms in found)
    return found


def special_pairs(ms, mind):
    """(u, v) with u inactive, v, v+1 at distance >= mind from u."""
    act = affected(ms)
    for u in range(32):
        if u in act:
            continue
        for v in range(32):
            if cdist(u, v) >= mind and cdist(u, (v + 1) % 32) >= mind:
                yield u, v


def singleton_pair(ms, mind):
    for u, v in special_pairs(ms, mind):
        hv = [i for i, y in enumerate(ms) if JUMP[y][v]]
        hw = [i for i, y in enumerate(ms) if JUMP[y][(v + 1) % 32]]
        if len(hv) == 1 and len(hw) == 1 and JUMP[ms[hv[0]]][v] == JUMP[ms[hw[0]]][(v + 1) % 32]:
            return u, v
    return None


def stage_d(order):
    rows = [[0] * 32]
    for y in order:
        rows.append([a + b for a, b in zip(rows[-1], JUMP[y])])
    return rows


def no_win(b, rows):
    assert all(sum(b[r::4]) == 0 for r in range(4)), "unbalanced"
    for d in rows:
        v = [x + y for x, y in zip(b, d)]
        if any(v[t] * v[(t + 1) % 32] < 0 for t in range(32)):
            return False
    return True


def arcs_fill(b, fixed, signs_by_site, big):
    """Fill every non-fixed site with sign * big, then balance each class mod 4 by raising one magnitude."""
    for t in range(32):
        if t not in fixed:
            b[t] = signs_by_site[t] * big
    for r in range(4):
        s = sum(b[r::4])
        if s == 0:
            continue
        want = -1 if s > 0 else 1                  # need to add magnitude on the side opposite to s
        site = next(t for t in range(r, 32, 4) if t not in fixed and signs_by_site[t] == want)
        b[site] += -s
    return b


def build_separated(order, u, v):
    """§4's assignment: u = 0; v, v+1 change once each in the same direction; arcs signed by the singletons."""
    rows = stage_d(order)
    w = (v + 1) % 32
    hv = next(i for i, y in enumerate(order) if JUMP[y][v])
    hw = next(i for i, y in enumerate(order) if JUMP[y][w])
    down = JUMP[order[hv]][v] == -1
    early, late = (v, w) if hv < hw else (w, v)
    b = [0] * 32
    b[early] = 1 if down else -1                   # 1 -> 0 (down) or -1 -> 0 (up)
    b[late] = 0                                    # 0 -> -1 (down) or 0 -> 1 (up)
    nz = {early: 1 if down else -1, late: -1 if down else 1}
    signs = [0] * 32
    t = (v - 1) % 32
    while t != u:                                  # arc adjacent to v
        signs[t] = nz[v]
        t = (t - 1) % 32
    t = (w + 1) % 32
    while t != u:                                  # arc adjacent to v+1
        signs[t] = nz[w]
        t = (t + 1) % 32
    big = 4 * len(order) + 10
    return arcs_fill(b, {u, v, w}, signs, big), rows


def build_far_zeros(order):
    act = affected(order)
    inactive = [t for t in range(32) if t not in act]
    for u1, u2 in itertools.combinations(inactive, 2):
        if cdist(u1, u2) >= 5:
            signs = [0] * 32
            t = (u1 + 1) % 32
            while t != u2:
                signs[t] = 1
                t = (t + 1) % 32
            t = (u2 + 1) % 32
            while t != u1:
                signs[t] = -1
                t = (t + 1) % 32
            b = arcs_fill([0] * 32, {u1, u2}, signs, 4 * len(order) + 10)
            return b, stage_d(order)
    return None


def o1_o2(rnd):
    counts = {}
    for n_marks in (7, 8, 9):
        found = classes_with_run(n_marks)
        counts[n_marks] = len(found)
        built = 0
        for ms in sorted(found):
            sp = singleton_pair(ms, 12)
            assert sp, ("no separated configuration", ms)
            u, v = sp
            for _ in range(6):
                order = list(ms)
                rnd.shuffle(order)
                b, rows = build_separated(order, u, v)
                assert no_win(b, rows), ("separated assignment fails", ms, order)
                built += 1
        print(f"O1/O2 ok: {n_marks} marks: {len(found)} translation classes with a 27-run; each has a separated "
              f"(u, v, v+1) at distance >= 12; {built} explicit no-win assignments built and checked", flush=True)
    assert counts == {7: 0, 8: 2, 9: 188}, counts
    far = 0
    for _ in range(3000):
        size = rnd.randrange(1, 10)
        order = [rnd.randrange(32) for _ in range(size)]
        if has_run27(order):
            continue
        res = build_far_zeros(order)
        assert res and no_win(*res), ("far-zeros assignment fails", order)
        far += 1
    print(f"O2 ok: {far} random lists of <= 9 marks without a 27-run: two-zero assignments built and checked")


def g_table(p, w):
    return [sum(LAB[((z + p * l) % 32) // 4 % 8] for l in range(4 * w) if (z + p * l) % 4 == 0) for z in range(32)]


def rank(rows):
    m = [[Fraction(x) for x in r] for r in rows]
    rk, col = 0, 0
    ncol = len(m[0])
    for col in range(ncol):
        piv = next((i for i in range(rk, len(m)) if m[i][col] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        for i in range(len(m)):
            if i != rk and m[i][col] != 0:
                f = m[i][col] / m[rk][col]
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk


def o3():
    ps = sorted({pow(3, k, 32) for k in range(8)})
    values = set()
    sizes = []
    for p in ps:
        for w in (1, 3, 5, 7):
            g = g_table(p, w)
            values |= set(g)
            cols = [[g[(r - t) % 32] for t in range(32)] for r in range(32)]
            assert all(sum(col[c::4]) == 0 for col in cols for c in range(4))
            assert rank(cols) == 28, (p, w)
            if (p * w) % 8 in (3, 5):
                for v in range(1, 31):
                    trip = {tuple(1 if g[(r - t) % 32] > 0 else -1 for t in (0, v, v + 1)) for r in range(32)}
                    sizes.append(len(trip))
    print(f"O3 ok: g values {sorted(values)}; every column has zero class sums; rank 28 for all {len(ps)} x 4 (p, w);"
          f" sign triples at (0, v, v+1) over {len(sizes)} cases: sizes {sorted(set(sizes))}")
    assert len(sizes) == 480 and min(sizes) >= 5


def splits(order, u, v):
    """True if a pair-split no-win assignment exists for this order at (u, v)."""
    rows = stage_d(order)
    w = (v + 1) % 32
    P = [d[v] for d in rows]
    Qs = [d[w] for d in rows]
    for a, bq in ((min(P), max(Qs)), (max(P), min(Qs))):
        if not any(x - a != 0 and y - bq != 0 for x, y in zip(P, Qs)):
            return True
    return False


def o4():
    found = classes_with_run(10)
    left = sorted(ms for ms in found if not singleton_pair(ms, 5))
    print(f"O4: ten marks: {len(found)} classes with a 27-run; {len(left)} survive the singleton-pair cut at distance >= 5", flush=True)
    assert len(found) == 7039 and len(left) == 18, (len(found), len(left))
    six = [(0, 7, 2, 11, 16, 3, 25, 4, 1, 26), (1, 2, 3, 0, 10, 11, 20, 25, 4, 13),
           (1, 2, 3, 0, 10, 11, 20, 25, 4, 29), (0, 16, 23, 2, 3, 11, 25, 4, 1, 26),
           (0, 1, 2, 3, 10, 11, 12, 25, 13, 20), (0, 1, 2, 9, 24, 19, 8, 23, 10, 18)]
    six_canon = {canon(o) for o in six}
    assert six_canon <= set(left)
    with_orders = []
    for ms in left:
        pairs = list(special_pairs(ms, 5))
        idx = list(range(10))
        # For each pair: the orders of its relevant marks (by index) that admit NO split, and their prefixes.
        cons = []
        for u, v in pairs:
            rel = tuple(i for i in idx if JUMP[ms[i]][v] or JUMP[ms[i]][(v + 1) % 32])
            allowed = {perm for perm in itertools.permutations(rel) if not splits([ms[j] for j in perm], u, v)}
            prefixes = {perm[:l] for perm in allowed for l in range(len(perm) + 1)}
            cons.append((frozenset(rel), prefixes))
        survivors = 0
        example = None
        # depth-first over orders of the indices; a pair's placed marks must form a prefix of an allowed order
        def dfs(prefix, used):
            nonlocal survivors, example
            if len(prefix) == 10:
                survivors += 1
                example = example or [ms[i] for i in prefix]
                return
            for i in idx:
                if i in used:
                    continue
                if i > 0 and ms[i] == ms[i - 1] and (i - 1) not in used:
                    continue                       # equal marks: fix their relative order
                prefix.append(i)
                used.add(i)
                ok = all(tuple(j for j in prefix if j in rel) in pre for rel, pre in cons if i in rel)
                if ok:
                    dfs(prefix, used)
                prefix.pop()
                used.discard(i)
        dfs([], set())
        if survivors:
            with_orders.append((ms, survivors, example))
        print(f"O4: class {ms}: {len(pairs)} (u, v) pairs, {survivors} orders survive every pair-split test", flush=True)
    got = {ms for ms, _, _ in with_orders}
    assert got == six_canon, (sorted(got), sorted(six_canon))
    for ms, n_orders, ex in with_orders:
        assert len(set(ms)) == 10
    print(f"O4 ok: exactly six classes keep orders, and they are the six listed in §6 (all ten marks distinct)")


if __name__ == "__main__":
    rnd = random.Random(67)
    o3()
    o1_o2(rnd)
    o4()
    print("ALL OBSTRUCTION CHECKS PASSED")
