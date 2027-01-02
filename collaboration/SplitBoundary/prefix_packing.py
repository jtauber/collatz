"""Independent finite incidence, parity and directed-pair counts for K1-K10."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def trajectory(x, l):
    for _ in range(l):
        e = x % 2
        x = (3*x+1)//2 if e else x//2
        yield e, x


def numerator(w):
    a = 0
    for j, e in enumerate(w):
        if e:
            a = 3*a + (1 << j)
    return a


def cell(w, y=0, i=0):
    s = sum(w)
    m = 3**(i+s)
    return (3**s*y+numerator(w))*pow(2, -len(w), m) % m


def partials(w):
    # Lengths immediately before each later one and at the end.
    return tuple(j for j in range(1, len(w)) if w[j]) + (len(w),)


def kernel(w):
    # Generate competing parity words from all possible lifted integer gaps.
    l = len(w)
    s = sum(w)
    x = -numerator(w)*pow(3, -s, 2**l) % 2**l
    a = tuple(trajectory(x, l))
    assert tuple(e for e, _ in a) == w
    top = 1 << (l-s)
    for g in range(1-top, top):
        if not (g % 2 or g > 0):
            continue
        b = tuple(trajectory(x+g, l))
        if a[-1][1] != b[-1][1]:
            continue
        B = tuple(e for e, _ in b)
        if sum(B) != s:
            continue
        d = B.index(1)
        assert bool(d) == bool(g % 2)
        assert numerator(w)-numerator(B) == g*3**s
        t = 1+max(j for j in range(l) if w[j] != B[j])
        assert t == next(j for j in range(1, l+1)
                         if a[j-1][1] == b[j-1][1] and sum(w[:j]) == sum(B[:j]))
        q = sum(w[:t])
        assert all((t <= length) == (q <= h) for h, length in enumerate(partials(w), 1))
        yield g, d, q, B[d:]


def vertices(C, w, j0, y):
    for g, d, q, other in gaps[w]:
        other_y = (y+g)*pow(2, -d, mod) % mod
        if C.get(other_y, 999) <= j0+d:
            yield other, other_y, d, q


# Work coefficient by coefficient, with no truncation of competitors at an output.
size = 11
rows = defaultdict(lambda: defaultdict(set))
cost = defaultdict(dict)
gaps = {}
stats = Counter()
for l in range(size+1):
    for w in product((0, 1), repeat=l):
        s = sum(w)
        z = cell(w)
        rows[l, s][z].add(w)
        cost[s].setdefault(z, l)
        if w and w[0]:
            gaps[w] = tuple(kernel(w))
            stats["gaps"] += len(gaps[w])

for j in range(1, size+1):
    for t in range(1, j+1):
        for s in range(1, t+1):
            i = t-s
            C = cost[i]
            mod = 3**i
            survived = 0
            for z, words in rows[j, t].items():
                incidences = {}
                for full in words:
                    k = [h for h, e in enumerate(full) if e][-s]
                    w = full[k:]
                    y = cell(full[:k])
                    assert incidences.setdefault(w, y) == y
                previous = set()
                for w in sorted(incidences, key=lambda a: (len(a), numerator(a))):
                    y = incidences[w]
                    j0 = j-len(w)
                    seen = tuple(vertices(C, w, j0, y))
                    assert {(b, v) for b, v, _, _ in seen} == previous
                    assert len(seen) == len(previous)
                    V = 9999
                    for length in partials(w):
                        cuts = [C.get((y+g)*pow(2, -d, mod) % mod, 999)-C[y]-d
                                for g, d, q, b in gaps[w[:length]]]
                        val = min(cuts, default=9999)
                        assert val <= V
                        V = val
                        stats["nested cuts"] += 1
                    assert (j0-C[y] < V) == (not previous)
                    survived += int(j0-C[y] < V)
                    previous.add((w, y))
                    stats["vertices"] += 1
            assert survived == len(rows[j, t])
            stats["coefficients"] += 1
print("through length", size, sorted(stats.items()))

# Recompute the directed sum for exact levels and arbitrary subsets.
# Include a cut on all partial lengths, and varying terminal cutoffs.
p = F(3, 5)
r = 1-p
totals = Counter()
for i in range(5):
    C = cost[i]
    mod = 3**i
    pi = {y: r**c for y, c in C.items()}
    norm = sum(pi.values())
    pi = {y: u/norm for y, u in pi.items()}
    for s in range(1, 6):
        for trim in range(2):
            words = {w for w in gaps if sum(w) == s and len(w) <= 10
                     and (not trim or all(3*l <= 5*h+2 for h, l in enumerate(partials(w), 1)))}
            law = {w: p**s*r**(len(w)-s) for w in words}
            K = Counter()
            for w in words:
                for g, d, q, b in gaps[w]:
                    if b in words:
                        K[g, d] += law[w]
            for group in (set(C), {y for y in C if C[y] == i}, {y for y in C if y % 2 == 0}):
                if not group:
                    continue
                counted = Counter()
                values = {}
                directed = F()
                for y in group:
                    for w in words:
                        out = C[y]+len(w), cell(w, y, i)
                        counted[out] += 1
                        totals["incidences"] += 1
                        v = p*pi[y]*law[w]
                        assert values.setdefault(out, v) == v
                    for (g, d), prob in K.items():
                        yp = (y+g)*pow(2, -d, mod) % mod
                        if yp in group and C[yp] == C[y]+d:
                            directed += p*pi[y]*prob
                            totals["unequal" if d else "equal"] += 1
                one = p*sum(pi[y] for y in group)*sum(law.values())
                assert sum(values[o]*n for o, n in counted.items()) == one
                two = one+2*directed
                assert sum(values[o]*n*n for o, n in counted.items()) == two
                assert one**2 <= sum(values.values())*two
                totals["comparisons"] += 1
print("exact rational checks", sorted(totals.items()))
