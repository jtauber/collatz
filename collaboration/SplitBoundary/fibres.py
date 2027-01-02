"""Exact controls for equal-total prefix comparisons, using only integers."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
tables = run_path(str(Path(__file__).with_name("occupation.py")))
check = Counter()


def grow(x, b, d0=0, S=0, D=0, letters=()):
    if b == 0:
        yield (S, d0), D, letters
        return
    assert x % 3 == 2
    branches = []
    for e in (1, 3, 5):
        rem = (2**e*x-1)//3
        if rem % 3:
            d = int(rem % 3 == 1)
            branches.append((e, d, rem << d))
    assert [(e+d) for e, d, y in branches] in ([1, 6], [2, 3], [4, 5])
    for e, d, y in branches:
        yield from grow(y, b-1, d, S+e+d, (D << (e+d)) + (2**d)*3**len(letters),
                        letters+(e+d0,))


def groups(b):
    costs = Counter()
    for x in range(2, 3**(b+1), 3):
        data = defaultdict(list)
        for (S, d), D, letters in grow(x, b):
            total = D0 = 0
            for i, e in enumerate(letters):
                total += e
                D0 = (D0 << e) + 3**i
            assert total+d == S and (D0 << d) == D
            assert 0 < D and D*2**b < 2**S*3**b
            assert ((x << S)-D) % (3**(b+1)) == 2*3**b
            data[S, d].append(D)
            costs[S] += 1
            check["paths"] += 1
        for (S, d), ds in data.items():
            assert len(set(ds)) == len(ds)
            shifts = [(ds[0]-D)//(3**(b+1)) for D in ds]
            assert max(shifts)-min(shifts) < 2**(5*b)
            check["groups"] += 1
            yield x, S, ds, tuple(sorted(j-min(shifts) for j in shifts))
    row = Counter({0: 1})
    for i in range(b):
        nxt = Counter()
        for S, a in row.items():
            for e in range(1, 7):
                nxt[S+e] += a
        row = nxt
    assert costs == row


def test(b, hist):
    rows = list(groups(b))
    N = 6**b
    sizes = Counter()
    for x, S, ds, shifts in rows:
        sizes[len(ds)] += len(ds)
    print("b", b, "groups", len(rows), "paths", N,
          "nontrivial mass", F(N-sizes[1], N), "max size", max(sizes))
    for l in (2, 4, 6, 8, 10):
        n = b+l
        if n > 11:
            continue
        Q = 3**(l-1)
        V = [hist[l][3*u-1]-tables["thresholds"](l)[0] for u in range(Q)]
        B = hist[n]
        centre = tables["thresholds"](n)[0]
        delta = centre-tables["thresholds"](l)[0]
        for cap in (1, 8):
            v = [max(0, min(cap, a)) for a in V]
            dist = Counter()
            charge = 0
            for x, S, ds, shifts in rows:
                dist[shifts] += len(ds)
                charge += len(ds)*max(0, S-delta)
                if n <= 8:
                    for X in range(x, 3**n, 3**(b+1)):
                        costs = [hist[l][(((X << S)-D)//(3**b)) % (3**l)] for D in ds]
                        assert B[X] <= S+min(costs)
                        check["lift bounds"] += 1
            gain = sum(mult*sum(v[u]-min(v[(u+h) % Q] for h in hs) for u in range(Q))
                       for hs, mult in dist.items())
            lhs = F(sum(min(cap, max(0, a-centre)) for a in B[2::3]), Q*3**b)
            rhs = F(sum(v), Q)+F(charge, N)-F(gain, N*Q)
            assert 0 <= gain and lhs <= rhs
            check["mean bounds"] += 1
            if cap == 8:
                print("  l", l, "gain", F(gain, N*Q), "charge", F(charge, N),
                      "slack", rhs-lhs)


if __name__ == "__main__":
    hist = tables["histograms"](11)
    for b in range(1, 7):
        test(b, hist)
    print("checked", sorted(check.items()))


def cheapest(z, j):
    """Minimum at length j with smallest admissible tie at each step."""
    total, letters = 0, []
    for h in range(j, 0, -1):
        need = hist[h][z % 3**h]
        for e in range(3-z % 3, need+1, 2):
            r = ((z << e)-1)//3
            if e+hist[h-1][r % 3**(h-1)] == need:
                letters.append(e)
                total += e
                z = r
                break
        else:
            raise AssertionError
    return letters, z


def sampled_blocks(j, b):
    """Check all starting cylinders and both adjustments for small j,b."""
    W = max(hist[j][2::3])
    biggest, smallest, lifts = 0, 2**b, 0
    for x in range(2, 3**(j*b+1), 3):
        live = [(x, [], 0)]
        for _ in range(b):
            nxt = []
            for z, w, S in live:
                letters, r = cheapest(z, j)
                cost = sum(letters)
                assert cost <= W
                p = (2-r) % 3
                for correction in (2*p, 2*p+6):
                    y = r*(2**correction)+(2**correction-1)//3
                    assert y % 3 == 2
                    new = w + letters[:-1] + [letters[-1]+correction]
                    nxt.append((y, new, S+cost+correction))
            live = nxt
        sets = defaultdict(set)
        for y, letters, S in live:
            assert len(letters) == j*b and S == sum(letters) <= (W+10)*b
            D = sum(3**i << sum(letters[i+1:]) for i in range(len(letters)))
            assert (x << S)-D == y*3**(j*b)
            assert y not in sets[S]
            sets[S].add(y)
            lifts += 1
        size = max(map(len, sets.values()))
        assert size*(b*(W+10)+1) >= 2**b
        biggest, smallest = max(biggest, size), min(smallest, size)
    print("blocks", j, b, "W", W, "paths", lifts, "largest fibre range", smallest, biggest)


if __name__ == "__main__":
    for j, b in ((1, 6), (2, 3), (3, 2)):
        sampled_blocks(j, b)
