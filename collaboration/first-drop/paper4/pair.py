"""Two bits at either phase with 3^k w = +/-1 mod 8. See pair.md.

Run python3 -B pair.py --examples for nine actual all-even standard-width
cases. The uniform proof needs only the default finite checks.
"""
import sys

from eight import (E, J, MARGIN, ONSET, U, V0, Z, bridge, check, head,
                   phase, positive, walk)

ENDINGS = (
    (748, 472,
     1220132719894870101709818415807108036217835268852779012988958917166418887569730879645044670528837319171446554388241150494419733543500518198735120027825497485392070741846351339012995057266050880559605330533219883263912575991807),
    (768, 485,
     1225581894376029163922444794402122653169077773500407346053999297543771660329511378294769631692616268184539502527429301880267865735851236509546470839372144614670808879350199581181862393828754005447822089973981823294848711536673161215),
    (884, 558,
     124241778493519529868596475895950252336684248816323730184065028220943892701161076023613259507897941890008960827931900813028643160502476867586766500441840567845096840827646910878368595061515382752074802004481064957384614865129399338605014482296956862277372074241298431),
    (399, 252,
     1210918077555851854052692495878353979156165968701382219924062025205127715816070970000550788502191714541989470293576126463),
    (515, 325,
     40054511346560273813393475626647184015862486049835538305132970735458795727058304761794687108347471514915899007072442189345784138445743251229693226914680831),
    (551, 348,
     4995083589368987665931915244506016984204577875057688015508585816395036449018354775269731342637555487721680026287603997896643855848161835485764779133773753060560338943),
    (440, 278,
     840401773104835495801516040737425089582892759227433417140141957460228120946678017930235902346128448279267379663861916753406342856703),
    (572, 361,
     12938469534794259173855327109190850853954962329130758407869645171616324933675887808489869449696424285971022476851363212625037426701979751477020716834887660793168285843587071),
    (632, 399,
     10023950114432227312096048046354331803413283505093672643693962038305838583119280378458934235757714552399907724862636350140586020636301663572242434391482236313607417466075030409208083552931839),
)

Y = (0, -1, 9, 42, 36, 26, 29, 27)


def changes(marks, sigma):
    def vote(y, s):
        z, bits = walk(y, 2)
        if bits != s:
            return 0
        return 1 if sum(walk(z, 3)[1]) < 2 else -1

    inv = pow(3, -1, 32)
    rows = [[0]*32]
    for y in marks:
        row = rows[-1].copy()
        for t in range(32):
            a = y-t*inv
            b = a+4*sigma*inv
            for z in (a, b):
                check(vote(z, [1, 0]) == vote(z-inv, [0, 1]), "mixed copy")
            row[t] += (vote(b, [1, 0])-vote(a, [1, 0]))//2
        check(all(sum(row[r::4]) == 0 for r in range(4)), "zero sum")
        rows.append(row)
    return rows


def branch(rows, stages, a, sign, seed):
    lo = [None]*32
    lo[a] = seed
    while True:
        before = lo.copy()
        for t in stages:
            row = rows[t]
            for j, b in enumerate(lo):
                if b is None or b+sign*row[j] <= 0:
                    continue
                for l in ((j-1) % 32, (j+1) % 32):
                    v = -sign*row[l]
                    if lo[l] is None or v > lo[l]:
                        lo[l] = v
        for r in range(4):
            block = lo[r::4]
            if None not in block and sum(block) > 0:
                return r, sum(block)
        if lo == before:
            return None


def certify(rows, stages):
    for j in range(32):
        values = [rows[t][j] for t in stages]
        for z in range(1-max(values), 1-min(values)):
            left = branch(rows, stages, j, 1, z)
            if left:
                right = branch(rows, stages, j, -1, 1-z)
                if right:
                    return j, z, left, right


def signs():
    gaps = [MARGIN+1]+[y-x for x, y in zip(J, J[1:])]+[MARGIN+1]
    for q in range(3):
        marks = [Y[phase(j, q)] for j in range(8)]
        stages = [i for i, size in enumerate(gaps) if size >= 16]
        check(len(stages) == 8 and 2*MARGIN+J[-1]+2 == 806, "stage lengths")
        for sigma in (1, 7):
            rows = changes(marks, sigma)
            left = branch(rows, stages, 0, 1, 0)
            right = branch(rows, stages, 0, -1, 1)
            check(left and right, "both branches")
            print("phase shift", q, sigma, "bounds", left, right)


