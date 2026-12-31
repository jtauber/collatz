"""Literal-integer check of the prefix laws (review of prefix.md).

For each start z in [x0, x0 + w 2^n) take its first n parity bits under
T(z) = (3z+1)/2 (odd), z/2 (even).  Keep z whose parity word is positive
(3^(ones so far) > 2^i for all i) of weight k = c_n.  Split by the last bit.
For every j compute the exact total variation between the laws of z mod 2^j in
the two cells, and compare it with tv_exact.analyse (weight DP).  Also check
the cell sizes w*N_b, and that the law of z mod 2^j is uniform on the residues
that share a weight (so the weight carries the full distance).
"""
from fractions import Fraction
from collections import Counter
from tv_exact import analyse, least_count, is_tie


def cells(n, k, x0, w):
    out = [Counter(), Counter()]
    for z0 in range(x0, x0 + w * (1 << n)):
        z, ones, ok = z0, 0, True
        last = 0
        for i in range(1, n + 1):
            last = z & 1
            if last:
                ones += 1
                z = (3 * z + 1) >> 1
            else:
                z >>= 1
            if 3 ** ones <= 1 << i:
                ok = False
                break
        if ok and ones == k:
            out[last][z0] += 1
    return out


def check(n, x0, w):
    k = least_count(n)
    _, (N0, N1), res = analyse(n)
    c = cells(n, k, x0, w)
    sizes = (sum(c[0].values()), sum(c[1].values()))
    assert sizes == (w * N0, w * N1), (n, x0, w, sizes)
    worst = 0
    for j in range(1, n):
        mod = 1 << j
        law = [Counter(), Counter()]
        for b in (0, 1):
            for z in c[b]:
                law[b][z % mod] += 1
        keys = set(law[0]) | set(law[1])
        tv = Fraction(sum(abs(law[0][r] * sizes[1] - law[1][r] * sizes[0]) for r in keys),
                      2 * sizes[0] * sizes[1])
        assert tv == res[j][0], (n, x0, w, j, tv, res[j][0])
        # uniformity within a weight class: weight of the j-prefix of residue r
        for b in (0, 1):
            byweight = {}
            for r, v in law[b].items():
                y, ones = r, 0
                for i in range(j):
                    if y & 1:
                        ones += 1
                        y = (3 * y + 1) >> 1
                    else:
                        y >>= 1
                byweight.setdefault(ones, set()).add(v)
            assert all(len(s) == 1 for s in byweight.values()), (n, j, b)
        worst = j
    return sizes, worst


if __name__ == "__main__":
    runs = []
    for n in (5, 10, 13):
        for x0 in (0, 1, 12345, 3 * (1 << n) + 7, 10 ** 12 + 3):
            for w in (1, 2, 3):
                runs.append((n, x0, w))
    runs += [(18, 0, 1), (18, 10 ** 12 + 3, 1), (18, 12345, 3), (21, 0, 1)]
    for n, x0, w in runs:
        assert is_tie(n)
        sizes, last = check(n, x0, w)
        print("n=%d x0=%d w=%d cells=%s: TV(z mod 2^j) equals the DP value for all 1<=j<=%d;"
              " uniform within each weight class" % (n, x0, w, sizes, last))
    print("PASS")
