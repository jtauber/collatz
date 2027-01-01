"""Finite check of the list obstruction at equal halves, exact rational tilt."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache


@cache
def cheapest(t, x):
    if t == 0:
        return 0, ()
    # A unit has a solution of total cost <=4t. Later letters cost >=1.
    assert x % 3
    best, word = 4*t+1, None
    for e in range(1, 3*t+2):
        if e+t-1 >= best:
            break
        z, rem = divmod((x << e)-1, 3)
        if rem or (t > 1 and not z % 3):
            continue
        cost, tail = cheapest(t-1, z % 3**(t-1))
        if e+cost < best:
            best, word = e+cost, (e,)+tail
    assert word and sum(word) == best
    return best, word


def units(t):
    return (x for x in range(3**t) if x % 3)


def mass(t, r):
    return sum(r**cheapest(t, x)[0] for x in units(t))


def test(n, r):
    q = 3**n
    choices = defaultdict(lambda: defaultdict(F))
    for x in units(2*n):
        cost, word = cheapest(2*n, x)
        y = x % q
        c, _ = cheapest(n, y)
        assert c <= sum(word[:n]) <= c+3*n
        choices[y][word[:n]] += r**cost
    prefix_mass = mass(n, r)
    denom = mass(2*n, r)
    assert sum(sum(row.values()) for row in choices.values()) == denom
    for y, row in choices.items():
        for w, value in row.items():
            assert value <= r**sum(w)*prefix_mass
    numer = sum(max(row.values()) for row in choices.values())
    assert numer <= prefix_mass**2 <= denom
    return numer/denom, prefix_mass**2/denom


if __name__ == '__main__':
    print('Exact rational controls at r=2/5, lexicographically first minimizer')
    print('n    cells   best singleton   upper bound')
    for n in range(1, 6):
        actual, upper = test(n, F(2, 5))
        print(f'{n}   {2*3**(2*n-1):6d}      {float(actual):.8f}    {float(upper):.8f}')

    for n in range(1, 11):
        q = 3**n
        costs = sorted(cheapest(n+1, q-1+j*q)[0]-n for j in range(3))
        assert costs == [1, 2, 4]
    print('All-ones parents through depth 10 have sorted increases 1, 2, 4.')
