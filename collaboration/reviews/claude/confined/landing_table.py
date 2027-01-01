"""Independent check of confined.md section 7 (Claude review, 1 Jan 2027).

Shares no code with verify_exits.py.  Two separate enumerations:

 forward  : follow the odd map from each start x in (Y/2, Y] with
            x = 5 mod 32 (v=4) or x = 21 mod 128 (v=6).  Record the first odd
            iterate <= M, the number of odd steps k and total valuation s,
            and keep the start only if every odd iterate strictly between x
            and the landing lies in (M, 3Y/8].
 backward : breadth-first search of inverse odd steps from every odd a <= M,
            through intermediate odd vertices in (M, 3Y/8], ending at a start
            in (Y/2, Y] whose first forward valuation is 4 or 6.

The two maps start -> (a, k, s) must agree.  Then group by cell (a, k, s).
Run: python3 -I -B landing_table.py  (from this folder or anywhere).
"""
from collections import Counter, deque

Y = 2 ** 18
CAP = 3 * Y // 8          # 3Y/8 is an integer here
assert 8 * CAP == 3 * Y


def v2(n):
    return (n & -n).bit_length() - 1


def forward_label(x, M):
    """Return (a, k, s) or None."""
    k = s = 0
    z = x
    while True:
        t = 3 * z + 1
        e = v2(t)
        z = t >> e
        k += 1
        s += e
        if z <= M:
            return (z, k, s)
        if z > CAP:          # strictly between x and the landing: must be <= 3Y/8
            return None
        if k > 10_000:       # cannot happen below 3Y/8 unless a cycle; flag it
            raise RuntimeError("no landing within 10000 odd steps from %d" % x)


def forward_table(M):
    out = {4: {}, 6: {}}
    for v, res, mod in ((4, 5, 32), (6, 21, 128)):
        x = Y // 2 + 1
        x += (res - x) % mod
        while x <= Y:
            assert v2(3 * x + 1) == v
            lab = forward_label(x, M)
            if lab is not None:
                out[v][x] = lab
            x += mod
    return out


def backward_table(M):
    out = {4: {}, 6: {}}
    queue = deque()
    for a in range(1, M + 1, 2):
        queue.append((a, a, 0, 0))   # vertex, target, odd steps so far, valuation so far
    seen = set()
    while queue:
        z, a, k, s = queue.popleft()
        e = 1
        while True:
            num = (z << e) - 1
            if num > 3 * Y:          # then the predecessor exceeds Y
                break
            if num % 3 == 0:
                x = num // 3         # odd, since num is odd
                if M < x <= CAP:
                    assert x not in seen
                    seen.add(x)
                    queue.append((x, a, k + 1, s + e))
                elif Y // 2 < x <= Y and e in (4, 6):
                    assert x not in out[e]
                    out[e][x] = (a, k + 1, s + e)
            e += 1
    return out


def main():
    print("Y =", Y, " cap 3Y/8 =", CAP)
    print(" M  starts4 starts6 common_cells cross_pairs  biggest_cell(a,k,s) c4 c6  "
          "biggest_by_sum")
    for M in (1, 5, 11, 31, 101):
        f = forward_table(M)
        b = backward_table(M)
        assert f == b, "forward and backward disagree at M=%d" % M
        c4 = Counter(f[4].values())
        c6 = Counter(f[6].values())
        common = sorted(set(c4) & set(c6))
        pairs = sum(c4[q] * c6[q] for q in common)
        big = max(common, key=lambda q: (c4[q] * c6[q], q))
        big_sum = max(common, key=lambda q: (c4[q] + c6[q], q))
        print("%3d %7d %7d %12d %11d   %-20s %3d %3d   %s" % (
            M, len(f[4]), len(f[6]), len(common), pairs, big, c4[big], c6[big], big_sum))
    # The worked example in the text.
    f = forward_table(1)
    c4 = Counter(f[4].values())
    c6 = Counter(f[6].values())
    q = (1, 19, 48)
    print("cell (1,19,48): v=4 count", c4[q], " v=6 count", c6[q],
          " product", c4[q] * c6[q])
    # Sanity on the cell: every start in it lies in its progression and
    # reaches 1 with 19 odd steps and 48 halvings.
    for v, mod, res in ((4, 32, 5), (6, 128, 21)):
        for x, lab in f[v].items():
            if lab == q:
                assert x % mod == res and Y // 2 < x <= Y
    print("forward and backward enumerations agree start by start for all five M")


if __name__ == "__main__":
    main()
