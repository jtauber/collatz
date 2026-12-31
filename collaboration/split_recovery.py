"""Bayes recovery of the common prefix length in a ternary Syracuse collision.

Run python3 -B split_recovery.py. Only the standard library is needed.
Rational cross-checks through depth five. Integer enclosures for both
success probabilities at every depth. Binary64 for entropy.
"""
from fractions import Fraction as Q
from math import fsum, log2


def require(test, tag):
    if not test:
        raise ArithmeticError(tag)


def transfer(a, power):
    """Sum the affine branch weights to power 1 or 2 on the next quotient."""
    m = 3 * len(a)
    zero = a[0] * 0
    out = [zero] * m
    period = 2 * len(a)
    # out(y/2) = 2^(-power) (out(y) + 3^power a((y-1)/3) 1_{y=1 mod 3}).
    y, v = 1, zero
    for lap in range(2):
        for _ in range(period):
            if y % 3 == 1:
                v += 3**power * a[y//3]
            v /= 2**power
            y = (y+m*(y % 2))//2
            out[y] = v
        require(y == 1, "orbit")
        if lap == 0:
            ratio = Q(1, 2**(power*period)) if isinstance(zero, Q) else 2.0**(-power*period)
            v /= 1 - ratio
    return out


def direct(a, power):
    """Independent exact forward sum by exponent classes mod ord(2)."""
    m, period = 3*len(a), 2*len(a)
    out = [Q(0)] * m
    for e in range(1, period+1):
        w = Q(3, 2**e)**power / (1-Q(1, 2**(power*period)))
        inv = pow(2, -e, m)
        for x, prob in enumerate(a):
            out[(3*x+1)*inv % m] += w*prob
    return out


def project(rows):
    m = len(rows[0])//3
    return [[sum(col) for col in zip(a[:m], a[m:2*m], a[2*m:])] for a in rows]


def win(rows):
    return sum(map(max, zip(*rows))) / sum(map(sum, rows))


def run(depth, exact):
    one = Q(1) if exact else 1.0
    f, tails = [one], [[one]]
    energy = [one]
    for n in range(1, depth+1):
        prev, old = f, tails
        f = transfer(prev, 1)
        tails = [[x*x for x in f]] + [transfer(row, 2) for row in old]
        if exact:
            require(f == direct(prev, 1), ("density", n))
            require(tails[1:] == [direct(row, 2) for row in old], ("powers", n))
        size = len(f)
        energy.append(sum(tails[0])/size)
        rows = [[x-y for x,y in zip(a,b)] for a,b in zip(tails,tails[1:])] + [tails[-1]]
        for k, a in enumerate(rows):
            target = energy[n-k] - energy[n-k-1] if k < n else one
            if exact:
                require(min(a) >= 0 and sum(a)/size == target, ("split", n,k))
            else:
                require(abs(fsum(a)/size-target) < 1e-9, ("mass", n,k))
                require(all(x >= -1e-12 * total for x,total in zip(a,tails[0])), ("neg", n,k))
        total = sum(tails[0])
        entropy = fsum(float(x) * log2(float(y/x)) for row in rows
                       for x,y in zip(row,tails[0]) if x > 0) / float(total)
        full, half = win(rows), None
        value = full
        for h in reversed(range(n)):
            rows = project(rows)
            score = win(rows)
            require(score <= value if exact else score <= value+1e-10, ("information", n,h))
            if h == n//2:
                half = score
            value = score
        if exact:
            require(full < 1, ("overlap", n))
            require(value == max([one]+[x-y for x,y in zip(energy[1:],energy)])/energy[n], "blind")
        yield float(full), float(half), entropy


def enclose(depth, bits=80):
    """Certify full and partial success by rounding each recurrence outwards.

    A pair of integer arrays encloses the values multiplied by 2**bits.
    A geometric bound at the initial point lets us avoid a division by
    1 - 2**(-period*power). The final circuit is already accurate enough.
    """
    scale = 1 << bits

    def propagate(pair, power):
        low, high = pair
        size = 3 * len(low)
        period = 2 * len(low)
        factor, divisor = 3**power, 2**power
        left, right = [0] * size, [0] * size
        # Taking the maximum over the cycle gives v <= factor*max/(divisor-1).
        a, b, y = 0, (factor * max(high) + divisor - 2) // (divisor - 1), 1
        for _ in range(1 + (bits + 32 + period - 1)//period):
            for _ in range(period):
                if y % 3 == 1:
                    a += factor * low[y//3]
                    b += factor * high[y//3]
                a //= divisor
                b = (b + divisor - 1) // divisor
                y = (y + size*(y % 2))//2
                left[y], right[y] = a, b
        return left, right

    f = ([scale], [scale])
    tails = [f]
    for n in range(1, depth+1):
        f = propagate(f, 1)
        square = ([x*x//scale for x in f[0]], [(x*x+scale-1)//scale for x in f[1]])
        tails = [square] + [propagate(pair, 2) for pair in tails]
        low, high = [], []
        for (a,b), (c,d) in zip(tails, tails[1:]):
            low.append([max(0, x-y) for x,y in zip(a,d)])
            high.append([x-y for x,y in zip(b,c)])
        low.append(tails[-1][0])
        high.append(tails[-1][1])
        bounds = []
        for h in range(n, n//2-1, -1):
            if h in (n, n//2):
                lo = Q(sum(map(max, zip(*low))), sum(square[1]))
                hi = Q(sum(map(max, zip(*high))), sum(square[0]))
                require(0 < lo <= hi < 1 and hi-lo < Q(1, 10**12), ("enclosure", n, h))
                bounds.append((lo,hi))
            if h > n//2:
                low, high = project(low), project(high)
        yield bounds


if __name__ == "__main__":
    reference = list(run(5, True))
    certificates = list(enclose(10))
    print(" n   all trits   first half   conditional bits")
    for n, row in enumerate(run(10, False),1):
        if n <= len(reference):
            require(max(abs(a-b) for a,b in zip(row,reference[n-1])) < 1e-10, ("float", n))
        for value, (lo, hi) in zip(row[:2],certificates[n-1]):
            require(round(lo*10**8) == round(hi*10**8) == round(value*10**8), ("round", n))
            require(round(lo*10**6) == round(hi*10**6) == round(value*10**6), ("table", n))
        print(f"{n:2d}  {row[0]:.8f}   {row[1]:.8f}    {row[2]:.8f}")
