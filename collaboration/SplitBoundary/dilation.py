"""Finite checks for dilation.md. Run python3 -IB dilation.py."""
from collections import Counter
from fractions import Fraction as F
from itertools import product, accumulate
from math import isqrt, log
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

binary = run_path(str(Path(__file__).with_name("binary.py")))
cost = binary["tables"]["histograms"](10)
ell, c = (1, 2, 4), (0, 1, 5)
B = [None] + [[a[3*u-1] for u in range(len(a)//3)] for a in cost[1:]]
assert B[1] == [1]


def samples(m, fair):
    M = 3**m
    if fair:
        times = (tuple(accumulate(w)) for w in product((1, 2), repeat=m))
    else:
        times = binary["words"](m, 8*m//5)
    for w in times:
        yield w[0], binary["image"](w, M)


def branches(n):
    M = 3**(n-1)
    tab = [None]*M
    for i in range(3):
        for x in range(M//3):
            u = (3*x+c[i])*pow(2, -ell[i], M) % M
            assert tab[u] is None
            tab[u] = i, x
    assert all(tab)
    return tab


def force(n, k):
    old = B[n-k]
    for j in range(n-k+1, n+1):
        old = [old[x]+ell[i] for i, x in branches(j)]
        assert all(a <= b for a, b in zip(B[j], old))
    return old


def lifts():
    # Bound (7) for every prefix, including the forced variant in §4.
    labels = checks = 0
    for n in range(2, 11):
        M = 3**(n-1)
        for k in range(min(n, 4)):
            tab = force(n, k)
            labels += len(tab)
            for s in range(min(B[n]), max(B[n])+1):
                mask = [int(a >= s) for a in tab]
                for q in range(n):
                    h = 3**q
                    sizes = [sum(mask[b::h]) for b in range(h)]
                    assert h*max(sizes) <= sum(a >= s-3*max(q, k) for a in B[n])
                    checks += h
    print("forced and ordinary cells, prefix caps", labels, checks)


def recursion():
    checked = nonunit = 0
    for m in range(1, 5):
        M, link = 3**m, branches(m+1)
        for fair in (False, True):
            for e, Y in samples(m, fair):
                yp = (((Y << e)-1)//3) % (M//3)
                assert ((Y << e)-1) % 3 == 0
                for _, D in samples(m, True):
                    for A, b, L in ((1, 0, 1), (-2, 4, -1)):
                        for u, (i, x) in enumerate(link):
                            v = (A*u+b+L*D*Y) % M
                            j, y = link[v]
                            d = A*pow(2, ell[j]-ell[i], M)
                            l = L*D*pow(2, ell[j]-e, M)
                            r = d*c[i]+b*(1 << ell[j])+l-c[j]
                            assert r % 3 == 0
                            assert (d*x+r//3+l*yp-y) % (M//3) == 0
                            # On the original ternary unit, try letter 1 first.
                            assert ((((3*v-1)*2-1)//3) % 3 == 0) == (j == 2)
                            nonunit += j == 2
                            checked += 1
    print("paired residuals, initial nonunit remainders", checked, nonunit)


def joint(mask, shifts):
    # Ordinary integer convolution, then fold exactly once.
    M, T = len(mask), sum(shifts)
    width = max(1, (T.bit_length()+7)//8)

    def pack(a):
        return int.from_bytes(b"".join(v.to_bytes(width, "little") for v in a), "little")

    conv = (pack(mask)*pack(shifts)).to_bytes(2*M*width, "little")
    val = sum(int.from_bytes(conv[i*width:(i+1)*width], "little")
              for i in range(2*M) if mask[i % M])
    if M <= 243:
        assert val == sum(t*mask[(u+h) % M] for u in range(M) if mask[u]
                          for h, t in enumerate(shifts))
    return F(val, M*T)


def spectral_bound(mask, multipliers):
    M = len(mask)
    last = F(sum(mask), M)**2
    acc = F(0)
    for q, mult in enumerate(multipliers, 1):
        h = 3**q
        sq = F(h*sum(sum(mask[i::h])**2 for i in range(h)), M*M)
        acc += mult*(sq-last)
        last = sq
    assert last == F(sum(mask), M)
    return acc


def ceilings(m, D, Y):
    result = []
    for q in range(1, m+1):
        h = 3**q
        nd, ny = (Counter(v % h for v in seq) for seq in (D, Y))
        assert len(nd) == 2**q and max(nd.values())*2**q == len(D)
        sq = F(sum(b*b for b in ny.values()), len(Y)**2)
        # Compare with the exact maximum density ratio at the given length.
        par = F(73, 121)
        if D == Y:
            assert sq == F(1, 2**q)
        else:
            count = Counter(w[:q] for w in binary["words"](m, 8*m//5))
            cap = max(F(a, len(Y))/(F(5, 8)**q * F(3, 8)**(w[-1]-q))
                      for w, a in count.items())
            assert sq <= cap**2 * par**q
        # The constant Fourier coefficient never enters a primitive layer.
        # Remove it, then use an upper rational square root to 12 places.
        v = (h*sq-1)/2**q
        upper = F(1+isqrt(int(v*10**24)), 10**12)
        assert v <= upper**2
        result.append(min(upper, F(1)))
    return result


def pairs():
    checked = strict = both = 0
    print("n shift sample_level rate p joint/p^2 forced1/p^2 forced2/p^2 single/p^2")
    for n in range(3, 11):
        m, M = n-1, 3**(n-1)
        D = [d for _, d in samples(m, True)]
        tables = [force(n, k) for k in range(3)]
        for fair in (False, True):
            Y = [y for _, y in samples(m, fair)]
            shifts = [0]*M
            single = [0]*M
            for y in Y:
                single[y] += 1
                for d in D:
                    shifts[y*d % M] += 1
            assert sum(shifts) == len(Y)*len(D)
            multipliers = ceilings(m, D, Y)
            for s in range(min(B[n]), max(B[n])+1):
                masks = [[int(a >= s) for a in tab] for tab in tables]
                p = F(sum(masks[0]), M)
                values = [joint(mask, shifts) for mask in masks]
                assert values == sorted(values)
                strict += values[0] < values[1]
                lost = [y-x for x, y in zip(masks[0], masks[1])]
                assert all(x in (0, 1) for x in lost)
                joint_lost = joint(lost, shifts)
                assert 0 <= joint_lost <= values[1]-values[0]
                both += joint_lost > 0
                for val, mask in list(zip(values, masks))+[(joint_lost, lost)]:
                    assert abs(val-F(sum(mask), M)**2) <= spectral_bound(mask, multipliers)
                    checked += 1
                if s == binary["budgets"][n]+1:
                    t = max(log(sum(x >= r for x in B[n])/sum(masks[0]))/(s-r)
                            for r in range(min(B[n]), s))
                    print(n, "fair" if fair else "8/5", s, f"{t:.5f}", f"{float(p):.6f}",
                          *(f"{float(v/p**2):.6f}" for v in values+[joint(masks[0], single)]))
    print("joint spectral checks, strict first-branch losses, simultaneous losses", checked, strict, both)


def mixed():
    # Exact finite version of (18). C_P^P is the sum over ALL nonconstant
    # characters. Obtain it by Parseval after successive integer convolutions.
    tests = records = 0
    for n in range(3, 8):
        m, M = n-1, 3**(n-1)
        vals = B[n]
        distribution = Counter(y for _, y in samples(m, False))
        total = sum(distribution.values())
        lo, hi = min(vals), max(vals)
        tails = {s: F(sum(a >= s for a in vals), M) for s in range(lo, hi+1)}
        for end in range(lo+1, hi+1):
            # Minimise -log(tails[s])/(s-lo) by rational comparisons.
            s = lo+1
            for y in range(s+1, end+1):
                if tails[y]**(s-lo) > tails[s]**(y-lo):
                    s = y
            assert all(tails[y]**(s-lo) <= tails[s]**(y-lo) for y in range(lo+1, s+1))
            records += 1
        counts = Counter()
        for u, a in enumerate(vals):
            for y, mass in distribution.items():
                counts[a, vals[(u+y) % M]] += mass
        assert sum(counts.values()) == M*total
        for P in (2, 4, 8):
            coef = F(M*sum(z*z for z in distribution.values()), total**P)-1
            assert coef >= 0
            for s, prob in tails.items():
                for h, other in tails.items():
                    val = F(sum(v for (i, j), v in counts.items() if i >= s and j >= h), M*total)
                    assert (val-prob*other)**(2*P) <= coef**2 * (prob*other)**(P+1)
                    tests += 1
            if P < 8:
                out = Counter()
                for x, u in distribution.items():
                    for y, v in distribution.items():
                        out[(x+y) % M] += u*v
                distribution = out
    print("mixed threshold inequalities, finite slope minima", tests, records)


def retention():
    print("n z cheap return_given_cheap mark_from_n-1 joint_marks/mark^2")
    for n in range(4, 11):
        M = 3**(n-1)
        shifts = [0]*M
        for e, y in samples(n-1, False):
            shifts[y] += 1
        for z in (0, -3, -5):
            cheap = [int(x <= binary["budgets"][n]+z) for x in B[n]]
            p = F(sum(cheap), M)
            j = joint(cheap, shifts)
            assert max(0, 2*p-1) <= j <= p
            mark = [int(B[n-1][x] <= binary["budgets"][n-1]+z) for i, x in branches(n)]
            a = F(sum(mark), M)
            assert all(F(sum(mark[b::3]), M//3) == a for b in range(3))
            assert all(not bit or x <= binary["budgets"][n]+z+4 for bit, x in zip(mark, B[n]))
            v = joint(mark, shifts)
            print(n, z, f"{float(p):.6f}", f"{float(j/p):.6f}" if p else "-",
                  f"{float(a):.6f}", f"{float(v/a**2):.6f}" if a else "-")


if __name__ == "__main__":
    lifts()
    recursion()
    pairs()
    mixed()
    retention()
