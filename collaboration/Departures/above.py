"""Arithmetic checks for above.md. Run python3 -B above.py."""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache

from outgoing import chi, exact_lift, step
from ranks import advance, unit

if not __debug__:
    raise RuntimeError("Enable assertions")


def doubling():
    row, den = [1], 1
    print("Depth, odd sites, even u, positive at D=n, positive at D=n^2")
    for n in range(1, 7):
        row, den = exact_lift(row, den)
        new, den2 = exact_lift(row, den)
        q = 3**n
        scale = 4**q-1
        even = 0
        positives = [0, 0]
        for a in range(1, 2*q, 2):
            u = (3*a+1)//2
            even += u % 2 == 0
            b, value, seen = a % q, 0, set()
            for _ in range(q):
                b = (4*b+1) % q
                seen.add(b)
                value = 4*value+row[b]
            assert len(seen) == q and b == a % q
            # Before taking the positive part in (62), including zero.
            for k, D in enumerate((n, n*n)):
                lhs = new[u % (3*q)]-D*new[2*u % (3*q)]
                rhs = row[a % q]*scale-(2*D-1)*value
                assert lhs*(3*a+1)*den*scale == 3*u*rhs*den2
                positives[k] += lhs > 0
        print(n, q, even, *positives)


def visits(h, n):
    # Compare forward grouping with a bounded inverse tree for every
    # possible target of a retained source, including cancellations.
    cutoff = 2**h
    counts = defaultdict(Fraction)
    for x in range(1, cutoff, 2):
        z, s = x, 0
        for t in range(n):
            if z < 2**(8*(t+1)):
                counts[z] += Fraction(chi(x)*3**t, z*2**s)
            z, d = step(z)
            s += d

    @lru_cache(None)
    def inverse(z, t):
        if t == 0:
            return Fraction(chi(z), z) if z < cutoff else Fraction()
        total = Fraction()
        w = 2*z
        # If x<cutoff, S^(t-1)(x)+1 <= cutoff*(3/2)^(t-1).
        while (w+2)*2**(t-1) <= cutoff*3**t:
            if w % 3 == 1:
                y = (w-1)//3
                total += Fraction(3*y, w)*inverse(y, t-1)
            w *= 2
        return total

    maximum = cutoff*3**(n-1)//2**(n-1)
    for z in range(1, maximum, 2):
        val = sum(inverse(z, t) for t in range(n) if z < 2**(8*(t+1)))
        assert val == counts.get(z, 0)
    assert max(counts) < maximum
    inverse.cache_clear()
    print(h, n, maximum//2, sum(v != 0 for v in counts.values()))


def parity():
    # First entries can be even. Use all integers in each octave.
    tested, surviving, climbs = 0, 0, 0
    for j in range(1, 17):
        H = 2**j
        masks = set()
        extreme = [0]*3
        for z in range(H, 2*H):
            y, low, word, p = z, z, 0, 1
            crossed = [False]*3
            for t in range(1, j+1):
                if y % 2:
                    word |= 1 << (t-1)
                    p *= 3
                    y = (3*y+1)//2
                else:
                    y //= 2
                low = min(low, y)
                for k, root in enumerate((4, 8, 16)):
                    crossed[k] |= 3*p >= root*2**t
                    if t < j and low >= H and y > root*low:
                        assert crossed[k]
                        climbs += 1
            if low >= H:
                # The correction is at most exp(j/(3H)).
                assert 2*p*3*H >= (3*H-j)*H
                surviving += 1
            masks.add(word)
            for k, hit in enumerate(crossed):
                extreme[k] += hit
            tested += 1
        assert len(masks) == H
        for root, cnt in zip((4, 8, 16), extreme):
            assert root*cnt <= 3*H
    print("Parity words, paths above floor through j, rapid climb tests triggered")
    print(tested, surviving, climbs)


def crossing():
    # Exhaust the last letter in (64) for finite prefixes. Upper bounds
    # on each crossing use no earlier stopping restrictions.
    tested = maximum = 0
    for B in (8, 17):
        for t in range(9):
            for s in range(t, 5*t+1):
                for d in range(1, 2*B+1):
                    by_octave = defaultdict(int)
                    for k in range(1, 4*B+1):
                        before = 2**k*3**t
                        after = 3*before
                        if before < 2**(B+s) or after >= 2**(B+s+d):
                            continue
                        for i in range(B+1):
                            if 2**(i+s+d) < after < 2**(i+2+s+d):
                                by_octave[i] += 1
                                assert d >= B-i-2
                                assert by_octave[i] <= 3
                                tested += 1
                                maximum = max(maximum, by_octave[i])
    print("Crossing incidences, maximum initial octaves per fixed prefix, letter and landing octave")
    print(tested, maximum)


def orbit(x, count):
    states = [x]
    total = 0
    for _ in range(count):
        x, d = step(x)
        states.append(x)
        total += d
    return states, total


def selector():
    print("Depth, least simple start, midpoint, d_t enclosure in units of 10^-9")
    row, den, approx, err = [1], 1, [unit], 0
    selected = {}
    for t in range(1, 33):
        witness = 2*4**t-1
        assert orbit(witness, 2*t)[0] == [
            3**j*2**(2*t+1-j)-1 for j in range(2*t+1)]
        for x in range(1, witness+1, 2):
            v, _ = orbit(x, 2*t)
            if len(set(v)) == 2*t+1:
                break
        selected[t] = x
        z = v[t]
        assert z < 2*6**t
        if t >= 2:
            A = selected[t//2]
            assert min(v[:t+1]) >= A
            for b in range(1, A, 2):
                assert z not in orbit(b, t)[0]
        if t <= 12:
            approx, err = advance(approx, err)
            bot = approx[z % len(approx)]
            lo, hi = Fraction(bot, z*unit), Fraction(bot+err, z*unit)
            s = orbit(x, t)[1]
            assert hi >= Fraction(3**t, z*2**s)
            if t <= 7:
                row, den = exact_lift(row, den)
                exact = Fraction(row[z % len(row)], z*den)
                assert lo <= exact <= hi
                assert exact >= Fraction(3**t, z*2**s)
            print(t, x, z, int(10**9*lo), -((-10**9*hi)//1))
    print("Selector changes through depth 32")
    print([(t, x) for t, x in selected.items() if selected.get(t-1) != x])
    assert all(selected[t] == 27 for t in range(4, 21))
    assert selected[21] == 73
    assert orbit(27, 42)[0][-3:] == [5, 1, 1]


if __name__ == "__main__":
    doubling()
    print("Source bits, depth, target sites tested in (66), nonzero signed sums")
    for bits, depth in ((5, 6), (9, 7), (12, 8)):
        visits(bits, depth)
    parity()
    crossing()
    selector()
