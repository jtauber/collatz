"""Exact joint cost counts for the two translation experiments in Q5."""
from collections import Counter
from fractions import Fraction as F
from math import comb
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
word = run_path(str(Path(__file__).with_name("binary.py")))
tables = word["tables"]


def mask(size, support):
    data = bytearray((size+7)//8)
    for i in support:
        data[i//8] |= 1 << (i % 8)
    return int.from_bytes(data, "little")


def shifted(a, j, m):
    j %= m
    return ((a << j) & ((1 << m)-1)) | (a >> (m-j))


def disagreements(a, j, m):
    return (a ^ shifted(a, j, m)).bit_count()


def ratios(*values):
    return " ".join(("-" if x is None else f"{float(x):.6f}") for x in values)


def examine(n, costs):
    Q = len(costs)
    M = Q//3
    d = tables["thresholds"](n)[0]
    B = [costs[3*u-1] for u in range(M)]
    inv = pow(2, -1, Q)
    assert all(costs[((3*u-1)*inv) % Q] == x+1 for u, x in enumerate(B))
    m = n-1
    t = 8*m//5
    shifts = Counter(word["image"](w, M) for w in word["words"](m, t))
    W = sum(shifts.values())
    assert W == comb(t-1, m-1) and all(j % 3 for j in shifts)
    levels = sorted(set(B))
    masks = {a: mask(M, (u for u,b in enumerate(B) if b == a)) for a in levels}
    # u+Y=v. Touches the nonunit residual when the first exponent 1
    # would send 3v-1 to 2v-1 divisible by three.
    fail = mask(M, range(2, M, 3))
    assert all((2*u-1) % 3 == 0 for u in range(2, M, 3))
    A = Counter()
    for delta, mult in shifts.items():
        for a, src in masks.items():
            dest = shifted(src, delta, M)
            for b, dst in masks.items():
                A[a,b] += mult*(dest & dst).bit_count()
    if n <= 7:
        direct = Counter()
        for delta, mult in shifts.items():
            for u, x in enumerate(B):
                direct[x, B[(u+delta) % M]] += mult
        assert A == direct
    total = M*W
    assert sum(A.values()) == total
    for a, src in masks.items():
        assert sum(A[a,b] for b in levels) == W*src.bit_count()
        assert sum(A[b,a] for b in levels) == W*src.bit_count()
    cheap = sum(A[a,b] for a,b in A if a <= d)
    stay = sum(A[a,b] for a,b in A if a <= d and b <= d)
    jumps = [F(sum(v for (a,b),v in A.items() if b-a >= i), total) for i in (2,3,4)]
    print("word", n, d, W, len(shifts), total, ratios(F(cheap,total), F(stay,cheap), *jumps))
    for s in range(1, max(B)-d+1):
        k = d+s
        lo = sum(bits for a,bits in masks.items() if a >= k)
        hi = sum(bits for a,bits in masks.items() if a > k)
        full = mask(Q, (x for x,c in enumerate(costs) if x%3 and c > k))
        assert lo.bit_count()+hi.bit_count() == full.bit_count()
        p = F(full.bit_count(), 2*M)
        ratios_j = []
        for j in range(1,3**s+1):
            # x=3u-1 or x=(3u-1)/2. Translation by 3j shifts u by j or 2j.
            exact = disagreements(hi,j,M)+disagreements(lo,2*j,M)
            assert exact == disagreements(full,3*j,Q)
            ratios_j.append(F(exact,Q)/(4*p*(1-p)/3))
        print("local",n,s,len(ratios_j),ratios(p,min(ratios_j),max(ratios_j)))
        mass = hi.bit_count()
        if n*n*mass < M:
            continue
        # Conditional product prediction with the first trit of the shift retained.
        sizes = [sum(b > k for b in B[i::3]) for i in range(3)]
        assert sum(sizes) == mass
        predicted = F(3*(mass*mass-sum(x*x for x in sizes)),2*M*mass)
        assert predicted == F(3*sum(sizes[i]*sizes[(i+1)%3] for i in range(3)),M*mass)
        num = den = 0
        for delta, mult in shifts.items():
            dest = shifted(hi,delta,M)
            num += mult*(dest & fail & hi).bit_count()
            den += mult*(dest & fail).bit_count()
        same = sum(c for (a,b),c in A.items() if a>k and b>k)
        relax = sum(c for (a,b),c in A.items() if a>k and b>=k)
        orig = mass*W
        assert 0 <= num <= den <= orig and num <= same <= relax <= orig and same-num <= orig-den
        print("high",n,s,*sizes,ratios(F(mass,M),predicted,F(same,orig),F(relax,orig),
                                     F(den,orig),F(num,den) if den else None,
                                     F(same-num,orig-den) if orig > den else None))


if __name__ == "__main__":
    print("word n floor_d words distinct_shifts pairs cheap stay jump2 jump3 jump4")
    print("local n s shifts p_units min_ratio max_ratio")
    print("high n s cells0 cells1 cells2 p_B trit_prediction stay stay_relaxed nonunit stay_nonunit stay_unit")
    for n, costs in enumerate(tables["histograms"](11)[6:], 6):
        examine(n, costs)
