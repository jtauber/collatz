"""Faster pure-Python variants of `pairs` (same pass/fail semantics, checked against the verbatim version).

pairs_masked : verbatim structure, but Newton multiplies by z mod 2^t instead of the full 3^a
pairs_chain  : one Newton inverse V = 3^-a_max mod 2^D0 per row, then u_j = V*3^(a_max-a_j) mod 2^D0
               (descending j, multiplier 3^(B/g) is small); masks via bytes.find on the bit string
"""
import sys
from pairs_ref import pairs

sys.set_int_max_str_digits(0)


def _small(a, D, T):
    M = 1 << D
    u = pow(3, -a, M)
    return all(((1-2**l)*u) % M > T for l in range(1, D+1))


def _masks(u, D, w):
    """Same test as the verbatim mask loop: is there a shift l in 1..D whose top-w window of (2^l u mod 2^D)
    equals X or X-1?  The window for shift l is bits [D-w-l, D-l) of u (zero-filled below bit 0)."""
    X = u >> (D-w)
    if not X > 1:
        return False
    s = format(u, "b").zfill(D) + "0"*w      # s[i] = bit D-1-i of u; zero fill for shifts past bit 0
    for v in (X, X-1):
        pat = format(v, "b").zfill(w)
        # window for shift l starts at string index l (bit D-1-l) ... (bit D-w-l): l in 1..D
        if s.find(pat, 1, D + w) != -1:
            return False
    return True


def pairs_masked(B, H, g=32):
    assert 1 <= g <= B < H
    for j in range(g):
        a, b = j*B//g + 1, (j+1)*B//g
        D, T = H-b, 3**(b-a) << (B-b)
        M = 1 << D
        if D <= 256:
            assert _small(a, D, T)
            continue
        if 485*b <= 306*(H-1-B):
            continue
        z = 3**a & (M-1)
        u, t = 1, 1
        while t < D:
            t = min(2*t, D)
            mask = (1 << t)-1
            u = (u * (2 - (((z & mask)*u) & mask))) & mask
        assert 0 < u < M and ((z*u) & (M-1)) == 1
        w = D - T.bit_length()
        assert w > 0
        X = u >> (D-w)
        assert X > 1
        for v in (X, X-1):
            live = M-1
            for i in range(w):
                column = (u << (w-i)) & (M-1)
                live &= column if (v >> i) & 1 else M-1-column
            assert live == 0
    return B + (179*(H-1)+305)//306


def pairs_chain(B, H, g=32):
    assert 1 <= g <= B < H
    act = []
    for j in range(g):
        a, b = j*B//g + 1, (j+1)*B//g
        D = H-b
        if D <= 256:
            assert _small(a, D, 3**(b-a) << (B-b))
            continue
        if 485*b <= 306*(H-1-B):
            continue
        act.append(j)
    if act:
        am = act[-1]*B//g + 1
        D0 = H - (act[0]+1)*B//g
        M0 = (1 << D0) - 1
        z = 3**am & M0
        u, t = 1, 1
        while t < D0:
            t = min(2*t, D0)
            mask = (1 << t)-1
            u = (u * (2 - (((z & mask)*u) & mask))) & mask
        assert (z*u) & M0 == 1
        V, prev = u, am
        for j in reversed(act):
            a, b = j*B//g + 1, (j+1)*B//g
            D = H-b
            if a != prev:
                V = (V * 3**(prev-a)) & M0
                prev = a
            uj = V & ((1 << D)-1)
            T = 3**(b-a) << (B-b)
            w = D - T.bit_length()
            assert w > 0
            assert _masks(uj, D, w)
    return B + (179*(H-1)+305)//306


def _ok(f, *args):
    try:
        f(*args)
        return True
    except AssertionError:
        return False


if __name__ == "__main__":
    import random, math
    random.seed(7)
    n = bad = 0
    for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 300):
        B = random.choice([random.randint(3, 300), random.randint(300, 5000), random.randint(5000, 40000)])
        g = random.choice([1, 2, 3, 8, 32, 32, 64, 128])
        if g > B:
            continue
        dmax = max((j+1)*B//g - j*B//g - 1 for j in range(g))
        H = max(B+1, B + 2 + math.floor(dmax*math.log2(3)) + random.randint(-5, 50))
        r = _ok(pairs, B, H, g)
        r1, r2 = _ok(pairs_masked, B, H, g), _ok(pairs_chain, B, H, g)
        n += 1
        if not (r == r1 == r2):
            bad += 1
            print("MISMATCH", B, H, g, r, r1, r2)
    print(n, "cases,", bad, "mismatches")
