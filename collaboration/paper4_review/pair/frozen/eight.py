"""Eight marks at every index i >= 38000. Two recent bits suffice infinitely often.

Python 3.9+ standard library. Run with --examples for actual long trajectories.
The default checks the finite identities in eight.md using integers only.
"""
import sys
from collections import Counter

J = (0, 4, 52, 84, 100, 192, 228, 292)
U = 33400063614823272405875034233238592009884806372054591899
Z = (761, 878, 323, 1853, 635, 203, 557, 518)
E = (2, 2, 1, 2, 1, 0, 1, 1)
PI = (0, 1, 2, 5, 3, 4, 6, 7)
Y = (0, 3, 11, 54, 57, 24, 21, 14)
V0 = (-82, -73, -22, 2, 2, 0, -4, -7)
ONSET = 38000
MARGIN = 256

# Indexed by (118*t - 187*f) mod 9. Each entry is (t, f, V).
ENDINGS = (
    (708, 447,
     9180913400164068181955590710849425529534089984294887995110764308919417977871186348209729847022169381008666591882815418568038025685457285554294734711411461185757270033270163025449934342256637599978851196881309239),
    (418, 264,
     486858461345081763715741674548218075500591924898228773106392891757719287243096184896822297402282260808786230743954667445653047),
    (737, 465,
     192532270010019068734950875696764699373245906104804996141102252898663263388545105484824822362578556088103854650973443514516316225452360829155803386507444787480291234847220614239254240450262752526416223006195997016821465087),
    (725, 458,
     125352373145465966074260525777347422946047297161879100190597928373188511662250568587566449260019641481844250626075944359219874149492788943091361454959501094644110455534390757564360684101628465130018303931627168772521983),
    (435, 275,
     63044566116869028999330149960669528667044728605080521711448242937114793653302417519034766155408502629976666180144016666839629561855),
    (567, 358,
     27933226684354801499657458655464763719147879497925937940920693734299773051087706595518743366566311857494037377349736452172876823976848372370118368316664003579960137584183),
    (790, 499,
     5120332196745812595011483721390972034212135080310731711011903471838284284551698047542990209258906467541750436526322848483640074968690957209188663184104074916930290270568770879532752865166976468867733351849461561069723236696198411175985151),
    (556, 351,
     39644451581903963201373743292377127116060836846166429591380799595849766312774638174635515665652300685987093692045251202714380140919573784516830706720078178093842271799),
    (958, 605,
     549104449503109723714018824032260609549172789609126573143056533524507495227767231486571607263623101272679007291152555511050851453465363178284372038700552109034674378132269188355515016180574866162770917042003247648258579967053445229013275683314769999374744856465677427006319320887892246527),
)


def check(test, why):
    if not test:
        raise ArithmeticError(why)


def walk(y, t, den=1):
    """Fixed odd denominator. Return the terminal numerator and parity list."""
    w = []
    for _ in range(t):
        w.append(y % 2)
        y = (3*y + den)//2 if y % 2 else y//2
    return y, w


def positive(bits, steps=0, odds=0):
    p = 3**odds
    for h, b in enumerate(bits, steps+1):
        p *= 3 if b else 1
        if p < 1 << h:
            return False
    return True


def backwards(bits):
    p = 1
    for s, bit in enumerate(reversed(bits), 1):
        p *= 3 if bit else 1
        check(p <= 3 << s, "suffix barrier")


def phase(a, q):
    for _ in range(q % 3):
        a = PI[a]
    return a


def head():
    origin = walk(U, 187)[0]
    check(3**118 > 1 << 187, "up drift")
    live = []
    for j in range(-MARGIN, J[-1]+MARGIN+1):
        y, w = walk(U+j, 187)
        if positive(w):
            live.append(j)
            check(y == origin+j and sum(w) == 118, "up return")
    check(tuple(live) == J, "exact isolation")
    print("up 187/118, isolated offsets", J)
    return origin


def bridge():
    check(3**5 < 1 << 8 and 1053 == 81*13, "down drift and denominator")
    check(sorted(PI) == list(range(8)), "permutation")
    for a, j in enumerate(J):
        check(PI[PI[PI[a]]] == a, "period divides three")
        r = phase(a, 8)
        z, w = walk(196675+1053*j, 64, 1053)
        check(z == 81*Z[r] and sum(w) == 37+E[r], "64-step bridge")
        check(positive(w, 187*315, 118*315), "forward bridge barrier")
        z, w = walk(Z[a], 8, 13)
        check(z == Z[PI[a]] and sum(w)+E[a] == 5+E[PI[a]], "permuted return")
        check(13*V0[a] == Z[a]-203*3**E[a], "integer join")
    print("bridge 64 steps, down 8/5, permutation", PI)


