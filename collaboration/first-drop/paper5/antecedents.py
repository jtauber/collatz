"""Reproduce the two-row comparison and local obstruction in priority.md.

The gap-one blocks are in Lynn Garner (1985), Table 4. The gap-four
anchors and tails are Lyapunov Weaver's, rStation 179, section 2.
This tests only the named identities and our deductions from them.
It is independent of the Paper 5 checker. Run with python3 -B antecedents.py.
"""
from itertools import product


def walk(x, length, *, protected=True):
    weight = 0
    slope_numerator = 1
    for j in range(1, length + 1):
        if x % 2:
            x = 3*x + 1
            weight += 1
            slope_numerator *= 3
        x //= 2
        if protected:
            assert slope_numerator > 1 << j
    return x, weight


def compare_garner():
    # Identify the weight-three rows by their input residues and outputs.
    # Neither member of a pair can have positive slope at step 8.
    expected = [(151, 16), (179, 19)]
    for u, out in expected:
        for j in (0, 1):
            assert walk(u+j, 8, protected=False) == (out+j, 3)
    assert 3**3 < 2**8
    print("Both length-eight Garner blocks preserve gap one.")


def compare_loops():
    m = 1 << 20
    anchors = [(-b * pow(3**13 - m, -1, m)) % m
               for b in (3967519, 4114975)]
    assert anchors == [254715, 467707]
    loops = list(zip(anchors, (387289, 711136)))
    for u, out in loops:
        for j in (0, 4):
            assert walk(u+j, 20) == (out+j, 13)

    # Invert the affine numerators of the two published 34-step tails.
    tail = [(-c * pow(3**22, -1, 1 << 34)) % (1 << 34)
            for c in (165490842749, 39966604313)]
    assert tail == [7435082747, 7435082751]
    for x in tail:
        assert walk(x, 34) == (13581056558, 22)
    for p in range(8):
        length = 20*p + 34
        modulus = 1 << length
        inv = pow(3**13, -1, modulus)
        seen = set()
        for choices in product(loops, repeat=p):
            x = tail[0]
            for u, out in reversed(choices):
                x = (u + m * inv * (x-out)) % modulus
            assert x not in seen
            seen.add(x)
            end, weight = walk(x, length)
            assert weight == 13*p + 22
            assert walk(x+4, length) == (end, weight)
        assert len(seen) == 1 << p
        print(f"{p} slots, {len(seen)} distinct classes, length {length}")


def check_obstruction():
    labels = (1, -1, 1, -1, 1, 1, -1, -1)
    for y, sigma in product(range(32), (1, 3, 5, 7)):
        delta = [0]*32
        for j in range(8):
            t = (3*y + 1 - 4*j) % 32
            delta[t] = (labels[(j+sigma) % 8] - labels[j]) // 2
        # These two linear invariants survive arbitrary sums at fixed y parity.
        assert all(sum(delta[r::4]) == 0 for r in range(4))
        assert all(v == 0 for v in delta[y % 2::2])
    print("All 128 single-mark updates preserve the obstruction.")


def check_stages():
    # A direct small-date check of Claude's observation. Compute the signed
    # indicator at each source, without the 32-site update formula.
    for n, k, count in ((5, 4, 1), (10, 7, 12), (13, 9, 55)):
        m = 1 << (n-2)
        assert 2**(n+1) < 3**k and 3**(k+1) < 2**(n+3)
        departures = set()
        votes = [0]*(32*m)
        for start in range(32*m):
            x, power, suffix = start, 1, 0
            for i in range(1, n+4):
                bit = x % 2
                x = (3*x+1)//2 if bit else x//2
                power *= 3**bit
                if power < 1 << i:
                    if i > n:
                        votes[start] = 1
                    break
                if i == n-2 and power == 3**(k-1):
                    departures.add(start % m)
                if i in (n-1, n):
                    suffix = 2*suffix + bit
                if i == n and (suffix != 2 or power != 3**k):
                    break
            else:
                votes[start] = -1
        assert len(departures) == count
        for w in (1, 3, 5, 7):
            # Translating by rho visits the entire residue class modulo m.
            changes = {x % m for x, v in enumerate(votes)
                       if votes[(x+4*w*m) % len(votes)] != v}
            assert changes == departures
        print(f"Date {n}: {count} stage boundaries, all four odd shifts.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that all checks execute.")
    compare_garner()
    compare_loops()
    check_obstruction()
    check_stages()
