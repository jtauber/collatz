"""First-exit and survival checks. Standard library only, no file writes."""
from fractions import Fraction as Q
from functools import lru_cache


@lru_cache(None)
def logs(r):
    """Bounds on log r via 2 atanh(z), 1 <= r <= 3/2."""
    assert 1 <= r <= Q(3, 2)
    z = (r-1)/(r+1)
    a = sum(2*z**j/j for j in range(1, 21, 2))
    return a, a+2*z**21/(21*(1-z*z))


def step(x):
    a = 3*x+1
    b = a & -a
    return a//b, b.bit_length()-1


def eligible(x):
    """All shortcut gains positive on the log scale through floor(log2 x)."""
    numer = 1
    for j in range(1, x.bit_length()):
        if x % 2:
            numer *= 3
            x = (3*x+1)//2
        else:
            x //= 2
        if numer <= 1 << j:
            return False
    return True


def survival_bounds(limit):
    """Bound the unused eligible weight past 2**m-1 by binary survival.

    At times j < limit, count the surviving words exactly. Sum a rational
    geometric majorant from limit onwards, including that first time.
    """
    r = Q(29, 30)
    assert 3**63 < 2**100
    assert Q(27, 20)**100 < r**100 * Q(17, 10)**63
    counts = {0: 1}
    first, power = 0, 1
    probabilities = [Q(1)]
    for j in range(1, limit):
        while power <= 1 << j:
            first += 1
            power *= 3
        counts = {k: counts.get(k-1, 0) + counts.get(k, 0)
                  for k in range(first, j+1)}
        p = Q(sum(counts.values()), 1 << j)
        if j <= 12:
            assert sum(eligible(x) for x in range(1 << j, 2 << j)) == p*(1 << j)
        assert p <= r**j
        probabilities.append(p)
    bounds = probabilities + [r**limit/(1-r)]
    for j in reversed(range(limit)):
        bounds[j] += bounds[j+1]
    return bounds


def depth(Y):
    k, m = 0, 1
    while m*3 <= Y:
        k, m = k+1, 3*m
    return k


def forward(Y):
    """Direct exits, maxima by terminal y, plus additive squared weights."""
    n = depth(Y)
    all_exits, short, seeds, add = {}, {}, {}, {}
    for x in range(1, Y+1, 2):
        y, k, s = x, 0, 0
        seen = set()
        while y <= Y and y not in seen:
            seen.add(y)
            y, l = step(y)
            k, s = k+1, s+l
        if y <= Y:
            continue
        g = Q(3**k, 2**s)
        all_exits[y] = max(all_exits.get(y, 0), g)
        if k <= n:
            short[y] = max(short.get(y, 0), g)
        if eligible(x):
            seeds[y] = max(seeds.get(y, 0), g)
        add[y] = add.get(y, 0) + (g/y)**2
    assert all(max(short.get(y, 0), seeds.get(y, 0)) == g
               for y, g in all_exits.items())
    return all_exits, short, seeds, add


