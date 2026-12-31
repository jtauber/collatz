"""Independent check of ternary.md sections 1-2 (Claude, review of 987b0e5a).

Shares no code with ternary.py or check.py.  Positive words are enumerated
by depth-first search over parity bits.  For each word the correction C,
the representative 0 <= z < B and the terminal y are computed from
B*y = P*z + C, and the word is replayed by literal Collatz steps.

Checks:
  1. 0 <= y < P for every word; replay gives the word and y.
  2. The note's pull-back recursion for F_{n,k,b} equals the histogram of
     terminal states: evaluated at every residue for n <= 18, and on
     supports (bijective pull-back, confirmed pointwise) for n <= 29.
  3. Exact grid: floor(4z/B) == floor(4y/P) for every word, so G_b = D_b
     at every multiple of B/4; D_b and G_b compared at all 32 grid points
     of a period for every width 1..8 (n <= 24).
  4. The 16 stored bins of split.txt (n <= 29) from the integers z and
     separately from the terminal states with the grid rule; the stored
     win rows recomputed; every win endpoint through 70 on the grid.
  5. Exactly two words have floor(A) = 0; max floor(A) <= floor(k/3);
     the tag rule recovers z for 2^r > floor(k/3).
  6. How often the eighth grid fails (the grid claim is not extendable).
  7. The small arithmetic facts of section 2 and the two-bit corrections.
  8. Section 3: 3A equals the sum of 2^(-H_i) over the times just before
     each one, and is at most the sum over all 0 <= i <= m (exact, n <= 21);
     A <= k/3 exactly.
"""
import sys
from array import array
from fractions import Fraction
from pathlib import Path

SPLIT = Path(__file__).resolve().parents[3] / "first-drop/onebit/split.txt"


def count_k(n):
    a = 0
    while 3**a < 2**n:
        a += 1
    return a


def is_tie(n):
    k = count_k(n)
    return 2**(n+1) < 3**k and 3**(k+1) < 2**(n+3)


def T(x):
    return x // 2 if x % 2 == 0 else (3*x+1) // 2


# label: +1 if the next three shortcut steps contain fewer than two odd steps
def lab_from_steps(y):
    ones = 0
    for _ in range(3):
        ones += y % 2
        y = T(y)
    return 1 if ones < 2 else -1


LAB = [lab_from_steps(r) for r in range(8)]
assert LAB == [1, -1, 1, -1, 1, 1, -1, -1], LAB


def words(n, k):
    """Yield (bits as int with bit i = parity at step i, C) for positive words."""
    # minimal weight at time t: 3^a > 2^t (strict; equality impossible for t>0)
    cmin = [count_k(t) for t in range(n+1)]
    stack = [(0, 0, 0, 0)]  # t, a, bits, C
    while stack:
        t, a, bits, C = stack.pop()
        if t == n:
            if a == k:
                yield bits, C
            continue
        for bit in (0, 1):
            a2 = a + bit
            if a2 > k or a2 + (n - t - 1) < k or a2 < cmin[t+1]:
                continue
            C2 = 3*C + (1 << t) if bit else C
            stack.append((t+1, a2, bits | (bit << t), C2))


class Words:
    """Compact storage: last bit, representative z, terminal y, floor(C/P)."""
    def __init__(self):
        self.b, self.z, self.y, self.fA = (array('b'), array('q'),
                                           array('q'), array('q'))

    def append(self, t):
        b, z, y, fA = t
        self.b.append(b); self.z.append(z); self.y.append(y); self.fA.append(fA)

    def __len__(self):
        return len(self.b)

    def __iter__(self):
        return zip(self.b, self.z, self.y, self.fA)


