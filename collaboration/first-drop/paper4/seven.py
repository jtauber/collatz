"""A three-parity certificate for every tied n >= 72300, for all odd widths.

Standalone. Python 3.9+ standard library. The default checks the finite
identities of the uniform proof. --examples adds full-length spot checks.
"""
import sys

J = (0, 4, 36, 100, 172, 192, 204)
U = 1961823769412332138133475582606949633956262991722968432071219598445657372945924763
Z = (844, 493, 524, 1637, 485, 179, 1364)
E = (2, 2, 1, 2, 1, 0, 2)
PI = (0, 1, 5, 2, 4, 3, 6)
Y = (9, 0, 41, 57, 27, 50, 23)
WIDTH = 1 << 20
ONSET = 72300

# In order r=0,...,12: length t, target f, free integer V.
ENDINGS = (
    (406, 257,
     46483305052774063750759607658733830764875736662072535349217114985910937114640627596892894237162564784016274757411983786431),
    (458, 290,
     257827416846997582874281442936176547866387536216447975215993979383523171857769268158060767511921556803493631186628416141258967392750006271),
    (319, 202,
     869557819967711509934004847615580604996894855619934528394699008416112716027132325786525008148705),
    (395, 250,
     3539163660293143674225157609329662265421293196136478862860058415515537047258022908827025164372906416228463953631707583),
    (471, 298,
     1719612341768564917244101701012856203145724989940311951070099733087160536637882252341313833779503852137876061049647045503213406171455875645887),
    (300, 190,
     1658669479387934972723665322176709305597657407694218744281308894702375470119776636707027169),
    (344, 218,
     31310320711672455607385499104569721751272634013749252938371480328161342598401624121518155793309719063209),
    (404, 256,
     13827817053058449328196571937707191032335021258340960677776295423128821239184578712635603246921665805448568730407480972223),
    (273, 173,
     14902440854425470065401855414946394827015954529841817429803189243567604915445629375),
    (285, 181,
     16000848253878116246108435744551006037487346127852665416754125589097617986303096827903),
    (361, 229,
     3739209126401037038605728888951051080748579054017172915501660241352440759804299463724834613427592178892926975),
    (461, 292,
     2016200033584351972727986120335321689117708483723664403624612865620418965015004541648004499222441072795003730645971524955608354979519705087),
    (346, 219,
     43985359135376824555566415972892982671812391962868960063135597817387872053685447054935219936249560709345),
)


def check(test, why):
    if not test:
        raise ArithmeticError(why)


def walk(y, t, den=1):
    """Return terminal numerator and word. The denominator stays fixed."""
    bits = []
    for _ in range(t):
        bits.append(y % 2)
        y = (3*y + den)//2 if y % 2 else y//2
    return y, bits


def positive(bits):
    p = 1
    for t, b in enumerate(bits, 1):
        p *= 3 if b else 1
        if p < (1 << t):
            return False
    return True


def reverse_check(bits):
    p = 3
    for b, bit in enumerate(reversed(bits), 1):
        p *= 3 if bit else 1
        check(p < (1 << (b+4)), "terminal segment barrier")


def head():
    origin = walk(U, 271)[0]
    for j in J:
        z, word = walk(U+j, 271)
        check(positive(word) and sum(word) == 171 and z == origin+j, "up return")
    check(3**171 > (1 << 271), "up drift")
    # Positive residues of U+j through 20 steps. Adding 2^h at depth h
    # changes the state by p=3^(weight so far).
    pool = [(0, U, 1)]
    for h in range(20):
        nxt = []
        for j, y, p in pool:
            for t, z in ((j, y), (j+(1 << h), y+p)):
                z1 = (3*z+1)//2 if z % 2 else z//2
                p1 = p*3 if z % 2 else p
                if p1 >= 1 << (h+1):
                    nxt.append((t, z1, p1))
        pool = nxt
    live = []
    for r, _, _ in pool:
        for j in (r-WIDTH, r, r+WIDTH):
            if j <= J[-1]+WIDTH and positive(walk(U+j, 271)[1]):
                live.append(j)
    check(tuple(sorted(live)) == J, "extra positive departure")
    print("up block 271/171, survivors at 20 bits", len(pool), "isolated offsets", J)
    return origin


def bridge():
    check(3**5 < (1 << 8), "down drift")
    for i, j in enumerate(J):
        r = PI[i]
        check(PI[PI[r]] == i, "threefold return")
        z, w = walk(2649+13*j, 104, 13)
        check(z == Z[r] and sum(w) == 62+E[r], "bridge")
        p = 3**(171*265)
        for h, bit in enumerate(w, 1):
            p *= 3 if bit else 1
            check(p > (1 << (271*265+h)), "forward bridge barrier")
        z, w = walk(Z[i], 8, 13)
        check(z == Z[r] and sum(w)+E[i] == 5+E[r], "permuted return")
        check((Z[i]-179*3**E[i]) % 13 == 0, "integer join")
    print("bridge 104 steps, return 8/5, permutation", PI)


