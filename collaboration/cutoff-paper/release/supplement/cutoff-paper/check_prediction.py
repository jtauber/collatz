"""Finite checks for prediction.md. Run from this directory with python3 -B."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import ceil, comb, exp, gcd, inf, log, log2, pi, sqrt

if not __debug__:
    raise RuntimeError("Run without -O so validation is enabled")

alpha = log2(3)
mu = 2 - alpha
clocks = [(1, 0), (0, 1), (1, 1), (2, 1), None]


def read_clock(clock, t, j):
    return (t, j) if clock is None else clock[0]*t + clock[1]*j


def period(clock):
    return inf if clock is None else clock[0]*alpha + clock[1]


def constant(clock):
    return mu * log(2) / ((1 - 2**(-period(clock))) * sqrt(2*pi))


def check_strip():
    """Check all shifted scalar readings with exact rational width ratios."""
    count = 0
    for a in range(10):
        for b in range(10):
            if gcd(a, b) != 1:
                continue
            seen = set()
            for d in range(-80, 81):
                for e in range(-64, 65):
                    ratio = Fraction(3)**e / Fraction(2)**d
                    if 1 <= ratio < 3**a * 2**b:
                        h = a*d + b*e
                        assert h not in seen
                        seen.add(h)
                        count += 1
            assert set(range(-40, 41)) <= seen
    print("Distinct shifts checked in exact arithmetic:", count)


def check_weights():
    """Stirling main term of (5), centred prefix, truncated at 11 normal SD."""
    print("Weight sum divided by predicted limit, as a diagnostic only")
    for root in (16, 64, 256, 1024):
        result = []
        for clock in clocks:
            Q = period(clock)
            total = 0.0
            for d in range(-43*root, 43*root + 1):
                e = ceil(d/alpha)
                while True:
                    r = alpha*e - d
                    if r >= min(Q, 50):
                        break
                    total += 2**(-r) * exp(-0.5*((2*e-d)/root)**2)
                    e += 1
            total *= 2/(root*sqrt(2*pi))
            result.append(total * constant(clock) * sqrt(2*pi)/2)
        print(root, *(f"{v:.6f}" for v in result))


def check_shells():
    """Compare exact interval counts with the shell indexing used before (13)."""
    cases = 0
    for k in (6, 9, 12):
        N = 2**(k+5)
        for d in range(-4, 5):
            n = k+d
            widths = [N*3**q // 2**n for q in range(n+1)]
            for h in range(1, k):
                w = N*3**h // 2**k
                for x in (w-1, w, w+1):
                    j = h + (x > w)
                    # The ceiling at z+d, here computed by rational comparisons.
                    cutoff = Fraction(x * 2**(k+d), N*3**j)
                    lo = next(e for e in range(-10, 11) if Fraction(3)**e >= cutoff)
                    shell = sum(Fraction(comb(n, j+e), widths[j+e])
                                for e in range(max(-j, lo), n-j+1))
                    direct = sum(Fraction(comb(n, q), length)
                                 for q, length in enumerate(widths) if length >= x)
                    assert shell == direct
                    cases += 1
    print("Exact interval/shell comparisons, including jump endpoints:", cases)


def check_pullbacks():
    """Check first hits of preimages, including starts on and near cycles."""
    total = 0
    for start in range(1, 257):
        path = [start]
        for _ in range(80):
            x = path[-1]
            path.append((3*x + 1)//2 if x%2 else x//2)
        for target in ({1}, {2}, {4, 8}, set(range(11, 23)), {5, 23, 31, 47}):
            r = next((i for i, x in enumerate(path) if x in target), None)
            if r is None:
                continue
            for d in range(min(r, 10)+1):
                pre = set(target)
                for _ in range(d):
                    pre = ({2*y for y in pre} |
                           {(2*y-1)//3 for y in pre if y % 3 == 2})
                assert next(i for i, x in enumerate(path) if x in pre) == r-d
                total += 1
    print("First hits checked using explicit inverse images:", total)


def check_anchor():
    """Every visited anchor in an octave, including the two cycle sites."""
    for X in (128, 512, 2048):
        H = 12
        groups = defaultdict(set)
        cells = defaultdict(Counter)
        before = after = 0
        for start in range(X, 2*X):
            x, j = start, 0
            visits = {}
            while x not in visits:
                visits[x] = len(visits), j
                j += x % 2
                x = (3*x+1)//2 if x%2 else x//2
            y = next(z for z in visits if z <= H)
            t, g = visits[y]
            for v, pair in visits.items():
                groups[v, y, t, g].add(pair)
                cells[v][pair] += 1
                if pair[0] < t:
                    before += 1
                else:
                    after += 1
        assert max(map(len, groups.values())) <= 2
        assert 1 in cells and 2 in cells
        for v, row in cells.items():
            assert sum(a*a for a in row.values()) <= max(row.values()) * sum(row.values())
        print("Octave, anchors, visits before/after threshold, max pairs per triple:",
              X, len(cells), before, after, max(map(len, groups.values())))


def direct(n, R):
    joint = Counter()
    for x in range(1, n+1):
        y, t, j = x, 0, 0
        seen = set()
        while y > R and y not in seen:
            seen.add(y)
            j += y % 2
            y = (3*y+1)//2 if y%2 else y//2
            t += 1
        if y <= R:
            joint[y, t, j] += 1
    return joint


def propagated(n, R):
    """Propagate multiplicities. Abort rather than classify any unresolved tail."""
    current = Counter((x, 0) for x in range(1, n+1))
    joint = Counter()
    for t in range(2000):
        following = Counter()
        for (x, j), weight in current.items():
            if x <= R:
                joint[x, t, j] += weight
            elif x & 1:
                following[x + (x+1)//2, j+1] += weight
            else:
                following[x//2, j] += weight
        if not following:
            return joint
        current = following
    raise RuntimeError("Unresolved paths in propagation")


def scores(joint, clock):
    rows = defaultdict(Counter)
    blind = Counter()
    for (y, t, j), w in joint.items():
        value = read_clock(clock, t, j)
        rows[y][value] += w
        blind[value] += w
    rule = {y: max(row, key=row.get) for y, row in rows.items()}
    success = sum(max(row.values()) for row in rows.values())
    assert sum(w for (y, t, j), w in joint.items()
               if read_clock(clock, t, j) == rule[y]) == success
    assert max(blind.values()) <= success
    return success, max(blind.values())


def samples():
    print("N R   best after seeing site / best blind   scaled site scores")
    for m in (9, 12, 15, 18):
        n = 2**m
        R = 2**(m//3)
        joint = direct(n, R)
        assert joint == propagated(n, R)
        assert sum(joint.values()) == n
        counts = [scores(joint, clock) for clock in clocks]
        assert all(a >= counts[-1][0] for a, _ in counts)
        scale = sqrt(2*log2(n/R)/mu) / n
        print(n, R, *(f"{a}/{b}" for a, b in counts),
              *(f"{a*scale:.6f}" for a, _ in counts))


if __name__ == "__main__":
    print("Columns: shortcut, odd, ordinary, twice shortcut plus odd, pair")
    print("Proposed constants:", *(f"{constant(q):.9f}" for q in clocks))
    check_strip()
    check_shells()
    check_pullbacks()
    check_anchor()
    check_weights()
    samples()
