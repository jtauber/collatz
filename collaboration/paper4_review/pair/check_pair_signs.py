"""Claude's independent sign-test check of pair.md (31 Dec 2026). Written afresh.

Only DATA is copied from pair.md: the ordered marks Y, the permutation pi = (3 5 4), the
departure offsets J, the 10-mark list of §4, the six orders of §6 and the n = 67 marks of §7.
The jump rule is derived here from the labels l = (+,-,+,-,+,+,-,-): the start that departs
with state y at time m (mod 32) and its incoming copy, which adds sigma to the count-k state,
change the mixed vote F_t only at t = 3y + 1 - 4j, by (l[j+sigma] - l[j]) / 2 in units of two.
(My framework check, check_pair_framework.py, tests this rule against brute force.)

The test, as in pair.md §2: assume no neighbouring opposite strict signs at the selected stages;
branch on b_a >= z or -b_a >= 1 - z; a strict sign forces both neighbours weakly to its side;
a residue class mod 4 whose eight lower bounds sum to > 0 contradicts sum_j b_(r+4j) = 0.
"""
LAB = (1, -1, 1, -1, 1, 1, -1, -1)
J = (0, 4, 52, 84, 100, 192, 228, 292)
Y = (0, -1, 9, 42, 36, 26, 29, 27)
PI = {3: 5, 5: 4, 4: 3}


def pi_pow(a, q):
    for _ in range(q % 3):
        a = PI.get(a, a)
    return a


def jumps(y, sigma):
    d = [0] * 32
    for j in range(8):
        d[(3 * y + 1 - 4 * j) % 32] += (LAB[(j + sigma) % 8] - LAB[j]) // 2
    return d


def stage_offsets(marks, sigma):
    rows = [[0] * 32]
    for y in marks:
        jy = jumps(y, sigma)
        rows.append([a + b for a, b in zip(rows[-1], jy)])
        assert all(sum(rows[-1][r::4]) == 0 for r in range(4))
    return rows


def refute(rows, stages, a, eps, lower):
    L = [None] * 32
    L[a] = lower
    changed = True
    while changed:
        changed = False
        for h in stages:
            d = rows[h]
            for t in range(32):
                if L[t] is None or L[t] + eps * d[t] <= 0:
                    continue
                for nb in ((t - 1) % 32, (t + 1) % 32):
                    need = -eps * d[nb]
                    if L[nb] is None or need > L[nb]:
                        L[nb] = need
                        changed = True
        for r in range(4):
            cls = L[r::4]
            if None not in cls and sum(cls) > 0:
                return (r, sum(cls))
    return None


def certificate(marks, sigma, stages=None, pivots=range(32), zs=None):
    rows = stage_offsets(marks, sigma)
    if stages is None:
        stages = range(len(rows))
    for a in pivots:
        vals = [rows[h][a] for h in stages]
        for z in (zs if zs is not None else range(-max(vals) - 3, -min(vals) + 4)):
            left = refute(rows, stages, a, 1, z)
            if left and (right := refute(rows, stages, a, -1, 1 - z)):
                return a, z, left, right
    return None


def main():
    # Main theorem (§2): ordered marks Y_(pi^q(a)), stages 0..8, all selected except stage 1.
    gaps = [257] + [J[i + 1] - J[i] for i in range(7)] + [257]
    assert gaps == [257, 4, 48, 32, 16, 92, 36, 64, 257] and sum(gaps) == 806
    stages = [h for h in range(9) if h != 1]
    assert min(gaps[h] for h in stages) == 16
    for q in range(3):
        marks = [Y[pi_pow(a, q)] for a in range(8)]
        for sigma in (1, 7):
            c0 = certificate(marks, sigma, stages, pivots=[0], zs=[0])
            assert c0, ("main theorem", q, sigma)
            print(f"main: q mod 3 = {q}, sigma = {sigma}: pivot 0, z = 0 refutes both branches {c0[2]} {c0[3]}")
        for sigma in (3, 5):
            print(f"  (for comparison, sigma = {sigma}: certificate {certificate(marks, sigma, stages)})")
    # Translation invariance and the sigma -> -sigma symmetry used in §4.
    for y in range(32):
        a3, a5 = jumps(y, 3), jumps(y, 5)
        assert all(a5[(t - 12) % 32] == -a3[t] for t in range(32))
        assert sorted(t for t in range(32) if a3[t]) == sorted((3 * y + 1 - 4 * j) % 32 for j in (0, 1, 4, 7))
        assert [a3[(3 * y + 1 - 4 * j) % 32] for j in (0, 1, 4, 7)] == [-1, 1, -1, 1]
    print("jump arrays: sigma=3 changes sites 3y+1-4j, j = 0,1,4,7 by -1,+1,-1,+1; sigma=5 is that negated and moved by -12")
    # §4 sufficiency: the ten-mark list, all eleven stages.
    ten = (7, 10, 0, 8, 9, 18, 20, 19, 17, 27)
    for sigma, piv in ((3, 0), (5, 1)):
        c = certificate(ten, sigma, pivots=[piv], zs=[0])
        assert c, ("ten", sigma)
        print(f"§4 ten-mark list, sigma = {sigma}, pivot {piv}, z = 0: {c[2]} {c[3]}")
    # §6: the six certified orders, both shifts (any pivot, any z).
    six = ((0, 7, 2, 11, 16, 3, 25, 4, 1, 26), (1, 2, 3, 0, 10, 11, 20, 25, 4, 13),
           (1, 2, 3, 0, 10, 11, 20, 25, 4, 29), (0, 16, 23, 2, 3, 11, 25, 4, 1, 26),
           (0, 1, 2, 3, 10, 11, 12, 25, 13, 20), (0, 1, 2, 9, 24, 19, 8, 23, 10, 18))
    for idx, order in enumerate(six, 1):
        assert len(set(order)) == 10
        for sigma in (3, 5):
            c = certificate(order, sigma)
            assert c, ("six", idx, sigma)
        print(f"§6 class {idx}: certificate for sigma 3 and 5")
    # §7: the n = 67 eleven-mark window (marks from pair.md; check_pair_n67.py rederives them).
    n67 = (9, 16, 31, 30, 22, 1, 0, 22, 9, 23, 24)
    for sigma, z in ((1, -2), (3, -2), (5, -1), (7, 0)):
        c = certificate(n67, sigma, pivots=[0], zs=[z])
        assert c, ("n67", sigma)
        print(f"§7 n=67 marks, sigma = {sigma}, pivot 0, z = {z}: {c[2]} {c[3]}")
    print("ALL SIGN CERTIFICATES REPRODUCED")


if __name__ == "__main__":
    main()
