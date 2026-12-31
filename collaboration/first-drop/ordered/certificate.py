"""Integer certificate for the ordered three-departure theorem.

Python 3.9+, no input files or dependencies. Run with python3 -B certificate.py.
The only large set computations are three exact cyclic difference covers.
"""

from collections import Counter
from itertools import combinations


HEAD = 488060929395154635847200399515
UP = (1854, 1086, 1598, 1982, 446, 2014)
DOWN = (156, 157)
GAPS = range(2, 21)


def need(test, message):
    if not test:
        raise ArithmeticError(message)


def walk(x, steps):
    """State, weight, and the complete word, in time order."""
    bits = []
    for _ in range(steps):
        bits.append(x % 2)
        x = (3*x+1)//2 if bits[-1] else x//2
    return x, sum(bits), bits


def safe(bits, budget=1):
    p = budget
    for i, b in enumerate(bits, 1):
        p *= 3 if b else 1
        if p < 1 << i:
            return False
    return True


def tail_safe(bits, bound):
    p = 1
    for i, b in enumerate(reversed(bits), 1):
        p *= 3 if b else 1
        if p > bound << i:
            return False
    return True


def entrance():
    need(0 <= HEAD < 1 << 102, "head residue")
    rows = []
    for j in range(-3, 16):
        y, a, word = walk(HEAD+j, 102)
        if safe(word):
            rows.append((j, a, y))
    z = 991507586719487529035848376801
    need(rows == [(0, 65, z+9), (4, 65, z), (12, 65, z+9)], "ABA isolation")
    need(3**65 >= 2 << 102 and 3**513 >= 128 << 806, "head and reserve")
    print("102-step positive offsets, weights, states", rows)
    for s, f, choices in [(11, 7, UP), (8, 5, DOWN)]:
        need(len(set(choices)) == len(choices) and all(0 <= u < 1 << s for u in choices),
             "distinct residues")
        for u in choices:
            vals = []
            for start in [u, u+9]:
                y, a, bits = walk(start, s)
                need(a == f, "return weight")
                need(safe(bits, 2) if s == 11 else tail_safe(bits, 6), "return barrier")
                vals.append(y)
            need(vals[1]-vals[0] == 9, "gap return")
        print("return", s, f, "gap 9, residues", choices)
    need(3**7 > 2**11 and 3**5 < 2**8, "return slopes")


def corrections(s, f, cap=None):
    """Affine constants for length-s words having f ones."""
    result = []
    for positions in combinations(range(s), f):
        if cap is not None and any(3**(f-i) > cap << (s-j)
                                   for i, j in enumerate(positions)):
            continue
        a = 0
        for j in positions:
            a = 3*a + (1 << j)
        result.append(a)
    need(len({a % (1 << s) for a in result}) == len(result), "parity bijection")
    return result


def next_gaps(values, s, f, gap):
    """For each first word there is at most one compatible second word."""
    d, p = 1 << s, 3**f
    lookup = {a % d: a for a in values}
    for a in values:
        b = lookup.get((a-p*gap) % d)
        if b is not None:
            yield (p*gap+b-a)//d


def transitions():
    A = corrections(19, 12)
    total, last = [], []
    for g in GAPS:
        freq = Counter(next_gaps(A, 19, 12, g))
        total.append(sum(freq[k] for k in GAPS))
        last.append(freq[9])
    need(min(total) >= 2048 and min(last) >= 64, "transition counts")
    print("19-step paths, input gaps 2..20")
    print("  to 2..20", total)
    print("  to 9    ", last)


def cover(values, s, f, twice_delta, ceiling=None):
    """All residues mod 3^f appear as b-a with 2(b-a) >= twice_delta*2^s.

    For a fixed b, the active mask holds -a for all sufficiently small a.
    Rotate it left by b modulo 3^f to add b. No probabilistic test.
    """
    p = 3**f
    values = sorted(values)
    if ceiling is None:
        ceiling = 13 << s
    need(0 <= values[0] and values[-1] <= ceiling, "upper correction bound")
    limit = (1 << p)-1
    active = seen = j = 0
    for b in values:
        while j < len(values) and 2*(b-values[j]) >= twice_delta << s:
            active |= 1 << ((-values[j]) % p)
            j += 1
        t = b % p
        seen |= ((active << t) & limit) | (active >> (p-t))
        if seen == limit:
            break
    need(seen == limit, "incomplete cyclic cover")
    print("cyclic cover", s, f, "words", len(values), "residues", p,
          "minimum required difference", (twice_delta << s)//2)


def steering():
    high = corrections(19, 12, 5)
    low = corrections(16, 10, 4)
    cover(high, 19, 12, 6)
    cover(low, 16, 10, 3)
    fast = [c for c in corrections(18, 12, 16) if c <= 16*3**12]
    need(len(fast) == 17255 and 2*2**18 < 3**12 < 3*2**18, "fast block")
    cover(fast, 18, 12, -16, 16*3**12)
    G = {9}
    for i in range(1, 4):
        G = {u for g in G for u in next_gaps(high, 19, 12, g)}
        print("seed", i, "size", len(G), "min", min(G), "max", max(G))
    need(set(range(-16, 17)) <= G, "seed interval")
    a, b, d, e = 3**12, 3**10, 2**19, 2**16
    need(a > d and 9*e < 10*b < 10*e and 16*b >= 13*e, "slope bounds")
    need(8*a*e == 9*d*b, "upper slope ratio")
    need(a**3*8 < 9*d**3 and a**7*b < d**7*e, "product and down count")
    need(a**3*b < d**3*e and 19*8 >= 16*9, "first extra block and radius")


def arbitrary_gap():
    x, f, u = walk(11755, 19)
    y, g, v = walk(11756, 19)
    need((x,y,f,g) == (11918,11927,12,12), "gap one to nine")
    need(tail_safe(u,5) and tail_safe(v,5), "entry suffix bound")
    need(64*4 > 243 and 8 < 9 and 54 < 64, "middle slope inequalities")
    need(8*971*238 > 5*240*1539 and 7*126797 > 11*80000,
         "both middle multiplicities")
    # t = 11p + 8q.  Check the two coefficients of 8(2p+q)-t.
    need((8*2-11, 8-8) == (5,0), "middle choices at least 2^(t/8)")
    print("gap 1 to 9, entrance cap and middle at 240 steps passed")


def constants():
    # 971/1539 < log_3(2) < 80000/126797.
    need(3**971 < 2**1539 and 3**80000 > 2**126797, "log bounds")
    need(3*80000 < 2*126797, "terminal surplus")
    need((8*971-5*1539)*1600 >= 75*1539, "p >= 1")
    need((12*126797-19*80000)*1600 > 19*126797, "q >= 0")
    need((2*69*971-87*1539)*19000 > 2*579*1539, "large exponent")
    need(102+64*11 == 806 and 65+64*7 == 513, "reserve counts")
    need(5*806-8*513 == -74 and 19*513-12*806 == 75, "affine constants")
    need(len(UP)**64 >= 2**165, "six returns")
    need(165+11*(-74)-5+75 == -579, "placement constant")
    print("onset and exponent inequalities passed")


if __name__ == "__main__":
    entrance()
    transitions()
    steering()
    constants()
    arbitrary_gap()
    print("PASS. All finite obligations.")