def endings():
    check(3**665 > 1 << 1054 and 3**971 < 1 << 1539, "gamma bounds")
    check(118*1054-187*665 == 17 and 8*971-5*1539 == 73, "drift bounds")
    check(73*ONSET > (9*315+18)*971, "p bound")
    check(17*ONSET > (9*8+118+748+11)*665, "q bound")
    check(118*8-187*5 == 9 and len(ENDINGS) == 9, "determinant")
    for r, (t, f, v) in enumerate(ENDINGS):
        d = 118*t-187*f
        check(d % 9 == r and d <= 11 and 8*f-5*t <= 50, "class and bounds")
        outputs, tails = [], []
        for u, e in zip(V0, E):
            y, w = walk(u+3**e*v, t)
            check(sum(w)+e == f, "final weight")
            outputs.append(y)
            tails.append(w)
        check(tuple(y-outputs[0] for y in outputs) == Y, "exact marks")
        for q in range(8, 14):
            for a, j in enumerate(J):
                b = phase(a, q)
                z, w = walk(196675+1053*j, 8*q, 1053)
                check(z == 81*Z[b] and sum(w) == 5*q-3+E[b], "phase join")
                check(sum(w+tails[b]) == 5*q-3+f, "total")
                backwards(w[64:]+tails[b])
        print("r t f 8f-5t 118t-187f", r, t, f, 8*f-5*t, d)


def votes():
    target = (2, 3, 5, 6, 13, 16, 24, 27)
    check({y % 32 for y in Y} == {(y+19) % 32 for y in target}, "second pattern")
    labels = [1 if sum(walk(y, 3)[1]) < 2 else -1 for y in range(8)]
    check(sum(labels) == 0, "future labels")

    def mixed(y, bits):
        z, w = walk(y, 2)
        return labels[z % 8] if w == bits else 0

    inv = pow(3, -1, 32)
    for y in range(32):
        check(mixed(y, [1, 0]) == mixed(y-inv, [0, 1]), "mixed translation")
    for sigma in (1, 3, 5, 7):
        row = []
        for q in range(3):
            lower = []
            for t in range(32):
                hist = Counter()
                last, level = -MARGIN, 0
                for a, j in enumerate(J):
                    # Departure j affects the placement starting at j+1.
                    hist[level] += j+1-last
                    last = j+1
                    y = Y[phase(a, q)]-t*inv
                    level += mixed(y+4*sigma*inv, [1, 0])-mixed(y, [1, 0])
                hist[level] += J[-1]+MARGIN+2-last
                total = sum(hist.values())
                check(total == 2*MARGIN+J[-1]+2, "placement count")
                lower.append(total-max(hist.values()))
            bound = max(min(lower[(u+l) % 32] for l in range(27)) for u in range(32))
            check(bound >= 36, "run of 27")
            row.append(bound)
        print("shift", sigma, "bounds by q mod 3", *row)


def cover():
    mod = 512*665
    points = sorted((665*r-389*(c+1)) % mod
                    for c in range(512) for r in range(512) if not c & r)
    gaps = [b-a for a, b in zip(points, points[1:]+[points[0]+mod])]
    check(len(points) == 3**9 and max(gaps) == 160, "single scale cover")
    check(665*568-389*971 == 1 and 161*971 < 665*(2*971-3*568), "cover error")
    check(4*161 < 665 and 3*568 < 2*971, "record bound and high bit")
    print("dyadic cover, points", len(points), "maximum circular gap", max(gaps))


def examples(origin, table=ENDINGS, thresholds=None):
    # Exact parity by bitset Pascal addition. Bit a counts prefixes of weight a
    # modulo two. At each time discard everything below the current barrier.
    rows = {}
    counts, bottom, power = 1, 0, 1
    for m in range(1, 75000):
        counts ^= counts << 1
        if power < (1 << m):
            power *= 3
            bottom += 1
            counts &= -1 << bottom
        # In the lower phase m=f_i+1 so c_m=i+1 instead of i.
        lower = thresholds is not None
        i = bottom-int(lower)
        if i < ONSET or (not lower and power > 1 << (m+1)):
            continue
        n = m+2
        pk = (3 if lower else 9)*power
        if not (1 << (n+1) < pk and 3*pk < 1 << (n+3)):
            continue
        # Only 11 odd in the main examples, only 00 in the supplement.
        if ((counts >> i) & 7) != (4 if lower else 1):
            continue
        r = (118*m-187*(i+4)) % 9
        if lower:
            c, s = thresholds[r]
            if (power << s) < (3**c << m):
                continue
        rows.setdefault(r, (m, i))
        if len(rows) == 9:
            break
    check(len(rows) == 9, "one odd extreme, all nine classes")
    P, L = 3**118, 1 << 187
    for r, (m, i) in sorted(rows.items()):
        t, f, v = table[r]
        A, B = m-t, i+4-f
        p, q = (8*B-5*A)//9, (118*A-187*B)//9
        check(p >= 315 and q >= 8 and (187*p+8*q, 118*p+5*q) == (A, B), "counts")
        mod = 1 << (m+5)
        tailmod = mod >> (187*p)
        c = (196675*pow(1053, -1, tailmod) + (1 << (8*q))*pow(3, -(5*q-3), tailmod)
             * (v-203*pow(13, -1, tailmod))) % tailmod
        # Fixed point of the first affine branch, then the adjustment to c.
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
        print("sample r i n p q", r, i, m+2, p, q)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--examples"]):
        raise SystemExit("usage: python3 -B eight.py [--examples]")
    out = head()
    bridge()
    endings()
    votes()
    cover()
    if sys.argv[1:]:
        examples(out)
    print("PASS. Eight isolated trajectories, nine classes, all odd widths.")
