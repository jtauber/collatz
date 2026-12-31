"""Independent recount of the example in astra-31/transfer.md, "Independent checks requested".

Hits on the integers are found forwards: M(y) >= X exactly when some odd x < y/X has y on its
odd-map orbit with gain 3^k/2^s >= X. So every root x < Y/X is followed to 1, and each odd y <= Y
reached with enough gain is marked. Short first-passage words are found backwards, as letter
sequences, and their cylinders are computed as residues mod 3^k. Exact integer arithmetic."""
from fractions import Fraction
import sys


def S(x):
    x = 3 * x + 1
    v = (x & -x).bit_length() - 1
    return x >> v, v


def hits(Y, X):
    """Odd y <= Y with M(y) >= X, found forwards from every root."""
    marked = set()
    for x in range(1, Y // X + 1, 2):
        y, k, s = x, 0, 0
        while y != 1:
            y, v = S(y)
            k += 1
            s += v
            if y <= Y and 3 ** k >= X * 2 ** s:
                marked.add(y)
    return marked


def short_words(X, m):
    """First-passage inverse words (letters read from the endpoint) with total length s <= m."""
    out = []

    def go(word, g, s):
        for l in range(1, m - s + 1):
            g2 = g * Fraction(3, 2 ** l)
            if g2 >= X:
                out.append(word + [l])
            else:
                go(word + [l], g2, s + l)
    go([], Fraction(1), 0)
    return out


def cylinder(word):
    """The residue class mod 3^k on which the word is admissible: run the forward map from 0."""
    q = Fraction(0)
    for l in reversed(word):
        q = (3 * q + 1) / 2 ** l
    k = len(word)
    Q = 3 ** k
    return q.numerator * pow(q.denominator, -1, Q) % Q, k


def maximal(cyls):
    cyls = sorted(set(cyls), key=lambda c: c[1])
    keep = []
    for a, k in cyls:
        if not any(k >= k2 and a % 3 ** k2 == a2 for a2, k2 in keep):
            keep.append((a, k))
    return keep


Y = 65536
for X, m in [(4, 14), (8, 13)]:
    assert 2 ** m <= Y / X < 2 ** (m + 1)
    words = short_words(X, m)
    maxc = maximal([cylinder(w) for w in words])
    short = {y for y in range(1, Y + 1, 2) if any(y % 3 ** k == a for a, k in maxc)}
    allh = hits(Y, X)
    # every short hit must also be found forwards: the two routes are independent
    assert short <= allh, sorted(short - allh)[:5]
    print(f"Y={Y} X={X} m={m}: {len(words)} short first-passage words, {len(maxc)} maximal cylinders, "
          f"{len(short)} short hits, {len(allh)} hits in total")