def reverse(Y, limit=None):
    """Propagate best gains and summed squares on the finite inverse tree."""
    maxima, square = {}, {}
    for y in range(Y+1+(Y % 2), (3*Y+1)//2+1, 2):
        stack = [(y, 0, 0)]
        while stack:
            z, k, s = stack.pop()
            if limit is not None and k >= limit:
                continue
            l = 1
            while (z << l) <= 3*Y+1:
                x, rem = divmod((z << l)-1, 3)
                if rem == 0:
                    g = Q(3**(k+1), 2**(s+l))
                    maxima[y] = max(maxima.get(y, 0), g)
                    square[y] = square.get(y, 0) + (g/y)**2
                    stack.append((x, k+1, s+l))
                l += 1
    return maxima, square


def mass(scores):
    return sum((g/y for y, g in scores.items()), Q(0))


def check_occupation(Y):
    """Section 7.6. Compute full maxima without stopping at the first exit.

    Compare against a separately built ternary table and the eligible roots.
    """
    full, retained = {}, {}
    for x in range(1, Y+1, 2):
        y, gain, live = x, Q(1), eligible(x)
        seen = set()
        while y not in seen:
            assert len(seen) < 10000, "finite occupation check exceeded its budget"
            if y <= Y:
                full[y] = max(full.get(y, 1), gain)
                if y != x and live:
                    retained[y] = max(retained.get(y, 0), gain)
            seen.add(y)
            y, l = step(y)
            gain *= Q(3, 1 << l)
            live = live and gain > 1
    table = [Q(1)]
    for _ in range(depth(Y)):
        m = 3*len(table)
        next_table = [Q(1)]*m
        for z, g in enumerate(table):
            l = 1
            while 1 << l < 3*g:
                a = (3*z+1)*pow(2, -l, m) % m
                next_table[a] = max(next_table[a], 3*g/(1 << l))
                l += 1
        table = next_table
    for y, g in full.items():
        v, short = retained.get(y, 0), table[y % len(table)]
        assert g == max(v, short)
        for r in (1, 3, 16, 64):
            assert -min(v, r) <= max(0, g-r)-v <= max(0, short-r)
    assert len(full) == (Y+1)//2
    return len(retained), sum(full.values())/len(full), sum(retained.values())/len(full)


def advance(old, z):
    """Equation (19) independently propagates the eligible exit weights."""
    if not z % 2:
        return old
    result = old.copy()
    a = result.pop(z, Q(0))
    b = Q(1, z) if eligible(z) else Q(0)
    c = max(a, b)
    v, factor = z, Q(1)
    seen = set()
    while v <= z and v not in seen:
        seen.add(v)
        factor *= Q(3*v, 3*v+1)
        v, _ = step(v)
    if v <= z:
        factor = Q(0)
    d = result.get(v, Q(0))
    if factor*c > d:
        result[v] = factor*c
    losses = (min(a, b), (1-factor)*c, min(factor*c, d))
    assert min(losses) >= 0
    assert sum(old.values())+b-sum(result.values()) == sum(losses)
    return result


def test(Y):
    full, short, seeds, add = forward(Y)
    assert (full, add) == reverse(Y)
    assert short == reverse(Y, depth(Y))[0]
    for r in (1, 2, 4, 8, 16, 32, 64):
        excess = sum((max(g-r, 0)/Q(y) for y, g in full.items()), Q(0))
        bound = sum((min(Q(1, x), Q(r, Y)) for x in range(1, Y+1, 2)
                     if eligible(x)), Q(0))
        assert mass(seeds)-bound <= excess <= mass(seeds)+Q(2, r)
    return (mass(full), mass(short), mass(seeds), sum(add.values(), Q(0))), seeds


def baseline(maximum):
    """Haar integral at each depth. Store a list of (cutoff, gain) per cell.

    At a new depth only cells receiving new words can change. Integrate the
    increase over the old envelope, with measure du/(2u). All breakpoints
    and gains are exact. Bound the log integrals by rational intervals.
    """
    words = [(0, 0, Q(3, 2))]
    levels, total = [], {}
    for k in range(1, maximum+1):
        D = 3**k
        sizes = range(k, D.bit_length())
        contrib = {s: D//3*pow(2, -s, D) % D for s in sizes}
        layer, next_words = {}, []
        for b, t, cutoff in words:
            for s in range(t+1, D.bit_length()):
                # b is a rational with a power-of-two denominator.
                a = b + Q(D//3, 2**s)
                z = (b.numerator*pow(b.denominator, -1, D)+contrib[s]) % D
                gain = Q(D, 2**s)
                end = min(cutoff, gain)
                layer.setdefault(z, []).append((end, gain))
                next_words.append((a, s, end))
        for z, new in layer.items():
            old = []
            for d, earlier in levels:
                old.extend(earlier.get(z % d, ()))
            breaks = sorted({Q(1)} | {a for a, _ in old+new})
            for lo, hi in zip(breaks, breaks[1:]):
                prev = max((g for u, g in old if u >= hi), default=0)
                nxt = max((g for u, g in new if u >= hi), default=0)
                if nxt > prev:
                    total[hi/lo] = total.get(hi/lo, Q(0)) + (nxt-prev)/(2*D)
        lower = sum(w*logs(r)[0] for r,w in total.items())
        upper = sum(w*logs(r)[1] for r,w in total.items())
        tail = sum(logs(end)[1]/(2 << s) for _,s,end in next_words)
        levels.append((D, layer))
        words = next_words
        yield k, len(words), lower, upper, upper+tail


@lru_cache(None)
def best_at(k, u):
    """Alternative computation. Peel off the first inverse letter."""
    m = 3**k
    result = [Q(0)]*m
    l = 1
    while k and Q(3, 1 << l) >= u:
        g = Q(3, 1 << l)
        inverse = pow(2, -l, m)
        for z, suffix in enumerate(best_at(k-1, u/g)):
            residue = ((3*z+1)*inverse) % m
            result[residue] = max(result[residue], g*max(1, suffix))
        l += 1
    return result


def baseline_by_residue(k):
    cuts = {Q(1), Q(3, 2)}
    for j in range(1, k+1):
        y = 3**j
        u = Q(y, 1 << (y.bit_length()-1))
        if u < Q(3, 2):
            cuts.add(u)
    a = b = Q(0)
    t = sorted(cuts)
    for lo, hi in zip(t, t[1:]):
        value = sum(best_at(k, hi))/Q(2*3**k)
        near, far = logs(hi/lo)
        a += value*near
        b += value*far
    return a, b


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    bounds = survival_bounds(1025)
    assert bounds[38] < Q(122351, 10**6)
    assert bounds[71] < Q(21859, 10**6)
    print("m  upper bound on unused eligible weight (rounded for display)")
    for m in (38, 71, 128, 256, 512):
        print(m, f"{float(bounds[m]):.12g}")
    previous, running = None, {}
    upper = bounds[0]
    for y in range(1, 257):
        data, seeds = test(y)
        running = advance(running, y)
        assert running == {v: g/v for v,g in seeds.items()}
        if not y & (y+1):
            next_upper = data[2] + bounds[y.bit_length()]
            assert next_upper <= upper
            upper = next_upper
        if previous is not None:
            fresh = Q(1, y) if y % 2 else Q(0)
            assert data[2] <= previous[2] + (fresh if eligible(y) else 0)
            assert data[3] <= previous[3] + fresh**2
        previous = data
    print("Y=1..256: forward and reverse, both one-step bounds and the merger identity agree.")
    print("Y  full  short  seeds  additive squares")
    for y in (729, 2187, 6561, 19683):
        data, _ = test(y)
        print(y, *(f"{float(z):.10f}" for z in data))
    print("Y  positive V  mean M  mean V")
    for y in (80, 81, 82, 729, 2187, 6561, 19683):
        count, mean, retained = check_occupation(y)
        print(y, count, f"{float(mean):.10f}", f"{float(retained):.10f}")
    print("depth  eligible inverse words  partial lower  full upper (rounded for display)")
    for k, count, lo, hi, bound in baseline(12):
        if k == 1:
            assert lo == logs(Q(3, 2))[0]/4
        if k <= 8:
            left, right = baseline_by_residue(k)
            assert max(lo, left) <= min(hi, right)
        if k == 12:
            assert Q(14550680, 10**8) < lo <= hi < bound < Q(15297528, 10**8)
            # Optional sharper bound using Weaver 178, Theorem 1.
            refined = hi + Q(632124257924, 10**12)*(bound-hi)
            assert refined < Q(150228, 10**6)
            print("Upper bound using 178 (rounded for display)", f"{float(refined):.12f}")
        print(k, count, f"{float(lo):.12f}", f"{float(bound):.12f}")
    print("Both integral calculations agree through depth 8.")
    print("PASS")


if __name__ == "__main__":
    main()