def enumerate_words(n, replay=True):
    k = count_k(n)
    B, P = 1 << n, 3**k
    Pinv = pow(P, -1, B)
    out = Words()
    for bits, C in words(n, k):
        z = (-C * Pinv) % B
        num = P*z + C
        assert num % B == 0
        y = num // B
        assert 0 <= y < P, "terminal out of range"
        if replay:
            x = z
            for i in range(n):
                assert x % 2 == (bits >> i) & 1, "replay parity"
                x = T(x)
            assert x == y, "replay terminal"
        b = (bits >> (n-1)) & 1
        out.append((b, z, y, C // P))       # floor(A), A = C/P
    return out


def pullback_hist(n):
    """Literal evaluation of the recursion in ternary.md section 1, at every
    residue y modulo 3^a (dense; used for n <= 18)."""
    k = count_k(n)
    cmin = [count_k(t) for t in range(n+1)]
    prev = {0: [1]}           # time 0: one empty word, residue mod 3^0
    cells = None
    for t in range(1, n+1):
        cur = {}
        for a in range(max(cmin[t], k-(n-t)), min(t, k)+1):
            M = 3**a
            f0 = f1 = None
            if a in prev:                          # last bit 0
                par = prev[a]
                f0 = [par[(2*y) % M] for y in range(M)]
            if a-1 in prev:                        # last bit 1
                par, M1 = prev[a-1], 3**(a-1)
                f1 = [par[((2*y-1)//3) % M1] if y % 3 == 2 else 0
                      for y in range(M)]
            if t == n:
                cells = (f0 or [0]*M, f1 or [0]*M)
            else:
                if f0 is None:
                    cur[a] = f1
                elif f1 is None:
                    cur[a] = f0
                else:
                    cur[a] = [u+v for u, v in zip(f0, f1)]
        prev = cur
    return cells


def pullback_sparse(n):
    """The same recursion on supports.  The pull-back maps y -> 2y mod 3^a
    and y -> (2y-1)/3 mod 3^(a-1) (on y = 2 mod 3) are bijections, so each
    parent residue has exactly one preimage; it is found by inversion and
    the literal pull-back map is re-applied to confirm it."""
    k = count_k(n)
    cmin = [count_k(t) for t in range(n+1)]
    prev = {0: {0: 1}}
    cells = None
    for t in range(1, n+1):
        cur = {}
        for a in range(max(cmin[t], k-(n-t)), min(t, k)+1):
            M = 3**a
            inv2 = pow(2, -1, M)
            f = [{}, {}]
            if a in prev:
                for s, c in prev[a].items():
                    y = (s * inv2) % M
                    assert (2*y) % M == s
                    f[0][y] = c
            if a-1 in prev:
                M1 = 3**(a-1)
                for s, c in prev[a-1].items():
                    y = ((3*s + 1) * inv2) % M
                    assert y % 3 == 2 and ((2*y-1)//3) % M1 == s
                    f[1][y] = c
            if t == n:
                cells = f
            else:
                g = dict(f[0])
                for y, c in f[1].items():
                    g[y] = g.get(y, 0) + c
                cur[a] = g
        prev = cur
    return cells


def height_identity(n):
    """3A = sum over ones of 2^i/3^(A_i); 3A <= sum_{i<=n-1} 2^i/3^(A_i)."""
    k = count_k(n)
    P = 3**k
    count = 0
    for bits, C in words(n, k):
        A = Fraction(C, P)
        a, ones, allt = 0, Fraction(0), Fraction(0)
        for i in range(n):
            term = Fraction(2**i, 3**a)          # 2^(-H_i), H_i = a log2 3 - i
            assert term <= 1                      # H_i >= 0 (positivity)
            allt += term
            if (bits >> i) & 1:
                ones += term
                a += 1
        assert 3*A == ones and 3*A <= allt and A <= Fraction(k, 3)
        count += 1
    return count


def D_direct(W, B, P, x, w):
    """True votes: starts z in [x, x+wB) as integers."""
    D = [0, 0]
    for b, z, y, _ in W:
        # lifts z + iB in [x, x+wB)
        i0 = -((z - x) // B)          # smallest i with z+iB >= x
        for i in range(i0, i0 + w):
            zz = z + i*B
            assert x <= zz < x + w*B
            D[b] += LAB[(y + i*P) % 8]
    return D


def G_from_hist(F, B, P, x, w):
    """Proxy votes from terminal states only: B*y in [P*x, P*(x+wB))."""
    G = [0, 0]
    for b in (0, 1):
        for y, c in F[b].items():
            # lifts y + iP with B*(y+iP) >= P*x
            i0 = -((B*y - P*x) // (B*P))
            for i in range(i0 - 1, i0 + w + 1):
                yy = y + i*P
                if P*x <= B*yy < P*(x + w*B):
                    G[b] += c * LAB[yy % 8]
    return G


def split_rows():
    rows = []
    for line in SPLIT.read_text().splitlines():
        kind, *f = line.split()
        rows.append((kind, [int(v) for v in f]))
    return rows


def main():
    rows = split_rows()
    print("label table", LAB)

    # 7. arithmetic facts
    corr = {}
    for w2 in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        C, r = 0, 0
        for i, bit in enumerate(w2):
            if bit:
                C = 3*C + (1 << i)
                r += 1
        corr[w2] = (r, C)
        assert C < 3**r
    print("two-bit corrections (r, C') for 00,01,10,11:",
          [corr[w] for w in [(0, 0), (0, 1), (1, 0), (1, 1)]])
    for k in range(3, 80):
        packed = sum(Fraction(2**(v-1), 3**v) for v in range(1, k+1))
        assert packed == 1 - Fraction(2, 3)**k
        d1 = packed + Fraction(2**k - 2**(k-1), 3**k)
        d2 = packed + Fraction(2**(k+1) - 2**(k-1), 3**k)
        dd = packed + Fraction(2**(k-1) - 2**(k-2), 3**(k-1)) \
            + Fraction(2**k - 2**(k-1), 3**k)
        assert d1 == 1 - Fraction(2, 3)**k / 2 and d1 < 1
        assert d2 > 1 and dd > 1
    print("section 2 exceptional-word arithmetic: OK for 3 <= k < 80")
    print("section 3 identity 3A = sum over ones of 2^-H, words checked:",
          [height_identity(n) for n in (5, 10, 13, 18, 21)])

    # 4b. every stored win endpoint on the quarter (indeed half) grid
    ties = [n for n in range(5, 71) if is_tie(n)]
    wins = [(f[0], f[1], f[2], f[3], f[4]) for kind, f in rows if kind == "win"]
    assert sorted({w[0] for w in wins}) == ties
    on_quarter = all(x % ((1 << n) // 4) == 0 for n, _, x, _, _ in wins)
    on_half = all(x % ((1 << n) // 2) == 0 for n, _, x, _, _ in wins)
    print("win rows", len(wins), "ties", len(ties),
          "all on quarter grid:", on_quarter, "all on half grid:", on_half)

    bins = {}
    for kind, f in rows:
        if kind == "bins":
            n, k, cut, d, q, *v = f
            bins.setdefault(n, []).append(((q << n) >> d, v))

    print("n k words N0 N1 maxfloorA d=floor(k/3) zeroA eighth_fail "
          "grid_pts_checked")
    for n in [5, 10, 13, 18, 21, 24, 29]:
        k = count_k(n)
        B, P = 1 << n, 3**k
        W = enumerate_words(n, replay=(n <= 24))
        N = [sum(1 for w in W if w[0] == b) for b in (0, 1)]
        F = [{}, {}]
        for b, z, y, _ in W:
            F[b][y] = F[b].get(y, 0) + 1
        # 2. pull-back recursion
        if n <= 18:
            f0, f1 = pullback_hist(n)
            for b, f in ((0, f0), (1, f1)):
                dense = {y: c for y, c in enumerate(f) if c}
                assert dense == F[b], ("recursion", n, b)
        sp = pullback_sparse(n)
        assert sp[0] == F[0] and sp[1] == F[1], ("sparse recursion", n)
        # 3. exact grid per word, displacement, tag
        d = k // 3
        r = d.bit_length()             # 2^r > d
        maxA, zeroA, eighth = 0, 0, 0
        for b, z, y, fA in W:
            assert (4*z) // B == (4*y) // P, ("quarter grid", n, z)
            assert (2*z) // B == (2*y) // P and z // B == y // P
            if (8*z) // B != (8*y) // P:
                eighth += 1
            prox = (B*y) // P
            assert prox == z + fA             # floor(By/P) = z + floor(A)
            assert 0 <= fA <= d
            maxA = max(maxA, fA)
            zeroA += fA == 0
            # unique integer with tag z mod 2^r in [prox-d, prox]
            cands = [u for u in range(prox - d, prox + 1)
                     if u % (1 << r) == z % (1 << r)]
            assert cands == [z]
        assert zeroA == 2
        # 3b. votes at all 32 grid points of a period, widths 1..8
        pts = 0
        if n <= 21:
            for j in range(32):
                x = j * B // 4
                for w in range(1, 9):
                    assert D_direct(W, B, P, x, w) == G_from_hist(F, B, P, x, w)
                    pts += 1
        else:
            for j in [0, 1, 2, 5, 11, 16, 23, 31]:
                x = j * B // 4
                for w in (1, 3):
                    assert D_direct(W, B, P, x, w) == G_from_hist(F, B, P, x, w)
                    pts += 1
        # 4. stored bins: from integers z, and from terminal states only
        Pinv8 = pow(P, -1, 8)
        for x0, v in bins.get(n, []):
            hz, hy = [0]*16, [0]*16
            for b, z, y, _ in W:
                j = (-y * Pinv8) % 8          # zero-state lift X = z + jB
                X = z + j*B
                hz[8*b + ((X - x0) % (8*B)) // B] += 1
            for b in (0, 1):
                for y, c in F[b].items():
                    # grid rule: z < x0 iff B*y < P*x0  (x0 on the grid)
                    j = (-y * Pinv8) % 8 - (1 if B*y < P*x0 else 0)
                    hy[8*b + j % 8] += c
            assert hz == v and hy == v, ("bins", n, x0)
        for wn, w, x, A0, A1 in wins:
            if wn == n:
                xr = x % (8*B)
                assert D_direct(W, B, P, xr, w) == [A0, A1]
                assert G_from_hist(F, B, P, xr, w) == [A0, A1]
        print(n, k, len(W), N[0], N[1], maxA, d, zeroA, eighth, pts)
        sys.stdout.flush()
        del W, F
    print("PASS")


if __name__ == "__main__":
    main()
