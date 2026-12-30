"""Recompute the arithmetic in Paper 1, sections 4.3–6 and Table 1.

Run with Python 3.9+ and optionally pass a Markdown file to compare Table 1.
The local bounds and the five-element list are inputs. This does not repeat
the residue searches, prove exhaustiveness or check the Lean proofs.
"""
import re
import sys
from fractions import Fraction as Q
from pathlib import Path


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


# (runs, input bits, odd steps, pair groups or zero). Independent of the prose.
ENTRY = [(5, 74, 90, 0)]
EARLY = [(4, b, p, 0) for b, p in
         [(125, 144), (203, 223), (333, 354), (532, 554), (852, 879)]]
OWN = [(4, 125, 153, 0), (3, 217, 234, 0), (3, 348, 372, 0),
       (3, 563, 589, 0), (3, 905, 934, 0)]
TRIPLES = [(3, 1444, 1481, 0), (3, 2305, 2503, 0),
           (3, 3766, 4270, 0), (3, 6261, 7546, 0)]
# BandPairs.lean, followed by LateBounds.lean and NextGroups.lean.
PAIRS = [
    (10672, 10726, 1000), (16944, 17012, 880), (26894, 26989, 730),
    (42680, 42835, 570), (67735, 68006, 460), (107514, 108024, 360),
    (170702, 171705, 280), (271142, 273133, 220), (430914, 434968, 170),
    (685354, 693437, 135), (1090990, 1107496, 105),
    (1740990, 1827254, 32), (2809872, 2949079, 32), (4534985, 4647328, 64),
    (7253518, 7433186, 64), (11601687, 11889037, 64), (18556383, 19144668, 50),
    (29755386, 30996534, 38), (47887343, 50598113, 28), (77485584, 83626251, 20),
    (126404206, 140714733, 14), (208717724, 241798862, 10), (350162155, 429447296, 7),
    (601374787, 919094642, 3), (1139015114, 2041666040, 2),
]
MIDDLE = TRIPLES + [(2, *p) for p in PAIRS[:11]]
LATE = [(2, *p) for p in PAIRS[11:]] + [(1, 2333323025, 2333323024, 0)]
E0, LAST = 532742806, 1178508152627
K_STAR, K1 = 6586818670, 4640282259296926456
K2, K3 = 205632218873398596256, 7941964418702608664581
K4 = 5399617844913267584627353565


def land(h, runs, price):
    return h + 179 * price - 305 * runs


