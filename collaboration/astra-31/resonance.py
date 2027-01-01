"""Exact tests for resonance.md. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction
from functools import cache


def lift(nums, den):
    """Sum the complete geometric law by one period of the inverse powers."""
    q = 3*len(nums)
    period = 2*len(nums)
    scale = 4**period-1
    out = [0]*q
    for d in range(1, period+1):
        inv = pow(2, -d, q)
        w = 3*4**(period-d)
        for z, count in enumerate(nums):
            out[(3*z+1)*inv % q] += w*count
    assert sum(out) == den*scale
    for z, count in enumerate(nums):
        assert sum(out[z::len(nums)]) == count*scale
    for x, count in enumerate(out):
        addition = scale*3*nums[((2*x-1)//3) % len(nums)] if x % 3 == 2 else 0
        assert 4*count == out[2*x % q]+addition
    return out, den*scale


def profile(nums, den):
    """At phase zero, include the geometric tail above the first 2Q."""
    q = len(nums)
    total = 0
    for y in range(1, 2*q, 2):
        j = 0
        while y << j < q:
            j += 1
        total += 4**j * nums[y % q]
    return (Fraction(total, den)+Fraction(1, 2))/q


def samples(n):
    q = 3**n
    for j in range(1, q.bit_length()):
        v, r = divmod(q, 1 << j)
        if v % 2 and 3*r <= 1 << j:
            yield j, v


@cache
def ways(n, y, s):
    """Count allowed words at an endpoint residue and a fixed halving total."""
    if s < n or n == 0:
        return int(s == n == 0)
    count = 0
    for d in range(1, s-n+2):
        z, r = divmod((y << d)-1, 3)
        if r == 0:
            count += ways(n-1, z % 3**(n-1), s-d)
    return count


def crossings(depth, levels):
    forward = Counter()
    for a in range(1, 1 << levels, 2):
        y, s = a, 0
        for n in range(depth+1):
            t = 3*y+1
            d = (t & -t).bit_length()-1
            for m in range(1, levels+1):
                if (y << s) < (3**n << m) and (t << s) >= (3**(n+1) << m):
                    forward[n, m, s-m, y] += 1
            y, s = t >> d, s+d
    inverse = Counter()
    for n in range(depth+1):
        for j, v in samples(n):
            for m in range(1, levels+1):
                k = ways(n, v, j+m)
                if k:
                    inverse[n, m, j, v] = k
    assert inverse == forward
    by_level = [sum(k for (_, l, _, _), k in forward.items() if l == m)
                for m in range(1, levels+1)]
    assert all(v <= 1 << i for i, v in enumerate(by_level))
    return forward, by_level


def main():
    depth, levels = 12, 9
    counts, totals = crossings(depth, levels)
    print("Forward and inverse crossings agree through n =", depth)
    print("m=1..9 counts:", *totals)
    nums, den = [1], 1
    rest = Fraction(3, 2)
    print("n   samples (j,v)            loss          H_(n+1)(0)")
    for n in range(7):
        assert profile(nums, den) == rest
        pairs = list(samples(n))
        loss = Fraction(sum(3*4**j*nums[v] for j, v in pairs), 3**n * den)
        finite = sum(Fraction(3*k, 4**m)
                     for (date, m, _, _), k in counts.items() if date == n)
        assert 0 <= loss-finite <= Fraction(3, 2 << levels)
        rest -= loss
        nums, den = lift(nums, den)
        assert profile(nums, den) == rest
        print(f"{n}   {str(pairs):<24} {float(loss):.10f}  {float(rest):.10f}")
    print("Exact rational tests passed. Decimal columns rounded for display.")


if __name__ == "__main__":
    main()