def endings():
    check(3**665 > 1 << 1054 and 3**971 < 1 << 1539, "gamma")
    check(60231*971 > 38001*1539 and ONSET == 38000, "onset")
    check(73*ONSET > (9*315+17)*971 and 8*971-5*1539 == 73, "p")
    check(17*ONSET > (9*8+866)*665 and 118*1054-187*665 == 17, "q")
    check(118*8-187*5 == 9 and len(ENDINGS) == 9, "determinant")
    for r, (t, f, v) in enumerate(ENDINGS):
        d = 118*t-187*f
        check(d % 9 == r and d <= 0 and 8*f-5*t <= 44, "class")
        origin = walk(V0[0]+3**E[0]*v, t)[0]
        for q in range(8, 14):
            for a, j in enumerate(J):
                b = phase(a, q)
                z, w = walk(196675+1053*j, 8*q, 1053)
                check(z == 81*Z[b] and sum(w) == 5*q-3+E[b], "bridge join")
                y, end = walk(V0[b]+3**E[b]*v, t)
                check(y-origin == Y[b] and sum(end)+E[b] == f, "marks")
                p = 3
                for length, bit in enumerate(reversed(w[64:]+end), 1):
                    p *= 3 if bit else 1
                    check(p <= 1 << (length+3), "lower-phase suffix bound")
        print("r t f 8f-5t 118t-187f", r, t, f, 8*f-5*t, d)


def examples(origin):
    # The Pascal bitset stores the parity of the number of positive
    # prefixes at each weight through the current time m.
    rows = {}
    counts, bottom, power = 1, 0, 1
    for m in range(1, 80000):
        counts ^= counts << 1
        if power < 1 << m:
            bottom += 1
            power *= 3
            counts &= -1 << bottom
        if m < 60229:
            continue
        for i in (bottom-1, bottom):
            n, k = m+2, i+2
            if k % 2 or (counts >> i) & 7:
                continue
            pk = (3 if i < bottom else 9)*power
            if not (1 << (n+1) < pk and 3*pk < 1 << (n+3)):
                continue
            r = (118*m-187*(i+4)) % 9
            rows.setdefault(r, (m, i))
        if len(rows) == 9:
            break
    check(len(rows) == 9, "all even, all nine classes")
    P, L = 3**118, 1 << 187
    for r, (m, i) in sorted(rows.items()):
        t, f, v = ENDINGS[r]
        A, B = m-t, i+4-f
        p, q = (8*B-5*A)//9, (118*A-187*B)//9
        check(p >= 315 and q >= 8 and (187*p+8*q, 118*p+5*q) == (A, B), "counts")
        mod = 1 << (m+5)
        tailmod = mod >> (187*p)
        c = (196675*pow(1053, -1, tailmod) + (1 << (8*q))*pow(3, -(5*q-3), tailmod)
             * (v-203*pow(13, -1, tailmod))) % tailmod
        u = ((P*U - L*origin)*pow(P-L, -1, mod)) % mod
        x = (u + (1 << (187*p))*pow(3, -118*p, tailmod)*(c-u)) % mod
        marks = []
        for j in J:
            y = x+j
            for _ in range(p):
                a, rem = divmod(y-U-j, L)
                check(rem == 0, "actual up parity word")
                y = origin+j+P*a
            y, w = walk(y, m-187*p)
            check(118*p+sum(w) == i+1, "full weight")
            check(positive(w, 187*p, 118*p), "literal forward barrier")
            marks.append(y % 32)
        check(all((y-marks[0]-Y[phase(a, q)]) % 32 == 0 for a, y in enumerate(marks)),
              "actual ordered marks")
        print("sample r n k p q", r, m+2, i+2, p, q)


def census():
    """Disjoint sufficient tests at standard width, inclusive n=60231..100000."""
    from eight_lower import worst
    thresholds = [worst(r) for r in range(9)]
    total = [0]*6
    first = {}
    counts, bottom, power = 1, 0, 1
    for m in range(1, 99999):
        counts ^= counts << 1
        if power < 1 << m:
            bottom += 1
            power *= 3
            counts &= -1 << bottom
        if m < 60229:
            continue
        for i in (bottom-1, bottom):
            n, k = m+2, i+2
            pk = (3 if i < bottom else 9)*power
            if not (1 << (n+1) < pk and 3*pk < 1 << (n+3)):
                continue
            flags = (counts >> i) & 7
            r = (118*m-187*(i+4)) % 9
            c, s = thresholds[r]
            if k % 2 == 0:
                test = 0
            elif flags & 2:
                test = 1
            elif not flags:
                test = 5
            elif i == bottom:
                test = 2
            elif (power << s) >= (3**c << m):
                test = 3
            else:
                test = 4
            total[test] += 1
            first.setdefault(test, n)
    print("standard-width census", total, "total", sum(total))
    print("first date in each group", [first.get(j) for j in range(6)])


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--examples"]):
        raise SystemExit("usage: python3 -B pair.py [--examples]")
    out = head()
    bridge()
    endings()
    signs()
    if sys.argv[1:]:
        examples(out)
        census()
    print("PASS. Both phases, shift +/-1, no population hypothesis.")