def endings():
    check(3**80000 > 1 << 126797 and 3**971 < 1 << 1539, "gamma bounds")
    check(ONSET*971 > 45599*1539 and 8*971-1539*5 == 73, "k and p")
    check(12*126797 > 19*80000, "theta < 17/12")
    check(171*126797-271*80000 == 2287, "lower drift")
    check(12*2287*45600 > 80000*(171*17+12*(1055-183+13*12)), "q")
    check(73*45600+5*971 > 13*264*971, "p >= 265")
    check(len(ENDINGS) == 13, "coverage")
    for r, (t, f, v) in enumerate(ENDINGS):
        d = 171*t-271*f
        check(d % 13 == r and d <= -183 and 8*f-5*t <= 31,
              "index or repetition bound")
        ends = []
        for z, e in zip(Z, E):
            y, word = walk((z-179*3**e)//13 + 3**e*v, t)
            check(sum(word)+e == f, "final weight")
            ends.append(y)
        check(tuple(y-ends[1] for y in ends) == Y, "exact differences")
        # A suffix of the repeating part reduces to at most 24 bits
        # and the ending by removing 24-bit returns. Test all three phases.
        for q in range(13, 19):
            for i, j in enumerate(J):
                z, w = walk(2649+13*j, 8*q, 13)
                a = i
                for _ in range(q % 3):
                    a = PI[a]
                check(z == Z[a] and sum(w) == 5*q-3+E[a], "phase")
                y, tail = walk((z-179*3**E[a])//13 + 3**E[a]*v, t)
                check(y == ends[a] and sum(w+tail) == 5*q-3+f, "total")
                reverse_check(w[104:]+tail)
        print("r t f 8f-5t 171t-271f", r, t, f, 8*f-5*t, d)


PATHS = {
    1: (21, 19, 16, 13, 11, 8, 5, 2, 63, 61, 58, 55, 53, 50, 47, 45, 42, 39, 37, 34, 35),
    3: (15, 13, 10, 8, 5, 3, 0, 61, 59, 56, 53, 50, 47, 45, 42, 39, 37, 34, 32, 29, 27),
}


def signs(marks=Y, paths=PATHS):
    def label(j):
        return 1 if sum(walk(j, 3)[1]) < 2 else -1

    check(sum(label(j) for j in range(8)) == 0, "label balance")
    constants = {(1, 0, 0): -1, (0, 1, 0): -2, (0, 0, 1): -4}
    for sigma, path in paths.items():
        delta = [0]*64
        copies = {s: [0]*64 for s in constants}
        inv = pow(3, -1, 64)
        for y in marks:
            for j in range(8):
                delta[(8*j-3*y) % 64] += label(j+sigma)-label(j)
            # Directly compute the two endpoint changes at all translations.
            for u in range(64):
                x = y+inv*u
                j, bits = walk(x, 3)
                if sum(bits) != 1:
                    continue
                s = tuple(bits)
                z, after = walk(x+inv*8*sigma, 3)
                check(after == bits and (z-j) % 8 == sigma, "incoming label")
                check(3*x-8*j == constants[s], "suffix translation")
                copies[s][(u-constants[s]) % 64] += label(z)-label(j)
        check(all(row == delta for row in copies.values()), "three equal copies")
        sites = [{(a+c) % 64 for c in constants.values()} for a in range(64)]
        check(all(sites[a] & sites[b] for a, b in zip(path, path[1:])), "path edges")
        check(all(delta[a]*(-1)**i < 0 for i, a in enumerate(path)), "alternation")
        decreasing = path[::2]
        check(any(a % 8 == 0 for a in decreasing), "strict member")
        check(all(any(sites[a] & sites[b] for a in decreasing) for b in range(0, 64, 8)),
              "zero-sum coverage")
        print("shift", sigma, "decreasing sites", decreasing)


def examples(origin):
    # Take one actual lower-phase tie per residue class with k odd. The
    # finite proof above does not rely on any of these large spot checks.
    seen = set()
    k = (ONSET*971)//1539
    P, L = 3**171, 1 << 271
    while k < 50000 and len(seen) < 13:
        k += 1
        if k % 2 == 0:
            continue
        power = 3**k
        n = power.bit_length()-2
        if n < ONSET or 4*power >= 9 << n:
            continue
        check((1 << (n+1)) < power and 3*power < (1 << (n+3)), "tie")
        r = (171*(n-3)-271*(k+2)) % 13
        if r in seen:
            continue
        seen.add(r)
        t, f, v = ENDINGS[r]
        A, B = n-3-t, k+2-f
        p, q = (8*B-5*A)//13, (171*A-271*B)//13
        check(p >= 265 and q >= 13 and (271*p+8*q, 171*p+5*q) == (A, B), "counts")
        mod = 1 << (n+3)
        tailmod = 1 << (n+3-271*p)
        inv = pow(13, -1, tailmod)
        V = (2649*inv + (1 << (8*q))*pow(3, -(5*q-3), tailmod)*(v-179*inv)) % tailmod
        # Fixed point of the affine up block, then the adjustment to V.
        u = ((P*U - L*origin)*pow(P-L, -1, mod)) % mod
        x = (u + (1 << (271*p))*pow(3, -171*p, tailmod)*(V-u)) % mod
        outputs = []
        for j in J:
            y = x+j
            for _ in range(p):
                # Verifying the low bits gives the actual 271 parities.
                a, rem = divmod(y-U-j, L)
                check(rem == 0, "wrong up word")
                y = origin+j+P*a
            y, w = walk(y, n-3-271*p)
            check(171*p+sum(w) == k-1, "full weight")
            height = P**p
            for h, b in enumerate(w, 1):
                height *= 3 if b else 1
                check(height > (1 << (271*p+h)), "literal barrier")
            outputs.append(y % 64)
        check(any({(y+c) % 64 for y in Y} == set(outputs) for c in range(64)), "marks")
        print("sample r n k p q", r, n, k, p, q)
    check(len(seen) == 13, "all examples")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--examples"]):
        raise SystemExit("usage: python3 -B seven.py [--examples]")
    out = head()
    bridge()
    endings()
    signs()
    if sys.argv[1:]:
        examples(out)
    print("PASS. Seven marks, two endpoints, all odd widths.")
