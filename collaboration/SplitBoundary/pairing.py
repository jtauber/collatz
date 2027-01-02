"""Exact integer checks for pairing.md. No third-party libraries."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path

source = run_path(str(Path(__file__).with_name("translation_counts.py")))
word = source["word"]
tables = word["tables"]
counts = Counter()


def conditional(values, shifts):
    """Sums over Y at each anchor by a carry-free cyclic convolution."""
    size = len(values)
    wt = sum(shifts.values())
    width = ((wt*max(1, max(values))).bit_length()+7)//8
    assert 256**width > wt*max(1, max(values))

    def pack(seq):
        return int.from_bytes(b"".join(x.to_bytes(width, "little") for x in seq), "little")

    a = pack(values)
    b = pack(shifts[-u % size] for u in range(size))
    z = (a*b).to_bytes(2*width*size, "little")

    def get(i):
        return int.from_bytes(z[i*width:(i+1)*width], "little")

    result = [get(i)+get(i+size) for i in range(size)]
    assert sum(result) == wt*sum(values)
    return result


def compare(values, shifts):
    m, w = len(values), sum(shifts.values())
    top = max(values)
    masks = [source["mask"](m, (i for i, x in enumerate(values) if x == h))
             for h in range(top+1)]
    freq = [x.bit_count() for x in masks]
    both = Counter()
    for y, mul in shifts.items():
        for i, origin in enumerate(masks):
            d = source["shifted"](origin, y, m)
            for j, target in enumerate(masks):
                both[i, j] += mul * (d & target).bit_count()
    if m <= 3**6:
        assert both == Counter((x, values[(i+y) % m]) for i, x in enumerate(values)
                               for y in shifts.elements())
    assert sum(both.values()) == m*w
    counts["ordered pairs"] += m*w

    # Numerator for translated law minus independent law, denominator m*m*w.
    diff = {(i, j): m*h-w*freq[i]*freq[j] for (i, j), h in both.items()}
    for i in range(top+1):
        assert sum(diff[i, j] for j in range(top+1)) == 0
        assert sum(diff[j, i] for j in range(top+1)) == 0
    cov = {(s, t): sum(h for (i, j), h in diff.items() if i>s and j>t)
           for s, t in product(range(top), repeat=2)}
    best = (0, 0)
    for r in [1, 3, 5, 6, 9, 10]:
        for cap in range(20*top+1):
            def phi(x, y):
                return min(cap, r*max(x, y)+(20-r)*min(x, y))
            mixed = {(i, j): phi(i+1, j+1)-phi(i+1, j)-phi(i, j+1)+phi(i, j)
                     for i, j in cov}
            assert all(sum(abs(mixed[i, j]) for j in range(top)) <= 40-3*r
                       for i in range(top))
            assert all(d == mixed[j, i] for (i, j), d in mixed.items())
            err = sum(h*phi(i, j) for (i, j), h in diff.items())
            assert err == sum(d*cov[k] for k, d in mixed.items())
            counts["mixed sums"] += 1
            if r == 6 and abs(err) > abs(best[1]):
                best = (cap, err)
    return F(best[0], 10), F(best[1], 10*m*m*w)


def verify_layers(values, shifts):
    m = len(values)
    total = sum(values)
    q, d = 0, 1
    while d < m:
        q, d = q+1, d*3
        k = m//d
        assert max(sum(values[u::d]) for u in range(d))*d <= total+3*q*m
        for i in range(max(values)):
            nums = [sum(x>i for x in values[u::d]) for u in range(d)]
            bound = sum(x>i-3*q for x in values)
            assert max(nums)*d <= bound and sum(nums) == sum(x>i for x in values)
            assert d*sum(h*h for h in nums) <= sum(nums)*bound
            counts["trit projections"] += 1
    H = conditional(values, shifts)
    for u in (range(m) if m <= 729 else (0, 1, m//2, m-1)):
        assert H[u] == sum(w*values[(u+y) % m] for y, w in shifts.items())
        counts["anchor controls"] += 1
    return H


def run():
    data = {}
    print("n word_count cells mean var_H cap_at_max_abs_gap signed_gap_lambda_3/5")
    for n, costs in enumerate(tables["histograms"](11)[2:], 2):
        m = 3**(n-1)
        d = tables["thresholds"](n)[0]
        v = [max(0, costs[3*u-1]-d) for u in range(m)]
        s = 8*(n-1)//5
        shifts = Counter(word["image"](w, m) for w in word["words"](n-1, s))
        wt = sum(shifts.values())
        assert wt == comb(s-1, n-2)
        H = verify_layers(v, shifts)
        mu = F(sum(v), m)
        var = F(sum(h*h for h in H), m*wt**2)-mu**2
        print(n, wt, m, mu, var, *compare(v, shifts))
        data[n] = (v, H, wt)
    print("n ordinary_gap conditional_on_Vn_zero number_zero total")
    for n in range(2, 6):
        v, h, w = data[n]
        z, b, d = data[2*n]
        gaps = [2*h[i % len(v)]*d-x*w for i, x in enumerate(b)]
        picked = [g for i, g in enumerate(gaps) if not v[i % len(v)]]
        raw = F(sum(gaps), w*d*len(gaps))
        assert raw == 2*F(sum(v), len(v))-F(sum(z), len(z))
        print(n, raw, F(sum(picked), w*d*len(picked)), len(picked), len(gaps))
    print(sorted(counts.items()))


if __name__ == "__main__":
    run()
