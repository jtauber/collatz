"""Two bits at every tied date n >= 110000. Standard-library Python 3.9+.

The only data files are fourteen.hex and blocks.txt beside this script.
Run with --examples to also build and walk nine full-length witnesses.
"""
from pathlib import Path
from itertools import product
import sys


def check(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


H, F = 55818, 35218
ONSET = 110000
D = (0, 100, 292, 356, 740, 896, 1060, 1092, 1172, 1252, 1284, 1380, 1492, 1508)
R = (3, 5, 4, 7, 2, 0, 6, 0, 2, 1, 7, 3, 5, 4)
J = (0, 4, 52, 84, 100, 192, 228, 292)
Z = (761, 878, 323, 1853, 635, 203, 557, 518)
E = (2, 2, 1, 2, 1, 0, 1, 1)
PI = (0, 1, 2, 5, 3, 4, 6, 7)
Y = (0, 3, 11, 54, 57, 24, 21, 14)
HERE = Path(__file__).resolve().parent
U = int((HERE / "fourteen.hex").read_text(), 16)
DATA = [tuple(map(int, line.split())) for line in (HERE / "blocks.txt").read_text().splitlines()]
UP = tuple(u for (u,) in DATA[:16])
END = DATA[16:]


def phase(a, q):
    for _ in range(q % 3):
        a = PI[a]
    return a


def walk(x, t, den=1):
    w = []
    for _ in range(t):
        w.append(x % 2)
        x = (3*x+den)//2 if x % 2 else x//2
    return x, w


def barriers(t):
    p, k, result = 1, 0, [0]
    for i in range(1, t+1):
        if p < 1 << i:
            k += 1
            p *= 3
        result.append(k)
    return result


def positive_walk(x, t, lower):
    # Work with just the low bits within each chunk, then restore the
    # omitted high bits with the exact slope. No step is skipped.
    a = 0
    for start in range(0, t, 64):
        size = min(64, t-start)
        high, low = x >> size, x & ((1 << size)-1)
        old = a
        for i in range(start+1, start+size+1):
            if low % 2:
                low = 3*low+1
                a += 1
            low //= 2
            if a < lower[i]:
                return None
        x = low + high*3**(a-old)
    return x, a


def prefix():
    check(0 <= U < 1 << H and 3**F > 1 << H, "prefix residue or weight")
    lower = barriers(H)
    found = []
    for j in range(-32, D[-1]+33):
        # A failure here is already decisive for the full input.
        if positive_walk((U+j) % (1 << 256), 256, lower) is None:
            continue
        result = positive_walk(U+j, H, lower)
        if result is not None:
            y, a = result
            check(a == F, "prefix weight")
            found.append((j, y))
    check(tuple(j for j, _ in found) == D and len(D) == len(R) == 14, "isolation")
    base = found[0][1] - J[R[0]]
    check(tuple(y-base for _, y in found) == tuple(J[r] for r in R), "row order")
    print("prefix length, weight", H, F)
    print("surviving offsets", D)
    print("output differences", tuple(y-base for _, y in found))
    return base


def after(w, steps, ones):
    p = 3**ones
    for i, b in enumerate(w, steps+1):
        p *= 3 if b else 1
        check(p >= 1 << i, "forward barrier")


def blocks():
    check(3**118 > 1 << 187 and 3**5 < 1 << 8, "drifts")
    check(len(UP) == len({u % (1 << 187) for u in UP}) == 16, "distinct up returns")
    images = {}
    for u in UP:
        images[u] = walk(u, 187)[0]
        for j in J:
            y, w = walk(u+j, 187)
            check(y == images[u]+j and sum(w) == 118, "up return")
            after(w, H, F)
    print("16 return choices from the first slot, all 128 paths positive")

    check(sorted(PI) == list(range(8)) and 1053 == 81*13, "permutation and denominator")
    for a, j in enumerate(J):
        check(PI[PI[PI[a]]] == a, "period divides three")
        b = phase(a, 8)
        z, w = walk(196675+1053*j, 64, 1053)
        check(z == 81*Z[b] and sum(w) == 37+E[b], "bridge")
        after(w, H+283*187, F+283*118)
        z, w = walk(Z[a], 8, 13)
        check(z == Z[PI[a]] and sum(w)+E[a] == 5+E[PI[a]], "permuted return")
    print("bridge and 8-step return verified")
    return images


def endings():
    check(len(END) == 9, "ending table")
    print("r length weight 8f-5t 118t-187f")
    for r, (t, f, v) in enumerate(END):
        d = 118*t-187*f
        check(t > 0 and d % 9 == r and d <= 79 and 8*f-5*t <= 50, "class")
        ends, tails = [], []
        for b in range(8):
            c, rem = divmod(Z[b]-203*3**E[b], 13)
            check(rem == 0, "integer join")
            y, w = walk(c+3**E[b]*v, t)
            check(E[b]+sum(w) == f, "final weight")
            ends.append(y)
            tails.append(w)
        check(tuple(y-ends[0] for y in ends) == Y, "exact marks")
        for q in range(8, 14):
            for a, j in enumerate(J):
                b = phase(a, q)
                z, w = walk(196675+1053*j, 8*q, 1053)
                check(z == 81*Z[b] and sum(w) == 5*q-3+E[b], "phase join")
                p = 3
                for length, bit in enumerate(reversed(w[64:]+tails[b]), 1):
                    p *= 3 if bit else 1
                    check(p <= 1 << (length+3), "terminal segment")
        print(r, t, f, 8*f-5*t, d)


def onset():
    check(3**80000 > 1 << 126797 and 3**971 < 1 << 1539, "gamma")
    check(8*971-5*1539 == 73 and 118*126797-187*80000 == 2046, "linear coefficients")
    check(8*F-5*H == 2654 and 118*H-187*F == 758, "prefix determinants")
    check(118*8-187*5 == 9 and 118 % 9 == 1, "integrality")
    check(73*ONSET > (9*282+2673)*1539, "p >= 283")
    check(2046*ONSET*80000 > 126797*((9*7+1368+79)*80000 + 187*(240000-126797)),
          "q >= 8")
    print("onset", ONSET, "p >= 283, q >= 8, minimum log2 count", 5+4*283)


def fair_counts():
    # On a tie the slope exponent with a further ones lies strictly
    # between 1 + gamma*a and 3 + gamma*(a-1). Endpoint equality in
    # either rational bound is decisive because the interval is open.
    for j, need in enumerate((0, 1, 2, 2), 1):
        for a in range(j+1):
            if a >= need:
                check(80000 + 126797*a >= 80000*j, "lower phase endpoint")
            elif a == 0:
                check(3*80000 - 126797 <= 80000*j, "upper endpoint at zero")
            else:
                check(3*971 + 1539*(a-1) <= 971*j, "upper phase endpoint")
    print("increments, three- and four-step fair drop counts")
    for jumps in ((1, 2, 2, 3), (1, 1, 2, 3), (1, 1, 2, 2),
                  (0, 1, 2, 2), (0, 1, 1, 2)):
        totals = []
        for horizon in (3, 4):
            counts = []
            for excess in range(3):
                counts.append(sum(any(excess+sum(w[:j]) < jumps[j-1]
                                      for j in range(1, horizon+1))
                                  for w in product((0, 1), repeat=horizon)))
            check([i for i, v in enumerate(counts) if 2*v == 1 << horizon]
                  == ([0] if jumps == (0, 1, 2, 2) else []), "fair classification")
            totals.append(counts)
        print(jumps, *totals)


def refute(rows, sign, first):
    # Lower bounds on sign times the unknown initial half-votes.
    bounds = [first]+[None]*31
    while True:
        old = bounds[:]
        for row in rows:
            for i, lower in enumerate(bounds):
                if lower is None or lower + sign*row[i] <= 0:
                    continue
                for j in ((i-1) % 32, (i+1) % 32):
                    value = -sign*row[j]
                    if bounds[j] is None or value > bounds[j]:
                        bounds[j] = value
        for a in range(4):
            group = bounds[a::4]
            if None not in group and sum(group) > 0:
                return a, sum(group)
        check(old != bounds, "sign branch not refuted")


def signs():
    labels = [1 if sum(walk(x, 3)[1]) < 2 else -1 for x in range(8)]
    check(sum(labels) == 0, "balanced labels")
    sizes = [33]+[b-a for a, b in zip(D, D[1:])]+[33]
    check([i for i, s in enumerate(sizes) if s < 32] == [13], "stage sizes")
    print("stage sizes", sizes)
    print("phase shift pivot-threshold upper-branch lower-branch")
    for q in range(3):
        for sigma in (1, 3, 5, 7):
            rows = [[0]*32]
            for a in R:
                y = Y[phase(a, q)]-21
                row = rows[-1][:]
                for j in range(8):
                    row[(3*y+1-4*j) % 32] += (labels[(j+sigma) % 8]-labels[j])//2
                check(all(sum(row[r::4]) == 0 for r in range(4)), "balanced jumps")
                rows.append(row)
            del rows[13]
            z = -1 if sigma in (3, 5) else (-3 if q == 0 else -2)
            print(q, sigma, z, refute(rows, 1, z), refute(rows, -1, 1-z))



def examples(base, images):
    # Find a previously unhandled odd-k all-even tie in each class.
    lower = barriers(ONSET+12000)
    counts, rows = 1, {}
    for m in range(1, len(lower)-2):
        counts = (counts ^ (counts << 1)) & (-1 << lower[m])
        n, k = m+2, lower[m+2]
        if n < ONSET or k % 2 == 0 or (counts >> (k-2)) & 7:
            continue
        if not ((1 << (n+1)) < 3**k and 3**(k+1) < (1 << (n+3))):
            continue
        r = (118*(m-H)-187*(k+2-F)) % 9
        rows.setdefault(r, (m, k))
        if len(rows) == 9:
            break
    check(len(rows) == 9, "example coverage")
    print("full examples r n k p q log2-wins")
    for r, (m, k) in sorted(rows.items()):
        t, f, v = END[r]
        A, B = m-H-t, k+2-F-f
        p, q = (8*B-5*A)//9, (118*A-187*B)//9
        check(p >= 283 and q >= 8 and (187*p+8*q, 118*p+5*q) == (A, B), "counts")
        mod = 1 << (m+5-H-187*p)
        y = (196675*pow(1053, -1, mod) + (1 << (8*q))*pow(3, -(5*q-3), mod)
             * (v-203*pow(13, -1, mod))) % mod
        inv = pow(3, -118, 1 << (m+5-H))
        for i in reversed(range(p)):
            u = UP[(i+r) % 16]
            y = (u+(((y-images[u])*inv) << 187)) & ((mod << 187)-1)
            mod <<= 187
        check(mod == 1 << (m+5-H), "precision")
        x = U + ((((y-base)*pow(3, -F, mod)) & (mod-1)) << H)
        # Re-evaluate the whole input, independently of the block joins.
        marks = []
        for j in D:
            result = positive_walk(x+j, m, lower)
            check(result is not None and result[1] == k-1, "full word")
            marks.append(result[0])
        check(all(y-marks[0] == Y[phase(a, q)]-Y[phase(R[0], q)]
                  for a, y in zip(R, marks)), "full mark order")
        print(r, m+2, k, p, q, 5+4*p)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--examples"]):
        raise SystemExit("usage: python3 -B universal.py [--examples]")
    onset()
    fair_counts()
    origin = prefix()
    outputs = blocks()
    endings()
    signs()
    if sys.argv[1:]:
        examples(origin, outputs)
    print("PASS. Universal two-bit finite certificates.")
