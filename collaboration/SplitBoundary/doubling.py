"""Checks for doubling.md. Exact word and cost calculations, numerical Fourier tests."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from math import pi
from cmath import exp
from pathlib import Path
from runpy import run_path

here = Path(__file__).parent
tables = run_path(str(here / "occupation.py"))
costs = tables["histograms"](10)


@lru_cache(None)
def roots(n):
    return [exp(-2j*pi*i/n) for i in range(n)]


def transform(x):
    """Normalized radix-three transform with negative sign."""
    n = len(x)
    if n == 1:
        return x
    assert n % 3 == 0
    a, b, c = (transform(x[j::3]) for j in range(3))
    r, m = roots(n), n//3
    return [(a[i % m]+r[i]*b[i % m]+r[2*i % n]*c[i % m])/3 for i in range(n)]


def words(t):
    """Independently recover each inverse word from its consecutive partial sums."""
    M, d = 3**t, 4**t
    shifts = defaultdict(list)
    checks = 0
    for cuts in combinations(range(1, 2*t), t-1):
        times = cuts+(2*t,)
        N = sum(3**i << (2*t-a) for i, a in enumerate(times))
        b = N*pow(d, -1, M) % M
        assert b % 3
        c, rem = divmod(d*b-N, M)
        assert not rem
        y = b
        for a, v in zip((0,)+cuts, times):
            y, r = divmod((y << (v-a))-1, 3)
            assert not r
        assert y == c
        for j in range(2, 7):
            q = 2**j-1
            lifted = (N*pow(d, -1, M*q) % (M*q)-b)//M
            assert -d*lifted % q == c % q
            checks += 1
        shifts[b].append(c)
    assert all(len(set(cs)) == len(cs) for cs in shifts.values())
    print(t, len(shifts), 2*M//3, sum(map(len, shifts.values())), checks)
    return shifts


def rotate(shifts):
    l, good = 5, 0
    Q = 3**l
    x = costs[l]
    for b, offsets in shifts.items():
        if len(offsets) < 2:
            continue
        r = roots(Q)
        A = [abs(sum(r[(h*c) % Q] for c in offsets)/len(offsets))**2 for h in range(Q)]
        for threshold in (9, 10, 11):
            f = [int(y % 3 and x[y] > threshold) for y in range(Q)]
            ft = transform(f)
            for j in range(5):
                g = [f[(y << j) % Q] for y in range(Q)]
                for y in range(Q):
                    if y % 3 and x[y] > threshold+j:
                        assert g[y]
                avg = sum(sum(g[(y+c) % Q] for c in offsets)**2 for y in range(Q))
                lhs = avg/(len(offsets)**2*Q)
                rhs = sum(abs(v)**2*A[(h << j) % Q] for h, v in enumerate(ft))
                assert abs(lhs-rhs) < 1e-10
                gt = transform(g)
                assert max(abs(gt[(h << j) % Q]-v) for h, v in enumerate(ft)) < 1e-10
                p = (2*sum(f)-2*sum(1 for y in range(Q) if y % 3 and x[y] > threshold+j))
                assert sum(a != b for a, b in zip(f, g)) <= p
                good += 1
    print("rotated convolutions, support inclusions and translation costs", good)


def band(l):
    Q = 3**l
    cut = tables["thresholds"](l)[0]
    for s in (1, 2, 3, 4):
        # lambda = ln(9), so even for s=1 distinct band characters
        # stay orthogonal on units.
        H = Q//(9**s)
        if not H:
            continue
        y = costs[l]
        f = [int(i % 3 and y[i] > cut+s) for i in range(Q)]
        p = sum(f)/(2*Q//3)
        if p == 0 or p == 1:
            continue
        F = [v-p if i % 3 else 0 for i, v in enumerate(f)]
        ft = transform(F)
        assert abs(sum(abs(v)**2 for v in ft)-(2/3)*p*(1-p)) < 1e-10
        D = sum(abs(ft[h])**2 for h in range(-H,H+1) if h)/(4*p*(1-p)/9)
        assert 0 <= D <= 1+1e-10
        # Explicit orthogonal projection onto the band restricted to units.
        coeffs = [0j]*Q
        for h in range(-H,H+1):
            if h:
                coeffs[h] = ft[h].conjugate()*1.5
        proj = [z.real*Q if i % 3 else 0 for i,z in enumerate(transform(coeffs))]
        err = sum((x-y)**2 for x,y in zip(F,proj))/Q
        assert abs(err-(2/3)*(1-D)*p*(1-p)) < 1e-10
        j = 3**s
        diff = sum(v != f[(i+3*j) % Q] for i,v in enumerate(f))/Q
        assert diff <= 8*err + 2*(6*pi*j/9**s)**2*(2/3)*D*p*(1-p)+1e-10
        print(l,s,H,sum(f),*(f"{v:.6f}" for v in (p,D,diff/(4*p*(1-p)/3))))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("t represented unit_cells words mixed_modulus_checks")
    for t in (4,5,6,7,8,9):
        groups = words(t)
        if t == 5:
            rotate(groups)
    print("l s largest_frequency failures p D disagreement_over_independent")
    for l in range(5,11):
        band(l)

