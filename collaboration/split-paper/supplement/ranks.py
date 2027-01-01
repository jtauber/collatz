"""Exact checks for the split lower bound and the prefix gain experiment."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
from math import comb


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def positive(i, total):
    return 3**i > (1 << total)


def occupation(n, backward):
    """Integer masses on a common denominator for the full geometric law.

    The exponent sum is clipped only after reaching a level above every
    barrier through n. This handles the infinite alphabet without truncation.
    """
    base = 4 if backward else 2
    cap = (3**n).bit_length()
    den = base**cap
    pmf = [(base-1)*base**(cap-e) for e in range(1, cap)] + [base]
    require(sum(pmf) == den, "tail class")
    dp = {(0, 0): 1}
    totals = [[Q(1)]]
    for i in range(1, n+1):
        more = Counter()
        for (total, count), mass in dp.items():
            for e, v in enumerate(pmf, 1):
                u = min(total+e, cap)
                more[u, count+(positive(i, u) != backward)] += mass*v
        dp = more
        row = [0]*(i+1)
        for (_, k), mass in dp.items():
            row[k] += mass
        require(sum(row) == den**i, "normalisation")
        totals.append([Q(v, den**i) for v in row])
    return totals


def rank_masses(n, left, right):
    rank = [Q(0)]*(n+1)
    for k in range(n+1):
        for i, x in enumerate(left[k]):
            for j, y in enumerate(right[n-k]):
                rank[i+j] += x*y
    require(sum(rank) == n+1, "tilted law")
    return rank


def paths(n):
    """Test the rearrangement and two-sided rank decomposition by enumeration.

    Restrict every letter to 1..4, retaining its original unnormalised mass.
    """
    image, raw, biased = set(), [0]*(n+1), [0]*(n+1)
    for w in product(range(1, 5), repeat=n):
        s, pos, neg = 0, [], []
        gains = [1 << (4*n)]
        for i, e in enumerate(w, 1):
            s += e
            (pos if positive(i, s) else neg).append(e)
            gains.append(3**i << (4*n-s))
        perm = tuple(pos[::-1]+neg)
        image.add(perm)
        t = 0
        for i, e in enumerate(perm, 1):
            t += e
            require((3**i << (4*n-t)) <= (3**len(pos) << (4*n-sum(pos))),
                    "maximum after rearrangement")
        require((3**len(pos) << (4*n-sum(pos))) >= gains[0], "initial point")
        for idx, value in enumerate(sorted(gains, reverse=True)):
            raw[idx] += value << (4*n-s)
        # Reversed prefix and unchanged suffix are summed independently
        # of the preceding sort, with weights 3/4^e and 1/2^e.
        for k in range(n+1):
            past = sum(not positive(j, sum(w[:j])) for j in range(1, k+1))
            future = sum(positive(j-k, sum(w[k:j])) for j in range(k+1, n+1))
            biased[past+future] += 3**k << (8*n-s-sum(w[:k]))
    require(len(image) == 4**n and raw == biased, "word enumeration")
    return len(image)


def floor_checks():
    # Directly group exponents by multiplicative order, independently of
    # the cyclic recurrence. Also exclude the heaviest single first letter.
    f = [Q(1)]
    smallest = []
    for m in range(1, 6):
        size = 3**m
        period = 2*size//3
        out, top = [Q(0)]*size, [Q(0)]*size
        for e in range(1, period+1):
            factor = Q(3, 1 << e)
            inv = pow(2, -e, size)
            for x, val in enumerate(f):
                y = (3*x+1)*inv % size
                out[y] += factor*val/(1-Q(1, 1 << period))
                top[y] = max(top[y], factor*val)
        require(sum(out) == size, "integral")
        minimum = min(out[y]-top[y] for y in range(size) if y % 3)
        require(minimum > 0, "disagreement")
        smallest.append(minimum)
        f = out
    print("minimum alternative mass, m=1..5", *(f"{float(x):.9f}" for x in smallest))


def main():
    floor_checks()
    print("finite alphabet words", sum(paths(n) for n in range(1, 8)))
    left, right = occupation(20, True), occupation(20, False)
    checks = 0
    print("n d   exact-law risk (decimal)   persistence")
    for n in range(1, 21):
        row = rank_masses(n, left, right)
        for d in range(1, n+1):
            threshold = (3**d).bit_length()-1
            floor = Q(comb(threshold-1, d-1), d*2**threshold)
            persistence = right[d][d]
            risk = sum(row[d:])/(n+1)
            require(risk >= Q(n-d+1, n+1)*persistence >= Q(n-d+1, n+1)*floor,
                    ("lower bound", n, d))
            checks += 1
            if n in (5, 10, 20) and d in (n//2, n):
                print(f"{n:2d} {d:2d} {float(risk):.12f} {float(persistence):.12f}")
    with localcontext() as ctx:
        ctx.prec = 52
        k = D(3).ln()/D(2).ln()
        h = k*k.ln()-(k-1)*(k-1).ln()
        print(f"rho = {h.exp()/3:.18f}; bits coefficient = {D(2).ln()/(D(3).ln()-h):.15f}")
    print("PASS:", checks, "depth and list pairs")


if __name__ == "__main__":
    main()