def table(own=False):
    h = 306 * 74
    total = runs = 0
    rows = []
    for lower, block in [(h, ENTRY), (37355 if own else 37332, OWN if own else EARLY),
                         (440953, MIDDLE), (E0, LATE)]:
        check(h <= lower, ("join", h, lower))
        h = lower
        for r, b, p, g in block:
            check(h <= 306 * b, ("entry", h, b))
            if r <= 2:
                check(b == (h + 305) // 306, ("rounded entry", h, b))
            if r == 1:
                check(p == h // 306, ("single", h, p))
            runs += r
            total += p
            h = land(h, r, p)
            rows.append((r, b, p, g, runs, total, h))
    check(rows[0][-3:] == (5, 90, 37229), "entry")
    check(rows[5][-3:] == ((21, 2372, 440953) if own else (25, 2244, 416798)), "early")
    check(rows[20][-3:] == ((55, 2972503, 532084032) if own else
                            (59, 2972375, 532084032)), "middle")
    check(rows[32][-1] == 184020684525 and h == 1131661666374, "late heights")
    check(total - rows[20][-2] == 6319156047, "late sum")
    if not own:
        check(306 * 852 - rows[4][-1] == 35, "852-bit entry")
        check(land(306 * 532, 4, 554) - 306 * 852 == 26, "rounding loss")
        check(K_STAR - 2 * (2644 + 59 + rows[20][-2]) - 6319156047 == 261712467,
              "margin using row totals")
    return rows


def compare_markdown(path, expected):
    found = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not re.match(r"^\|\s*(?:one|two|three|four|five) runs?\s*\|", line):
            continue
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        check(len(cells) == 8, (path, i, "expected eight columns"))
        groups = re.search(r"G\s*=\s*([\d,]+)", cells[4])
        fields = cells[1:4] + [groups[1] if groups else "0"] + cells[5:]
        row = tuple(int(s.replace(",", "")) for s in fields)
        check(len(found) < len(expected) and row == expected[len(found)], (path, i, row))
        found.append(row)
    check(found == expected, (path, "rows found", len(found)))
    print(f"{path}: all {len(found)} rows agree")


def five_starts():
    # HeightProfile.highFive and Local74.witness.
    def step(x):
        return (3*x + 1)//2 if x % 2 else x//2

    witness = 16375805296118719578111
    for x in (2545415607685411241983, 12083317783574928687103,
              13133243776800984806031, witness, 17973469459750926313471):
        check(x % 2 and x < 2**74, x)
        t, count = x, 0
        for j in range(5):
            while t % 2:
                count += 1
                t = step(t)
            while t % 2 == 0:
                t = step(t)
            if x == witness and j == 3:
                check(count == 89, "four-run witness")
        check(count == 91, (x, count))
        t = x
        for _ in range(1024):
            t = step(t)
        check(t in (1, 2), (x, t))


# SinglePair.lean and Rows33.lean. These are strict upper bounds H, so charge H-1.
OLD = [62, 93, 146, 233, 368, 589, 930, 1474, 2340, 3721, 5945, 9463, 15065,
       23984, 38186, 60797, 96801, 156010, 251537, 409984, 672096, 1226406,
       1827255, 2949080, 4647329, 7433187, 11889038, 25909210, 42617943,
       64838980, 147591940, 219145558, 475462167]


def forward(j, h=LAST, pairs=()):
    total = 0
    for limit in pairs:
        if j < 2:
            break
        j -= 2
        total += limit - 1
        h = land(h, 2, limit - 1)
    for _ in range(j):
        price = h // 306
        total += price
        h = land(h, 1, price)
    return total


def restart(skip, bits, j, end=33):
    h = land(306 * 49, 2 * skip, sum(OLD[:skip]) - skip)
    check(bits * 306 <= h, ("restart height", skip, bits))
    return forward(j, h, OLD[skip:end])


def test(n, d, k, f):
    for j in range(1, d + 1):
        check(n * f(j) < j * k, ("testCap", n, d, k, j))
    return d


def route(r, own=False):
    # LongEntry.shiftTests or FiveTransfer.nextTests, including short prefixes.
    cost, late = (2972413, 6580868257) if own else (2972419, 6580868245)
    check(6319156047 <= late and land(E0, 29, late) <= LAST, "late budget")

    def w(j):
        return cost + (0 if j <= 50 else late + forward(max(0, j-50-r)))

    def z(j):
        return 90 + w(max(0, j-5))

    def g(j):
        return 97 + w(max(0, j-4))

    def f(j):
        return 47 + z(max(0, j-3))

    def incoming(j, width, price):
        return 2644 + price + z(max(0, j-1-width))

    n = r + 64
    count = sum(test(n, *args) for args in [
        (n-2, 72057431991, f), (n-16, 72057431991, g), (n, 137528045312, f),
        (n, 890638885193, g), (n-8, 2*K_STAR, f)])
    a = sum(incoming(j, 3, 47) for j in (n-5, n//2))
    d = sum(incoming(j, 4, 59) for j in (4, n-4))
    check(2*n <= 3*(n-5) and (K_STAR-a, K_STAR-d) == (25, 1), ("TwoTests", a, d))
    n += 43
    wide = sum(test(n, *args) for args in [
        (n-9, K1, g), (n, K2, z), (n-1, K2, g), (n-5, K2, w), (n, K3, w)])
    if own:
        b, c = restart(11, 9322, n), restart(10, 5847, n)
    else:
        check(9322 * 306 < 10671 * 306 <= 3265493, "highRestart entry")
        b = c = 2954331 + late + forward(n - 22 - 29)
    check(b < 2**94 and c < K4, ("restart", b, c))
    if n == 140:
        check(z(n) == 165781395194053194501 and b == 4171452846495915429146207142,
              ("full profile", z(n), b))
    label = "own certificates" if own else f"exchange r={r}"
    print(f"{label} ({n-42}/{n+1}): {count} base and {wide} profile tests, "
          f"endpoint margins {K_STAR-a}, {K_STAR-d}, restarts {b}, {c}")


def log_bounds(x, terms=120):
    """Bound log(x) by the atanh series and a geometric majorant for its tail."""
    z = Q(x-1, x+1)
    lo = 2 * sum(z**i / i for i in range(1, 2*terms, 2))
    return lo, lo + 2*z**(2*terms+1) / ((2*terms+1)*(1-z*z))


L2, U2 = log_bounds(2)
L3, U3 = log_bounds(3)


def jump(a, b, c, d, charge, expected, multiple=1):
    """Upper bound 'charge' is on the unscaled logarithmic gap."""
    gap = a*L2 - b*U3
    check(a*d-b*c == 1 and c*U2-d*L3 < 0, ("determinant", a, b))
    check((multiple-1)*b <= d and charge < multiple*gap, ("gap", a, b))
    check(b+d == expected, ("denominator", b+d, expected))
    return gap


def quad(r):
    return Q(11*(r//4) + 2*(3*((r%4)//2) + 2*(r%2)), 4)


def arc(r):
    return min(quad(r), Q(97*r + 49 + 16*(r%2), 162))


def measure(n, a, b, limit):
    # Numerical premise of Cycles.oddCount_lt. Check every possible run count.
    check(n <= 2**a and limit < 2**b, "measure parameters")
    for m in range(1, n+1):
        check((65**m - 41**m)*(231+a+58*b) <= 24*limit*41**(m-1), ("measure", m))


def shapes():
    # Finish38.finishFlexible. Use the worst lengths at n = 97.
    floor = 2**38
    jump(272500658, 171928773, 357638239, 225644606, quad(97)/floor, 397573379)
    test(97, 60, 397573379, lambda j: restart(0, 49, j, 30))
    gap = jump(10439860591, K_STAR, 103768467013, 65470613321,
               (Q(60, 2048) + arc(37))/floor, 72057431991, multiple=9)
    check(arc(37) == Q(7308, 324) and arc(8) == Q(1650, 324), "arc charges")
    check(Q(89, 1024)+arc(8) < 2*floor*gap, "multiples 2 through 8")
    check(arc(4) == Q(437, 162) and arc(2) == Q(486, 324), "short arc charges")
    check(Q(92, 2048)+Q(1, 32)+arc(4) < Q("2.773703") < Q("2.782623") < floor*gap,
          "final charge")
    jump(114208327604, 72057431991, 103768467013, 65470613321,
         (Q(81, 2**39)+Q(14, 1024)+arc(2))/floor, 137528045312)
    jump(217976794617, 137528045312, 1193652440098, 753110839881,
         Q(97, 2**48), 890638885193)
    jump(630118245525664765, 397560349370386783, 6724555128221608268,
         4242721909926539673, Q(97, 2**77), K1)
    bits = land(306*49, 4, sum(OLD[:2])-2) // 306
    test(97, 97, K1, lambda j: restart(2, bits, j, 30))
    limit = 870121826425948596728844073
    jump(550543198726409845420360681, 347354084702895683704606156,
         828567267217721441067369971, 522767741723052913024237917,
         Q(97, 2**bits), limit)
    measure(97, 7, 90, limit)


def profile():
    # BandProfile.finishFive at n = 140. The smaller n have no larger charges.
    jump(630118245525664765, 397560349370386783, 6724555128221608268,
         4242721909926539673, arc(140)/2**71, K1)
    jump(123139092617126647266, 77692117359936589403, 202780263237295321099,
         127940101513462006853, Q(131, 2**77) + arc(9)/2**71, K2)
    jump(325919355854421968365, K2, 12261796429850908150604,
         7736332199829210068325, Q(135+4*2**42+2**45, 2**119), K3)
    jump(3864812267597295609689840565, 2438425051595107335801557824,
         4693379534815017050757210536, 2961192793318160248825795741,
         Q(140, 2**119), K4)
    measure(140, 8, 108, 2**107)
    for k, bits in [(107, 9322), (94, 5847)]:
        check(2**173 * 140 * 2**(k*58) < 2**bits, ("least start", k))


def main():
    if len(sys.argv) > 2:
        raise SystemExit("usage: python3 runs98_audit.py [paper/runs.md]")
    five_starts()
    rows = table()
    table(own=True)
    if len(sys.argv) == 2:
        compare_markdown(Path(sys.argv[1]), rows)
    check(land(306*49, 3, 47) == 22492 <= 306*74, "49-bit height")
    check(land(306*43, 4, 59) == 22499 <= 306*74, "43-bit height")
    check(623 * 4096**2 > 10439860591, "descent range")
    check(land(37332, 20, 2288) <= 440953 < land(37332, 20, 2289), "early ceiling")
    check(sum(p for _, _, p, _ in MIDDLE) == 2970131, "middle price")
    check(sum(p for _, _, p, _ in MIDDLE[4:]) == 2954331, "restart price")
    check(sum(p for _, _, p, _ in LATE[:12]) == 1025072341, "first twelve pairs")
    check(land(E0, 29, 6580868245) == 1178508149816 <= LAST, "last height")
    for r in range(29, 34):
        for s in range(29, r+1):
            early = 16 + r - s
            check(early+34 >= 50 and early+34+s == 50+r, ("prefix length", r, s))
            check(land(E0, s, 6580868245) <= LAST, ("exchange height", r, s))
        route(r)
    route(29, own=True)
    shapes()
    profile()
    print("Both chains, all exchange tests, determinant gaps and measure arithmetic passed.")


if __name__ == "__main__":
    main()
