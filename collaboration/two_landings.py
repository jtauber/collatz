"""Small exact checks for the two-run reverse search in request 5.

Recheck the bound on m. Test real orbits and the modular reduction,
including exponent signs, the shared dictionary and both possible word offsets.
For the full 96-bit search see audit96.py and Search96.md.
"""


def v2(n):
    assert n > 0
    return (n & -n).bit_length()-1


def block(s):
    k = v2(s+1)
    assert k > 0
    e = 3**k*((s+1) >> k) - 1
    d = v2(e)
    return k, d, e >> d


def test(k, m, ell, d, t, D, B, R, w):
    q = ell+d
    base = q//R*R
    v = ell-base
    M = 3**D
    F = M*3**m
    assert 0 < t < 2**B and 2**(R+B+w) < M
    assert -d <= v < R
    x = ((3**m-2**m)*pow(2, v, F)) % F
    y = pow(2, -base, M)
    # The same two residues using nonnegative stream indices as in Lean.
    L = ((q+R-1)//R)*R
    assert x == ((3**m-2**m)*pow((F+1)//2, L, F)*pow(2, L+v, F)) % F
    assert y == pow((M+1)//2, base, M)
    rhs = ((3**m-2**m)*pow(2, ell, F)-3**m-pow(2, m+q, F)*t) % F
    delta = (x-y*3**m) % F
    assert (rhs == 0) == (delta == (t << (q-base+m)))
    if rhs == 0:
        assert k >= D and 0 < (delta << w) < F
        word_x, word_y = (x << w)//F, (y << w)//M
        assert (word_x-word_y) % 2**w in (0, 1)
        return (word_x-word_y) % 2**w
    return None


def packed():
    # A running residue across block boundaries, independent of the
    # modular powers computed separately for each block in Lean.
    D, R, n = 51, 2**20, 9960
    M = 3**D
    assert 2**(45+32) < M and n*R >= 10439860591
    x = pow(2, -n*R, M)
    for _ in range(n):
        z, x = divmod(x << R, M)
        z = (z << 32) | ((x << 32)//M)
        for k in range(5):
            z &= z >> (1 << k)
        assert not z
    assert x == 1
    print(f"No 32 consecutive ones across {n*R:,} shifts at depth {D}")


def main():
    packed()
    seen = set()
    hits = misses = 0
    for k in range(8, 257):
        for r in range(1, 16, 2):
            s = (r << k)-1
            first, ell, u = block(s)
            m, d, t = block(u)
            assert first == k and 3**k*r == (u << ell)+1
            assert 3**(k+m)*r+(3**m << ell) == 3**m+2**(ell+m)+(t << (ell+m+d))
            assert 3**k <= 1 << (ell+d+t.bit_length())
            for R in range(1, 9):
                for w in range(1, 5):
                    B = t.bit_length()
                    if 2**(R+B+w) >= 3**k:
                        continue
                    step = test(k, m, ell, d, t, k, B, R, w)
                    assert step is not None
                    seen.add(step)
                    hits += 1
                    assert test(k, m, ell, d, t-1, k, B, R, w) is None
                    misses += 1
    assert seen == {0, 1}
    print(f"Checked {hits:,} true matches and {misses:,} altered landings")
    D, R, w = 661800, 2**20, 96
    assert 2**(R+45+w) < 3**D
    print("The 96-bit filter has sufficient precision")
    qmin, qmax = 410278193, 10439860591-6586818670-74
    assert (qmin//R, qmax//R) == (391, 3674)
    print(f"{3674-391+1:,} dictionary keys, {D=}, {R=}, {w=}, 50 streams")


if __name__ == "__main__":
    main()
