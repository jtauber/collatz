"""Weight-two triple at every late upper-phase tie. Python 3.9+, stdlib only."""
from four import D, ROWS, check, head, positive, safe_backwards, walk
from eleven import certify

# t, f, V, full-length test n, in order k mod 3
ENDINGS = (
    (231, 145, 1751533880803388054315829239153633745911427952982508642415716421155238, 14040),
    (228, 143, 197591170700835606183372278950423877231144464158287979430767700407670, 13818),
    (230, 144, 440031182892358691386078847537252394026087650673820872078212254045222, 13872),
)
Y = (0, 3, 27, 6, 1, 22)
OFFSETS = {(1, 1, 0): -5, (1, 0, 1): -7, (0, 1, 1): -10}

# Each pair is (stage, next site). A chain begins at the indicated known site.
CHAINS = {
    1: (
        (0, [(0, 5)]),
        (0, [(0, 2), (4, 63), (6, 58), (5, 55), (0, 50), (6, 45),
             (2, 47), (5, 42), (2, 37), (1, 32), (0, 29), (6, 26),
             (5, 23), (0, 18), (4, 13)]),
        (26, [(0, 21)]), (58, [(0, 53)]), (0, [(0, 61)]),
    ),
    -1: (
        (0, [(1, 5), (2, 8), (0, 13), (4, 18), (3, 21), (0, 26),
             (6, 29), (0, 32), (1, 37), (2, 42), (4, 45)]),
        (0, [(6, 2), (5, 63), (0, 58), (6, 53)]), (0, [(1, 61)]),
    ),
}


def literal(n, t, f, V):
    k = (971*n)//1539
    while 3**k <= 1 << n:
        k += 1
    check(k % 2 == 1 and 9*(1 << (n-2)) < 3**k and 3**(k+1) < (1 << (n+3)),
          "standard width, odd k, upper phase")
    A, E = n-383-t, k-239-f
    p, q = (5*E-3*A)//3, (12*A-19*E)//3
    check(p >= 0 and q >= 24 and (19*p+5*q, 12*p+3*q) == (A, E), "loop counts")
    mod = 1 << (n+3)
    u = -6027*pow(D, -1, mod)
    U = (3737*pow(5, -1, mod) + (1 << (5*q))*pow(3, -(3*q-3), mod)
         *(V-31*pow(5, -1, mod))) % mod
    x = (u + (1 << (380+19*p))*pow(3, -(240+12*p), mod)*(U-u)) % mod + mod
    states = []
    for j, *_ in ROWS:
        z, word = walk(x-j, n-3)
        check(positive(word) and sum(word) == k-2, "full prefix")
        states.append(z)
    check(tuple((v-states[0]) % 64 for v in states) == Y, "full differences")
    print("  full example n k p q", n, k, p, q)


def paths():
    joins = head()
    check(13800*971 > 8699*1539 and 391*8700 > (69+96)*20000, "onset")
    for r, (t, f, V, n) in enumerate(ENDINGS):
        P, Q = 43+5*f-3*t, 72+12*t-19*f
        check((239+f) % 3 == r and P <= 75 and Q <= 96 and 8700 > 5*P, "constants")
        states = []
        for v, e, bridge, down in joins:
            y, tail = walk(v+3**e*V, t)
            check(sum(tail)+e == f, "final weight")
            for copies in (0, 1):
                check(safe_backwards(bridge+copies*down+tail, 0, 0), "barrier")
            states.append(y)
        check(tuple(y-states[0] for y in states) == Y, "integer target")
        print("k mod 3, t f P Q", r, t, f, P, Q)
        literal(n, t, f, V)


def changes():
    # Keep full votes (one unit per label). Repeated sites must be accumulated.
    def label(j):
        return 1 if sum(walk(j, 3)[1]) < 2 else -1
    neighbours = sorted({a-b for a in OFFSETS.values() for b in OFFSETS.values()})
    check(neighbours == [-5, -3, -2, 0, 2, 3, 5], "overlaps")
    inv = pow(9, -1, 64)
    rows = [[0]*64]
    for y in Y:
        jump = [dict() for _ in range(64)]
        for u in range(64):
            x = y+u*inv
            j, suffix = walk(x, 3)
            if sum(suffix) != 2:
                continue
            j2, suffix2 = walk(x+24*inv, 3)
            s = tuple(suffix)
            check(9*x-8*j == OFFSETS[s], "affine offset")
            check(suffix2 == suffix and (j2-j) % 8 == 3, "incoming label")
            a = (u-OFFSETS[s]) % 64
            check(a == (8*j-9*y) % 64, "site")
            jump[a][s] = label(j2)-label(j)
        row = rows[-1][:]
        for a, copies in enumerate(jump):
            if (a+9*y) % 8:
                check(not copies, "inactive site")
            else:
                check(copies.keys() == OFFSETS.keys() and len(set(copies.values())) == 1,
                      "three copies of the same jump")
                row[a] += next(iter(copies.values()))
        check(all(sum(row[r::8]) == 0 for r in range(8)), "zero-sum change")
        rows.append(row)
    check(rows[0][0] == 0 and rows[1][0] == -2, "pivot")
    for sign, stage in ((1, 0), (-1, 1)):
        r, bound = certify(rows, range(7), stage, sign, neighbours)
        print("branch sign, stage, residue, lower sum", sign, stage, r, bound)
        lower = {0: 1-sign*rows[stage][0]}
        for a, chain in CHAINS[sign]:
            for h, b in chain:
                check(any((a+d) % 64 == b for d in neighbours), "overlap")
                check(lower[a]+sign*rows[h][a] > 0, "strict at source")
                lower[b] = -sign*rows[h][b]
                a = b
        witness = [lower[a] for a in range(5, 64, 8)]
        check(sum(witness) == 4, "explicit chain contradiction")
        print("  explicit bounds on residue 5", witness)


if __name__ == "__main__":
    paths()
    changes()
