"""Upper bounds for three consecutive odd runs of the shortcut Collatz map.

Run python3 -B collaboration/triples.py from the repository root.
This is an experimental integer checker, independent of the Lean certificates.
"""

from itertools import product


def collision(D, T, u, c, extra=0):
    """Return a possible (ell, ell+d) after clipping shifts at D, or None.

    V_i = u + (c-u) 2^i, W_j = c 2^j in Z/2^D. As i decreases,
    insert W_(i+1). The two legal upper buckets are tested modulo 2^D.
    A bucket hit can be spurious. Absence of a hit excludes every match.
    """
    # For total even length j < extra we must use only D+j bits.
    # All other shifts can use the common precision D+extra.
    diff = c-u
    for j in range(2, extra):
        smask = (1 << (D+j))-1
        x = u - (c << j)
        for i in range(1, j):
            if ((x + (diff << i)) & smask) <= T:
                return i, j
    D += extra
    bits = T.bit_length()
    if bits >= D:
        return D, D
    mask = (1 << D) - 1
    high_mask = (1 << (D-bits)) - 1
    seen = {0: (0, D)}
    for i in range(D, 0, -1):
        if i < D and i+1 >= extra:
            w = (c << (i+1)) & mask
            k = w >> bits
            if k not in seen or w < seen[k][0]:
                seen[k] = (w, i+1)
        v = (u + (diff << i)) & mask
        x = v >> bits
        # Within a bucket a real match must point forwards, since T < M/2.
        if x in seen and seen[x][0] < v:
            return i, seen[x][1]
        prev = (x-1) & high_mask
        if prev in seen:
            return i, seen[prev][1]
    return None


def triple(B, H, groups, extra=0):
    """Certify k+m+n < H for every odd start below 2^B, or return a failed bin."""
    assert 0 < groups <= B < H and extra >= 0
    for g in range(groups):
        a, b = g*B//groups+1, (g+1)*B//groups
        D = H-b
        M = 1 << (D+extra)
        T = 3**(b-a) << (B-b)
        u = pow(3, -a, M)
        assert 3**a * u % M == 1
        c = u
        # The recurrence multiplies by 2/3 modulo M. Since M^2 = 1 mod 3,
        # adding this multiple of M makes the numerator divisible by 3.
        for m in range(1, D+extra+1):
            x = 2*c
            c = ((x + ((-x*(M % 3)) % 3)*M)//3) % M
            if (hit := collision(D, T, u, c, extra)) is not None:
                return a, b, m, hit
        assert c == 0  # Covers all m >= D+extra.
    return None


def run(s):
    """Return odd length, even length and next odd start."""
    k = ((s+1) & -(s+1)).bit_length()-1
    t = 3**k*((s+1) >> k)-1
    ell = (t & -t).bit_length()-1
    return k, ell, t >> ell


def actual(s):
    k, ell, t = run(s)
    m, d, v = run(t)
    n, _, _ = run(v)
    return k + m + n


# For singleton groups, verify the bounds by a second, slower enumeration
# without the bucket sweep or the recurrence for c.
def direct(B, H, extra):
    seen = 0
    for k in range(1, B+1):
        D = H-k
        L = D+extra
        top = 1 << L
        u = pow(3, -k, top)
        T = 1 << (B-k)
        for m in range(1, L+1):
            c = ((1 << m)*pow(3, -(k+m), top)) % top
            for j in range(2, L+1):
                mod = 1 << (D+min(j, extra))
                v = u - (c << j)
                for i in range(1, j + int(j == L)):
                    assert (v + ((c-u) << i)) % mod > T
                    seen += 1
    return seen


EXAMPLES = [
    # B, maximum, extra bits, attaining odd start
    (35, 43, 16, 18420702975),
    (47, 60, 16, 101003068178431),
    (49, 60, 16, 101003068178431),
    (81, 89, 20, 2391268873783466358996991),
]


def self_test():
    # Compare absence of bucket collisions with all ordered shifts at small D.
    for D in range(2, 7):
        M = 1 << D
        shifts = [(i, j) for i in range(1, D) for j in range(i+1, D+1)] + [(D, D)]
        for u, c in product(range(1, M, 2), range(0, M, 2)):
            best = min((u + ((c-u) << i) - (c << j)) % M for i, j in shifts)
            if best:
                assert collision(D, best, u, c) is not None
    for B in range(2, 16):
        maximum = max(actual(s) for s in range(1, 1 << B, 2))
        for g, extra in product({1, min(4, B), B}, (0, 3, 10)):
            for H in range(B+1, maximum+1):
                assert triple(B, H, g, extra) is not None
            assert triple(B, 3*B+10, g, extra) is None


if __name__ == "__main__":
    self_test()
    for B, best, extra, s in EXAMPLES:
        assert 0 < s < 2**B and s % 2 == 1 and actual(s) == best
        assert triple(B, best+1, B, extra) is None
        assert triple(B, best, B, extra) is not None
        count = direct(B, best+1, extra)
        print(f"B={B}, maximum={best}, witness={s}, direct tests={count:,}")
    for B, groups in [(128, 32), (256, 32)]:
        for extra in (0, 2*B.bit_length()+4):
            for H in range(B+1, 3*B+11):
                if triple(B, H, groups, extra) is None:
                    print(f"B={B}, groups={groups}, extra={extra}, total at most {H-1}")
                    break
