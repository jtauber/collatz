"""Three recent parities. Run python3 -B triple.py from this directory."""

from itertools import combinations_with_replacement, permutations

from four import D, ROWS, check, force, head, positive, safe_backwards, walk


Y = (0, 2, 11, 6, 15, 17)
# Length, common adjusted weight, steering integer, example at standard width.
ENDINGS = (
    (137, 86, 906170964224202309360439666828986368859958, 13807),
    (266, 168, 607723402683016320851552947471479278422256077487239674459381025352266168318444918, 13804),
    (125, 79, 277243357971337023917450002161264379254, 13810),
)
OFFSETS = {(1, 0, 0): -1, (0, 1, 0): -2, (0, 0, 1): -4}


def certify_endings():
    joins = head()
    check(13800*971 > 8699*1539 and 391*8700 > (69+101)*20000, "onset")
    for residue, (t, f, V, n) in enumerate(ENDINGS):
        check((238+f) % 3 == residue, "congruence")
        P, Q = 38+5*f-3*t, 91+12*t-19*f
        check(P <= 80 and Q <= 101, "loop constants")
        states = []
        for v, e, bridge, down in joins:
            y, tail = walk(v+3**e*V, t)
            check(e+sum(tail) == f, "weight")
            for copies in (0, 1):
                check(safe_backwards(bridge+copies*down+tail, 1, 3), "barrier")
            states.append(y)
        check(tuple(y-states[0] for y in states) == Y, "exact differences")
        print("k mod 3", residue, "t f", t, f, "P Q", P, Q)
        literal(n, t, f, V)


def literal(n, t, f, V):
    k = (971*n)//1539
    while 3**k <= 1 << n:
        k += 1
    check(k % 2 == 0 and 2**(n+1) < 3**k and 3**(k+1) < 2**(n+3), "standard tie")
    A, E = n-383-t, k-238-f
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
        check(positive(word) and sum(word) == k-1, "full prefix")
        states.append(z)
    check(tuple((v-states[0]) % 64 for v in states) == Y, "full differences")
    print("  sample n k p q", n, k, p, q)


def changes(step):
    signs = [1 if sum(walk(j, 3)[1]) < 2 else -1 for j in range(8)]
    return [(signs[(j+step) % 8]-signs[j])//2 for j in range(8)]


def certificate():
    check(len({y % 8 for y in Y}) == 6, "distinct columns")
    check(all(safe_backwards(w, 0, 0) for w in OFFSETS), "suffix barrier")
    hits = {(i, j): set() for i in range(6) for j in range(8)}
    inv = pow(3, -1, 64)
    for i, y in enumerate(Y):
        for u in range(64):
            z, suffix = walk(y+inv*u, 3)
            if sum(suffix) != 1:
                continue
            hits[i, z % 8].add(u)
            z2, suffix2 = walk(y+inv*(u+8), 3)
            check(suffix == suffix2 and (z2-z) % 8 == 1, "incoming label index")
            check(3*(y+inv*u)-8*z == OFFSETS[tuple(suffix)], "suffix shift")
        for j in range(8):
            check(hits[i, j] == {(8*j-3*y+a) % 64 for a in OFFSETS.values()}, "lift")
    C = changes(1)
    check(C == [-1, 1, -1, 1, 0, -1, 0, 1], "shift 1")
    print("shift 1, pivot (0,0), before and after", [force(hits, C, 1, b) for b in (0, 1)])


# Test the scope of the one-sign proof for shift 3. Work in coordinates
# x_i = -3 Y_i (mod 64). A changed site is x_i+8j with C[j] nonzero.
MASK = (1 << 64)-1
C3 = changes(3)
JUMPS = [(8*j, c) for j, c in enumerate(C3) if c]
WIDE = [sum(7 << ((x+d) % 64) for d, _ in JUMPS) for x in range(64)]


def long_component(bits):
    # Three consecutive bits beginning at each jumping site. A run of 53
    # requires a connected span of at least 50. Double to include wraps.
    x = ((bits & MASK) | (bits >> 64))
    x |= x << 64
    r2 = x & (x >> 1)
    r4 = r2 & (r2 >> 2)
    r8 = r4 & (r4 >> 4)
    r16 = r8 & (r8 >> 8)
    r32 = r16 & (r16 >> 16)
    return bool(r32 & (r16 >> 32) & (r4 >> 48) & (x >> 52))


def canonical(xs):
    return min(tuple(sorted((v-u) % 64 for v in xs)) for u in xs)


def patterns():
    check(C3 == [-1, 1, 0, 0, -1, 0, 0, 1], "shift 3")
    result = set()
    tested = 0
    for g in range(1, 11):
        first = WIDE[0] | WIDE[g]
        for a, b, c, d in combinations_with_replacement(range(65-6*g), 4):
            tested += 1
            u, v, w, z = 2*g+a, 3*g+b, 4*g+c, 5*g+d
            if long_component(first | WIDE[u] | WIDE[v] | WIDE[w] | WIDE[z]):
                result.add(canonical((0, g, u, v, w, z)))
    print("minimum-gap representatives", tested, "long orbits", len(result))
    check(len(result) == 42, "geometry count")
    for xs in result:
        for omit in xs:
            bits = 0
            for x in xs:
                if x != omit:
                    bits |= WIDE[x]
            check(not long_component(bits), "five or fewer distinct marks")
    return sorted(result)


def events(xs):
    offsets = {}
    for i, x in enumerate(xs):
        for d, c in JUMPS:
            row = offsets.setdefault((x+d) % 64, [0]*7)
            for h in range(i+1, 7):
                row[h] += c
    out = []
    for a, row in offsets.items():
        for level in range(min(row), max(row)):
            stages = sum(1 << h for h, v in enumerate(row) if v > level)
            out.append((a, stages))
    return out


def check_order(xs):
    # A positive threshold forces another if the former is high while
    # the latter is low at some common stage and their placements meet.
    nodes = events(xs)
    reach = [1 << i for i in range(len(nodes))]
    for i, (a, times) in enumerate(nodes):
        for j, (b, other) in enumerate(nodes):
            if (a-b+3) % 64 <= 6 and times & ~other:
                reach[i] |= 1 << j
    for i, targets in enumerate(reach):
        flag = 1 << i
        for j, old in enumerate(reach):
            if old & flag:
                reach[j] |= targets
    # A stage-independent overestimate of all weak sites. Negatives
    # propagate on the transpose of the positive graph.
    neighbourhoods = []
    for a, _ in nodes:
        mask = 127 << ((a-3) % 64)
        neighbourhoods.append((mask & MASK) | (mask >> 64))
    for i, row in enumerate(reach):
        pos = neg = 0
        for j, near in enumerate(neighbourhoods):
            if (row >> j) & 1:
                pos |= near
            if (reach[j] >> i) & 1:
                neg |= near
        for bits in (pos, neg):
            bits &= bits >> 32
            bits &= bits >> 16
            bits &= bits >> 8
            check(bits == 0, ("coset covered", xs, i))


def obstruction():
    count = 0
    for xs in patterns():
        for order in permutations(xs):
            check_order(order)
            count += 1
    print("shift 3, orders tested", count, "no single seed covers a coset")


if __name__ == "__main__":
    certify_endings()
    certificate()
    obstruction()
    print("PASS. Shift 1 proved. Shift 3 obstruction applies only to the stated method.")
