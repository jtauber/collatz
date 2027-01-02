"""Finite checks for typical-535.md. Standard library only, no network."""
from fractions import Fraction as F
from itertools import combinations
from math import sqrt
from pathlib import Path
from random import Random


def enclosure():
    lines = Path(__file__).with_name("rate_535.txt").read_text().splitlines()
    prev = [0, 1 << 46] * 2
    for i, line in enumerate(lines, 1):
        step, q, a, b, d, e = map(int, line.split())
        assert step == i * 100 and q == 1 << 46
        assert prev[0] <= a <= b <= prev[1] and prev[2] <= d <= e <= prev[3]
        prev = a, b, d, e
    assert step == 400
    assert 2**50508 < 3**31867 and 3**79335 < 2**125743
    low, high = F(d - b, 2 * q), F(e - a, 2 * q)
    assert F("0.0465854") < low/2 <= high/2 < F("0.0465861")
    lower = low / (2 - F(50508, 31867))
    upper = high / (2 - F(125743, 79335))
    assert F("0.2244879") < lower <= upper < F("0.2244908")
    print("rational bounds for c:", lower, upper)


def separation():
    count = 0
    for total in range(1, 18):
        for size in range(1, total + 1):
            seen = set()
            for mids in combinations(range(1, total), size - 1):
                times = (0,) + mids + (total,)
                h = 0
                for s in times[:-1]:
                    h = 3*h + (1 << s)
                assert h not in seen
                seen.add(h)
                rem = h
                for j, s in enumerate(times[:-1]):
                    assert (rem & -rem) == 1 << s
                    rem -= 3**(size-1-j) << s
                assert rem == 0
                count += 1
    print("separated offsets and recovered words:", count)


def all_suffixes():
    returns = cuts = terminal = 0
    # Compare theta_i = H_i / Q_i with x_i - 3^i N / Q_i.
    for start in range(3, 20000, 2):
        x, h, q, main = start, 0, 1, start
        vertices = [x]
        low = []
        while x > 1:
            raw = 3*x + 1
            power = raw & -raw
            x = raw // power
            above = h > q
            h, q, main = 3*h + q, q*power, 3*main
            assert x*q == main + h and h != q
            if above and h < q:
                if x > 1:
                    returns += 1
                else:
                    terminal += 1
            low.append(x > 1 and h < q)
            vertices.append(x)
            assert len(vertices) < 1000
        # Include every nonterminal date below one, even without a crossing.
        hits = 0
        for z, flag in zip(reversed(vertices[:-1]), reversed(low)):
            hits += flag
            if hits:
                assert 2 * 4**(hits-1) < z * 3**hits
            cuts += 1
    assert returns == 26596
    print("inherited-history cuts:", cuts, "returns:", returns,
          "terminal crossings excluded:", terminal)


def sparse_clock():
    tests = 0
    # Observe two pairs across block boundaries. The full halving masks
    # have equal multiplicity in the unrestricted octave.
    for L, h, a, length in [(16, 0, 0, 14), (18, 1, 2, 14), (20, 2, 0, 14)]:
        mod = 3**h
        first = (1 << (L-1)) + 1
        first += 2 * ((a-first)*pow(2, -1, mod) % mod)
        hist = {}
        # A mask marks each completed odd step by cumulative halvings.
        for start in range(first, 1 << L, 2 * mod):
            x = start
            u = mask = 0
            while u < length:
                v = 3*x+1
                w = v & -v
                u += w.bit_length()-1
                if u > length:
                    break
                x = v//w
                mask |= 1 << (u-1)
            hist[mask] = hist.get(mask, 0) + 1
        # Compare actual coarsened records with independent geometric letters
        # stopped at a deterministic halving budget. Multiplicity by mask
        # differs by <1 from the uniform prediction in each progression.
        actual, expected = {}, {}
        pop = sum(hist.values())
        for mask in range(1 << length):
            assert abs(hist.get(mask, 0)*(1<<length) - pop) < 1<<length
            times = [0]+[j+1 for j in range(length) if mask >> j & 1]
            word = [y-x for x,y in zip(times,times[1:])]
            groups = tuple(sum(word[i:i+3]) for i in range(0,len(word),3))
            key = len(word), groups, tuple(word[2:4]), tuple(word[5:7])
            actual[key] = actual.get(key, 0) + hist.get(mask, 0)
            expected[key] = expected.get(key, 0) + 1
            tests += 1
        err = sum(abs(actual[k]*(1<<length) - v*pop) for k,v in expected.items())
        assert err <= sum(abs(hist.get(m, 0)*(1<<length) - pop) for m in range(1<<length))
        if not h:
            assert not err
    print("finite valuation masks and grouped clock comparisons:", tests)


def sample():
    # An illustration only. The arithmetic of the crossings is exact.
    rng = Random(535)
    print("bits  sample  mean_R/bits  Var_R/bits  mean_R  centred_mean/sqrt(bits)")
    for bits, size in [(64, 4096), (256, 4096), (1024, 2048), (2048, 1024)]:
        counts = []
        for _ in range(size):
            x = (1 << (bits-1)) + 2*rng.getrandbits(bits-2) + 1
            h, q, r = 0, 1, 0
            for j in range(10*bits):
                raw = 3*x+1
                p = raw & -raw
                x = raw//p
                was_above = h > q
                h, q = 3*h + q, q*p
                if x == 1:
                    break
                r += was_above and h < q
            assert x == 1, "unresolved observation, never discard a start"
            counts.append(r)
        mean = sum(counts)/size
        var = sum((r-mean)**2 for r in counts)/size
        print(bits, size, f"{mean/bits:.6f} {var/bits:.6f} {mean:.4f}",
              f"{(mean-.224489*bits)/sqrt(bits):.5f}")


def model():
    # A separate experiment on independent letters. The variance comparison
    # illustrates why the random clock appears in the limiting variance.
    rng = Random(534)
    size, warm, n = 4096, 128, 1024
    stats = []
    for _ in range(size):
        h, q, count, u = 0, 1, 0, 0
        for i in range(-warm, n):
            # One plus the number of trailing zeroes in independent fair bits.
            word = rng.getrandbits(64)
            assert word
            e = (word & -word).bit_length()
            above = h > q
            h, q = 3*h + q, q << e
            if i >= 0:
                u += e
                count += above and h < q
        stats.append((count, u-2*n))

    def estimate(coef):
        ys = [hits - coef*delay for hits, delay in stats]
        mean = sum(ys)/size
        return sum((y-mean)**2 for y in ys)/(size*n*(2-1.584962500721156))

    print("independent model: trials, length, crossings/letter, fixed-time variance/mu, corrected variance/mu")
    print(size, n, f"{sum(x for x,_ in stats)/(size*n):.6f}",
          f"{estimate(0):.6f} {estimate(.224489):.6f}")


if __name__ == "__main__":
    enclosure()
    separation()
    all_suffixes()
    sparse_clock()
    sample()
    model()
