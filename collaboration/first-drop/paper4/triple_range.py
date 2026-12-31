"""Additional fixed-sign certificate and finite coverage diagnostic for triple.md."""

from collections import Counter
from four import D, ROWS, check, head, positive, safe_backwards, walk
from triple import changes


Y = (0, 3, 6, 8, 2, 5)
ENDINGS = (
    (145, 91, 294167388297608794368091128355444184435675126),
    (142, 89, 19365690879567106102634041242454915197194230),
    (120, 75, 2622327862024073605810099343817263270),
)


def literal(n, k, t, f, V):
    check(k % 2 == 1 and 9*2**(n-2) < 3**k and 3**(k+1) < 2**(n+3),
          "odd count and upper phase")
    A, E = n-383-t, k-239-f
    p, q = (5*E-3*A)//3, (12*A-19*E)//3
    check(p >= 0 and q >= 24 and (19*p+5*q, 12*p+3*q) == (A, E), "loops")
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
    print("  alternate sample n k p q", n, k, p, q)


def fixed_sign():
    # Check the alternative endings from the same head as triple.py.
    head()
    check(13800*971 > 8699*1539 and 391*8700 > (69+87)*20000, "onset")
    for r, (t, f, V) in enumerate(ENDINGS):
        P, Q = 43+5*f-3*t, 72+12*t-19*f
        check((239+f) % 3 == r and P <= 63 and Q <= 87, "alternate loops")
        states = []
        for _, d, h, z, e in ROWS:
            v = (z-31*3**e)//5
            y, tail = walk(v+3**e*V, t)
            bridge = walk(3737*3**d-5*h, 120, 5)[1]
            down = walk(z, 5, 5)[1]
            check(sum(tail)+e == f, "alternate weight")
            for copies in (0, 1):
                check(safe_backwards(bridge+copies*down+tail, 0, 0), "alternate barrier")
            states.append(y)
        check(tuple(y-states[0] for y in states) == Y, "alternate differences")

    def hits(x):
        return {(x-a) % 64 for a in (5, 7, 10)}

    changed = set()
    for y in Y:
        lifts = [set() for _ in range(8)]
        for u in range(64):
            z, suffix = walk(y+u*pow(9, -1, 64), 3)
            if sum(suffix) == 2:
                lifts[z % 8].add(u)
        for j, c in enumerate(changes(3)):
            x = (8*j-9*y) % 64
            check(lifts[j] == hits(x), "alternate lifts")
            if c:
                changed.add(x)
    check(0 in changed, "strict vote at some stage")
    component = hits(0)
    while True:
        new = set(component)
        for x in changed:
            if component & hits(x):
                new.update(hits(x))
        if new == component:
            break
        component = new
    check(all(component & hits(x) for x in range(0, 64, 8)), "zero sum")
    check({59, 3, 9, 19, 27, 35, 43, 51} <= component, "listed witnesses")
    print("fixed sign, component size", len(component), "meets all eight votes")


def main():
    # Bit j of row is P_{m,j} modulo 2. Maintain 3^b with b = ceil(m log_3 2).
    row, power, b = 1, 1, 0
    cases, gaps = Counter(), Counter()
    last, first_miss, samples = None, None, set()
    for m in range(1, 100000-2):
        if power.bit_length() <= m:
            power *= 3
            b += 1
        row = (row ^ (row << 1)) & (-1 << b)
        n = m + 3
        if n < 13800:
            continue
        p, k = power, b
        while p.bit_length() <= n:
            p *= 3
            k += 1
        if p.bit_length() <= n+1 or (3*p).bit_length() > n+3:
            continue
        if k % 2 == 0:
            cases["even count"] += 1
            if last is not None:
                gaps[n-last] += 1
            last = n
            t, f = ((137, 86), (266, 168), (125, 79))[k % 3]
            A, E = n-383-t, k-238-f
            u, v = (5*E-3*A)//3, (12*A-19*E)//3
            if u < 0 or v < 24 or (19*u+5*v, 12*u+3*v) != (A, E):
                raise ArithmeticError(("loop counts", n))
        elif (row >> (k-2)) & 3:
            cases["odd count, swap"] += 1
        elif (row >> k) & 1 and 4*p > (9 << n):
            cases["odd count, fixed sign"] += 1
            t, f, V = ENDINGS[k % 3]
            if k % 3 not in samples:
                literal(n, k, t, f, V)
                samples.add(k % 3)
            A, E = n-383-t, k-239-f
            u, v = (5*E-3*A)//3, (12*A-19*E)//3
            if u < 0 or v < 24 or (19*u+5*v, 12*u+3*v) != (A, E):
                raise ArithmeticError(("alternate loop counts", n))
        else:
            if first_miss is None:
                first_miss = n
            if (row >> k) & 1:
                cases["odd count, only 000 odd, low phase"] += 1
            else:
                cases["odd count, all even"] += 1
    check(len(samples) == 3 and set(gaps) == {3, 13, 16}, "range examples")
    print("ties", sum(cases.values()), "first undecided by these tests", first_miss)
    print("cases", sorted(cases.items()))
    print("even-count gaps", sorted(gaps.items()))
    print("covered", sum(cases[k] for k in ("even count", "odd count, swap",
                                             "odd count, fixed sign")))


if __name__ == "__main__":
    fixed_sign()
    main()
