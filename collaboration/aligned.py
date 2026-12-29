"""An exact three-run filter with a common modulus for all total even lengths.

From the repo root, run python3 -B collaboration/aligned.py.
The finite calculations use integers only. See Triples.lean for the reduction.
"""
from bisect import bisect_left
from triples import EXAMPLES, actual


def ordered_hit(D, J, T, u, c):
    """For j = ell+d, find a compatible 1 <= d < j <= J, if one exists.

    The interval for each j is [V_j - T*2^(J-j), V_j) on a circle.
    Its minimum d among the W_d positions answers the ordering test.
    """
    if J < 2:
        return None
    M = 1 << (D+J)
    mask = M-1
    points = sorted((((u-c) << (J-d)) & mask, d) for d in range(1, J))
    values = [w for w, _ in points]
    size = len(points)
    # Segment tree over sorted W_d, storing minimum d in each subtree.
    tree = [J]*size + [d for _, d in points]
    for i in range(size-1, 0, -1):
        tree[i] = min(tree[i+i], tree[i+i+1])

    def query(left, right):
        left += size
        right += size
        best = J
        while left < right:
            if left & 1:
                best = min(best, tree[left])
                left += 1
            if right & 1:
                right -= 1
                best = min(best, tree[right])
            left //= 2
            right //= 2
        return best

    fixed = c << J
    for j in range(2, J+1):
        v = ((u << (J-j)) - fixed) & mask
        width = T << (J-j)
        if width >= M:
            return j, 1
        left = bisect_left(values, (v-width) & mask)
        right = bisect_left(values, v)
        if v < width:
            d = min(query(left, size), query(0, right))
        else:
            d = query(left, right)
        if d < j:
            return j, d
    return None


def aligned(B, H, groups):
    """Return a possible (a,b,m,j,d) or certify that k+m+n < H."""
    assert 0 < groups <= B < H
    for g in range(groups):
        a, b = g*B//groups+1, (g+1)*B//groups
        C = 3**b << (B-b)
        T = 3**(b-a) << (B-b)
        D = H-b
        for m in range(1, C.bit_length()):
            J = ((2*C*3**m) >> m).bit_length()-1
            modulus = 1 << (D+J)
            u = pow(3, -a, modulus)
            c = (pow(3, -a-m, modulus) << m) % modulus
            assert pow(3, a, modulus)*u % modulus == 1
            assert (pow(3, a+m, modulus)*c - (1 << m)) % modulus == 0
            hit = ordered_hit(D, J, T, u, c)
            if hit is not None:
                return a, b, m, *hit
    return None


def direct_hit(D, J, T, u, c):
    """Slow reference with the variable modulus, without ordered lookup."""
    for j in range(2, J+1):
        for d in range(1, j):
            M = 1 << (D+j)
            r = (u + ((c-u) << (j-d)) - (c << j)) % M
            if 1 <= (r or M) <= T:
                return j, d
    return None


def self_test():
    from random import Random
    rand = Random(306)
    for _ in range(5000):
        D, J = rand.randrange(1, 30), rand.randrange(2, 20)
        T = rand.randrange(1, 1 << (D+3))
        u, c = (rand.randrange(1 << (D+J)) for _ in range(2))
        ref = direct_hit(D, J, T, u, c)
        got = ordered_hit(D, J, T, u, c)
        assert ref == got, (D, J, T, u, c, ref, got)
    for B in range(2, 14):
        best = max(actual(s) for s in range(1, 1 << B, 2))
        for g in {1, min(4, B), B}:
            for H in range(B+1, best+1):
                assert aligned(B, H, g) is not None


if __name__ == "__main__":
    self_test()
    for B, best, _, s in EXAMPLES:
        assert actual(s) == best and s < 2**B
        assert aligned(B, best+1, B) is None
        a, b, m, j, d = aligned(B, best, B)
        print(f"B={B}, maximum={best}, witness={s}, first hit={(a,b,m,j,d)}")
