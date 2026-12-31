"""Reproduce FiniteCover §5 by another calculation. Python 3.9+, standard library."""
from math import comb

from finite_cover import half_tail, layers


def profiles(n, depth):
    # Compute unconditional tails from binomial coefficients. Compute the
    # restricted ones across cutoffs, with the source cap at each size.
    cap = [(2 * (1 << r) + 2) // 3 for r in range(n+1)]
    tails = []
    for r in range(n+1):
        row = [0] * (r+2)
        for a in range(r, -1, -1):
            row[a] = row[a+1] + comb(r, a)
        tails.append(row)
    restricted = [[c] + [0]*(r+1) for r, c in enumerate(cap)]
    for k in range(1, n+1):
        for r in range(k, n+1):
            restricted[r][k] = min(cap[r], sum(restricted[r-1][k-1:k+1]))

    widths = [1]
    for a in range(1, n+1):
        w = 3**a + 3**a // 2**a
        if w > 2**n:
            break
        widths.append(w)
    prev = [[1 << r for r in range(n+1)], cap]
    for _ in range(depth):
        def cost(w):
            # Either take the enclosing interval, or pay for the largest
            # contained dyadic block and solve the smaller problem exactly.
            b = (w-1).bit_length()
            if w == 1 << b:
                return prev[1][b]
            return min(prev[1][b], prev[1][b-1] + cost(w - (1 << (b-1))))

        prices = [0]
        for w in widths:
            prices.append(prices[-1] + cost(w))
        result = []
        for old, table in zip(prev, (tails, restricted)):
            values = [1]
            for r in range(1, n+1):
                best = min(2 * values[-1], old[r])
                for k, w in enumerate(widths, 1):
                    if w > 1 << r:
                        break
                    best = min(best, prices[k] + table[r][k])
                values.append(best)
            result.append(values)
        prev = result
        yield tuple(result)


def subtract_cylinders(n):
    """At each new forbidden count, subtract all earlier disjoint failures."""
    q, a = n//2, 0
    failed = []
    for i in range(1, n+1):
        # Counts below a already failed. A count can first fail at i
        # only if its parent passed the numerical test at i-1.
        while 2 * (3**a * (2**q + 2**(i-a)) - 2**i) < 2**(q+i):
            count = comb(i, a) - sum(c*comb(i-j, a-b) for j,b,c in failed)
            if count < 0:
                raise ArithmeticError((i, a, count))
            if count:
                failed.append((i, a, count))
            a += 1
    remaining = 2**n - sum(c * 2**(n-j) for j, _, c in failed)
    return min(2**n, remaining + 2**q - 1), len(failed)


if __name__ == "__main__":
    n, depth = 512, 5
    reference = list(layers(n, depth))
    for j, pair in enumerate(profiles(n, depth)):
        if pair != reference[j]:
            raise ArithmeticError(("cover", j+1))
    bound, cells = subtract_cylinders(n)
    if cells != 323 or bound != half_tail(n):
        raise ArithmeticError(("halving", cells, bound))
    print(f"Matched both profiles at all {depth} depths and sizes 0 through {n}.")
    print(f"Halving bound matched by subtraction of {cells} nonempty cells.")
    print(bound)
