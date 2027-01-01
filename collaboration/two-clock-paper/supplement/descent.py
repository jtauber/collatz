"""Exact finite controls for the descent argument. Use python3 -I -B descent.py.

No randomness, network, floating-point logarithms or imports of project code.
These tests do not check asymptotic error bounds.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations


def step(x):
    y = 3*x+1
    e = (y & -y).bit_length()-1
    return y >> e, e


def endpoints():
    # A translated interval too. Invert (4) at each total, including the real
    # displacement, and compare the entire labelled measure to forward orbits.
    total = cells = 0
    for low, high in [(8192, 16384), (114031, 118991)]:
        for h in range(3):
            for t in (2, 3, 4):
                limit = 3*t
                q = 3**h
                m = q*3**t
                forward = Counter()
                for x in range(low+1+(low % 2), high+1, 2):
                    y, u = x, 0
                    for _ in range(t):
                        y, e = step(y)
                        u += e
                    if u <= limit:
                        forward[x % q, u, y] += 1
                backward = Counter()
                for u in range(t, limit+1):
                    for dates in combinations(range(1, u), t-1):
                        c = sum((3**(t-j-1)) << s for j, s in enumerate((0, *dates)))
                        a = (low*3**t+c) >> u
                        b = (high*3**t+c) >> u
                        for r in range(q):
                            z = (r*3**t+c)*pow(2, -u, m) % m
                            if not z % 2:
                                z += m
                            for y in range(a+1+(z-a-1) % (2*m), b+1, 2*m):
                                backward[r, u, y] += 1
                assert forward == backward
                total += forward.total()
                cells += len(forward)
    print('endpoint and total, retained starts / nonempty cells', total, cells)


def projection():
    # For each u compare integer numerators of masses (denominator 2^u).
    # Lift by counting every input class over a complete ternary fibre.
    trials = biased = 0
    for t in (2, 3, 4, 5):
        h = 2
        q = 3**h
        fine = 3**(t+h)
        for u in range(t, 3*t+1):
            joint = Counter()
            prefix = Counter()
            for cuts in combinations(range(1, u), t-1):
                offsets = [3**i * pow(2, -e, fine) for i, e in enumerate((*cuts, u))]
                beta = sum(offsets) % fine
                joint[beta] += 1
                for b in (1, t-1, t):
                    assert sum(offsets[:b]) % 3**b == beta % 3**b
                prefix[sum(offsets[:t-1]) % 3**(t-1)] += 1
            base = 3**t * pow(2, -u, fine)
            lifted = Counter()
            for z, count in joint.items():
                for a in range(q):
                    lifted[(z+base*a) % fine] += count
            at_t = Counter()
            for z, count in joint.items():
                at_t[z % 3**t] += count
            assert all(lifted[z] == at_t[z % 3**t] for z in range(fine))
            # Direct projection and projection in two stages agree. In either
            # case the retained low digits need not be distributed uniformly.
            two_stage = Counter()
            for z, count in lifted.items():
                two_stage[z % 3**(t-1)] += count
            assert two_stage == Counter({z: q*c for z, c in prefix.items()})
            for a in range(q):
                direct = Counter()
                for z, count in joint.items():
                    direct[(z+base*a) % 3**(t-1)] += count
                assert direct == prefix
                trials += 1
            biased += len(prefix) < 3**(t-1)
    print('fixed-total projections / slices omitting some low residues', trials, biased)


def prefixes():
    count = 0
    for a in range(9):
        for h in range(4):
            step_x = 2**a * 3**h
            for x in range(1, step_x+1):
                y, z, k = x, x+step_x, 0
                for _ in range(a):
                    assert y % 2 == z % 2
                    k += y % 2
                    y, z = [v//2 if v % 2 == 0 else (3*v+1)//2 for v in (y, z)]
                assert z-y == 3**(h+k)
                count += 1
    print('binary-prefix progression images', count)


def terminal():
    labels = checks = offsets = 0
    lag = {}
    for x in range(1, 8192, 2):
        y, s, correction = x, 0, Fraction(1)
        route = {}
        while y not in route and len(route) < 512:
            route[y] = s
            if y == 1:
                break
            correction *= Fraction(3*y+1, 3*y)
            y, e = step(y)
            s += e
        assert y == 1
        # Exponentiate twice the centred-height identity to remove logarithms.
        # 2^(2 log2(y/x) + mu*s) = 3^(-(s-2j)) * correction^2.
        j = len(route)-1
        assert y*y * 4**s == x*x * 9**j * correction**2
        labels += 1
        for H in (1, 7, 27, 55, 127):
            b = next(v for v in route if v <= H)
            from_b = {v: t-route[b] for v, t in route.items() if t >= route[b]}
            for a in (1, 3, 5, 7, 17, 27, 41, 55, 127):
                if a > H:
                    continue
                assert (a in route) == (a in from_b)
                if a in route:
                    dt = route[a]-s
                    assert dt == from_b[a]-from_b[1]
                    assert lag.setdefault((b, a), dt) == dt
                    offsets += 1
                checks += 1
    print('paths / target events / finite lags', labels, checks, offsets)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    endpoints()
    projection()
    prefixes()
    terminal()
    print('PASS')
