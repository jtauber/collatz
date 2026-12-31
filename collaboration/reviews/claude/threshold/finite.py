"""Independent recount of the finite checks in astra-31/threshold.md, section 2
("Finite check of the conventions") and the map check of section 1.

Review sanity check by a Claude subagent. Python 3 standard library only.
Run from this folder:  python3 -B finite.py

1. Short first-passage cylinders on [8192, 16384) at X = 2, 3, 4, 8, with
   s_X = floor(log2(2Y/X)) shortcut steps.  Words are enumerated backwards as
   letter sequences (l_1, l_2, ...) read from the endpoint; each defines the
   ternary class y = b_w mod 3^k, computed by running the forward blocks from
   the root 0.  Maximal classes are kept; hits are counted by y mod 8.  The
   same target set is then found forwards from every start below 16384.
2. The shortcut / unshortened correspondence: for x < v, x reaches 2v under
   the unshortened map iff x reaches v under the shortcut map.  Checked as
   m'(2v) = m(v) whenever m(v) < v, m'(y) = m(y) for odd y, and the event
   identity  B m'(2v) < 2v  <=>  B m(v) < 2v  for B = 3, 4, 8, 16, 32.
"""

from fractions import Fraction
import math

Y0 = 8192
LO, HI = Y0, 2 * Y0


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def first_passage_words(X, smax):
    """All inverse letter words whose gain first reaches X with total length <= smax."""
    out = []

    def rec(word, k, s):
        for l in range(1, smax - s + 1):
            k2, s2 = k + 1, s + l
            if Fraction(3 ** k2, 2 ** s2) >= X:
                out.append(tuple(word + [l]))
            else:
                rec(word + [l], k2, s2)

    rec([], 0, 0)
    return out


def residue(word):
    """b_w mod 3^k: run the forward blocks (last letter first) from the root 0."""
    k = len(word)
    Q = 3 ** k
    x = 0
    for l in reversed(word):
        x = (3 * x + 1) * pow(2, -l, Q) % Q
    return x, k


def admissible(y, word):
    for l in word:
        num = (2 ** l) * y - 1
        if num % 3:
            return False
        y = num // 3
    return True


def short_check(X):
    sX = int(math.floor(math.log2(2 * Y0 / X)))
    words = first_passage_words(X, sX)
    cyl = sorted({residue(w) for w in words}, key=lambda rk: rk[1])
    maximal = []
    for r, k in cyl:
        if not any(r % 3 ** k2 == r2 for r2, k2 in maximal if k2 <= k):
            maximal.append((r, k))
    hits = {y for y in range(LO, HI) if any(y % 3 ** k == r for r, k in maximal)}
    # direct check of a sample of the cylinder description
    for y in range(LO, LO + 2000):
        direct = any(admissible(y, w) for w in words)
        assert direct == (y in hits), (X, y)
    # forward search: every start below HI, at most sX shortcut steps
    fwd = set()
    for x in range(1, HI):
        v, K = x, 0
        for n in range(1, sX + 1):
            if v % 2:
                K += 1
            v = T(v)
            if LO <= v < HI and 3 ** K >= X * 2 ** n:
                fwd.add(v)
    by8 = [sum(1 for y in hits if y % 8 == a) for a in range(8)]
    return sX, len(words), len(maximal), len(hits), by8, fwd == hits


def least_ancestors(N, step):
    m = [0] * (N + 1)
    for x in range(1, N + 1):
        v = x
        if m[v] == 0:
            m[v] = x
        while True:
            v = step(v)
            if v <= x:
                break
            if v <= N and m[v] == 0:
                m[v] = x
    return m


def unshortened(x):
    return x // 2 if x % 2 == 0 else 3 * x + 1


def map_check(N):
    m = least_ancestors(N, T)
    mu = least_ancestors(N, unshortened)
    odd_ok = all(m[y] == mu[y] for y in range(1, N + 1, 2))
    even_ok = all(mu[2 * v] == m[v] for v in range(1, N // 2 + 1) if m[v] < v)
    ev = {}
    for B in (3, 4, 8, 16, 32):
        ev[B] = all((B * mu[2 * v] < 2 * v) == (B * m[v] < 2 * v)
                    for v in range(1, N // 2 + 1))
    return odd_ok, even_ok, ev


if __name__ == "__main__":
    print("Short first-passage cylinders on [8192, 16384)")
    print("X  s_X  words  maximal  hits  by y mod 8                      forward==cylinders")
    for X in (2, 3, 4, 8):
        sX, nw, nm, nh, by8, same = short_check(X)
        print(f"{X}  {sX:3d}  {nw:5d}  {nm:7d}  {nh:4d}  {by8}  {same}")
    for N in (16384, 1 << 20):
        odd_ok, even_ok, ev = map_check(N)
        print(f"Map check up to {N}: odd m'=m {odd_ok}; even m'(2v)=m(v) when m(v)<v {even_ok}; "
              f"event identity {ev}")
