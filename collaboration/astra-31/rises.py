"""Exact six- and seven-run search. Python 3.10+, standard library only.

Uses the congruence in ../FiveRiseMITM.md, with six transition positions
on the left. No shift, probabilistic filter or binary input files.
"""
from array import array
from collections import Counter
from itertools import combinations
from math import comb
from sys import argv


def runs(x, r):
    total = 0
    for _ in range(r):
        a = ((x + 1) & -(x + 1)).bit_length() - 1
        total += a
        x = ((x + 1) >> a) * 3**a - 1
        x //= x & -x
    return total


def replay(x):
    """Independent step-by-step check including starts reaching 1 early."""
    odd = blocks = 0
    was_odd = False
    first = None
    counts = []
    for i in range(4097):
        if x == 1 and first is None:
            first = i
        if x % 2:
            if not was_odd:
                if blocks in (6, 7):
                    counts.append(odd)
                blocks += 1
            odd += 1
            x = (3*x + 1)//2
            was_odd = True
        else:
            x //= 2
            was_odd = False
        if first is not None and len(counts) == 2:
            return counts[0], counts[1], first
    raise AssertionError("failed escape or run count")


def right_terms(m, inv, terms):
    """All strictly increasing visible transition positions from 4 to m-1.

    A prefix shorter than terms means that the remaining positions are
    invisible modulo 2**m. Include even the empty prefix.
    """
    yield 0
    for a in range(4, m):
        v = inv[a]
        p = v << a
        yield p
        for b in range(a+1, m):
            q = p - (v << b)
            yield q
            for c in range(b+1, m):
                w = inv[c-b+a]
                u = q + (w << c)
                yield u
                for d in range(c+1, m):
                    z = u - (w << d)
                    yield z
                    if terms == 4:
                        continue
                    f = b-a+d-c
                    for e in range(d+1, m):
                        t = inv[e-f]
                        j = z + (t << e)
                        yield j
                        for g in range(e+1, m):
                            yield j - (t << g)


def search(n, k, r):
    assert r in (6, 7) and 7 <= n <= k <= 61
    m = k + r - 4
    M = 1 << m
    mask = M-1
    D = 1 << n
    inv = [pow(3, -i, M*D) for i in range(m+1)]
    hits = set()

    def check(x):
        if runs(x, r) >= k:
            hits.add(x)

    # Direct cases, at most five changes of parity inside n bits.
    for i in range(6):
        for cuts in combinations(range(1, n), i):
            total = s = last = 0
            for j, cut in enumerate(cuts):
                if j % 2 == 0:
                    s += cut-last
                    total += inv[s] << cut
                else:
                    total -= inv[s] << cut
                last = cut
            check((total-1) % D)

    # Each left side determines a short circular interval of right residues.
    # Bucket lists store every intersected interval, including wraparound.
    shift = max(0, m-min(23, n//2, m))
    bins = 1 << (m-shift)
    head = array('I', [0])*bins
    link = array('I', [0])
    index = array('I', [0])
    start = array('Q')
    low = array('Q')
    for a, b, c, d, e, g in combinations(range(1, n), 6):
        f2 = b-a+d-c
        f = f2+g-e
        L = ((inv[a] << a) - (inv[a] << b)
             + (inv[c-b+a] << c) - (inv[c-b+a] << d)
             + (inv[e-f2] << e) - (inv[e-f2] << g))
        lo = -(L >> f) & mask
        idx = len(start)
        start.append(lo)
        low.append((f << n) | (L % D))
        for h in range(lo >> shift, ((lo+(D >> f)-1) >> shift)+1):
            bucket = h & (bins-1)
            link.append(head[bucket])
            index.append(idx)
            head[bucket] = len(link)-1

    nright = matches = 0
    for q in right_terms(m, inv, 2*(r-4)):
        nright += 1
        q &= mask
        pos = head[q >> shift]
        while pos:
            idx = index[pos]
            packed = low[idx]
            f = packed >> n
            if ((q-start[idx]) & mask) < (D >> f):
                matches += 1
                check((packed+(q << f)-1) % D)
            pos = link[pos]
    assert len(start) == comb(n-1, 6)
    assert nright == sum(comb(m-4, i) for i in range(2*(r-4)+1))
    print(f"{r} runs, N={n}, K={k}: left={len(start)}, right={nright}, matches={matches}")
    return hits


def report(hits, r):
    counts = Counter()
    times = []
    for x in sorted(hits):
        six, seven, t = replay(x)
        assert (six, seven) == (runs(x, 6), runs(x, 7))
        counts[six if r == 6 else seven] += 1
        times.append(t)
    print(f"{r} runs: {len(hits)} hits, histogram={sorted(counts.items())}")
    print(f"sum starts={sum(hits)}, sum steps={sum(times)}, max steps={max(times)}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    for r in (6, 7):
        for n, k in ((11, 16), (15, 20), (17, 22)):
            assert search(n, k, r) == {x for x in range(1, 1 << n, 2) if runs(x, r) >= k}
    if "--small" not in argv:
        six = search(45, 60, 6)
        report(six, 6)
        assert len(six) == 174 and sum(six) == 2788315232120234
        if "--six" not in argv:
            seven = search(46, 60, 7)
            report(seven, 7)
            assert six == {x for x in seven if x < 2**45 and runs(x, 6) >= 60}
            print("Six-run projection matches exactly.")
    print("PASS")
