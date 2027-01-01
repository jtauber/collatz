"""Reproduce the bounds in absorption.md with integer and rational arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import comb


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def word_tables(q, n):
    """Integer counts: strictly positive prefixes and FIRST positive hit."""
    u, v = q.numerator, q.denominator
    assert u % 2 == 1 and u > 1 and q > 2
    pos = neg = [1]
    good, hit, hurdle = [1], [0], [0]
    k, left, right = 0, 1, 1
    for i in range(1, n+1):
        right *= 2
        if left <= right:
            k += 1
            left *= u
            right *= v
        assert left > right and left*v < right*u
        hurdle.append(k)
        # From nonpositive height the first positive hit has exactly k ones.
        hit.append(neg[k-1])
        pos = [0]*k + [pos[j-1]+pos[j] for j in range(k, i)] + [pos[-1]]
        neg = [neg[0]] + [neg[j-1]+neg[j] for j in range(1, k)] + [0]*(i+1-k)
        assert len(pos) == len(neg) == i+1
        good.append(sum(pos))
        assert sum(neg)+hit[-1] == 2**i - sum(hit[j] << (i-j) for j in range(1, i))
    return good, hit, hurdle


def cost_interval(q, tables, low, high):
    """Sum C_h over low..high. Use a common denominator for the dyadics."""
    good, hit, hurdle = tables
    prefix = [0]
    for j in range(high+1):
        prefix.append(prefix[-1] + (good[j] << (high-j)))
    out = F(0)
    for i in range(1, high+1):
        if not hit[i]:
            continue
        discount = 1 - 2**i/q**hurdle[i]
        assert 0 < discount < 1
        multiplier = prefix[high-i+1] - prefix[max(0, low-i)]
        out += hit[i] * discount * multiplier / (1 << (high+i))
    return out


def brute_cost(q, h):
    # Literal minimum over all nonempty prefixes, no first-hit formula.
    s = F(0)
    for word in product((0, 1), repeat=h):
        t = F(1)
        peak = F(0)
        for odd in word:
            t = t*2/(q if odd else 1)
            peak = max(peak, t)
        s += max(0, 1-peak)
    return s/2**h


def upper(x, places):
    z = -((-x.numerator * 10**places)//x.denominator)
    return f'{z//10**places}.{z%10**places:0{places}d}'


def certificate(j, q, n, claimed, *, starts=False):
    assert q <= F(63, 20) < F(1467, 1000)**3
    assert F(1259, 1000)**3 < 2
    assert F(2467, 2*1259) < F(49, 50)
    # A parity class has 16 representatives. One in each consecutive
    # triple is a multiple of three. Check the three possible omissions.
    c = max(sum(F(1, r) for r in range(16, 32) if r % 3 != t) for t in range(3))
    assert c == sum(F(1, 16+r) for r in range(16) if r % 3 != 2)
    assert c < F(494, 1000)
    tables = word_tables(q, n)
    for h in range(1, 12):
        assert cost_interval(q, tables, h, h) == brute_cost(q, h)
    partial = cost_interval(q, tables, j-4, n)
    remainder = 50*F(49, 50)**(n+1)
    m = 1 << j
    a = (3+F(1, m))/q
    assert 0 < a < 1
    budget = c*(partial + remainder)
    bound = q*budget/2 if starts else budget/(3*m*(1-a))
    assert bound < claimed
    print('J', j, 'q', q, 'last depth', n, 'C_1..C_11 agree')
    print('  class factor', c, 'partial <=', upper(partial, 12), 'tail <=', upper(remainder, 12))
    print('  budget <=', upper(budget, 12), 'root sum <=' if starts else 'gap <=',
          upper(bound, 12 if starts else 30))
    return bound


def potential(x, a, skip=4):
    p, v = F(1), F(1, x)
    for _ in range(max(0, x.bit_length()-1-skip)):
        if x % 2:
            p *= a
        x = step(x)
        v = max(v, p/x)
    return v


def finite_controls():
    # The potential inequality applies here only if the inspected window
    # stays above the chosen floor. Test it directly with a small floor.
    floor, q = 32, F(63, 20)
    a = (3+F(1, floor))/q
    checked = 0
    for x in range(floor, 4097):
        z, t, peak = x, F(1), F(0)
        for _ in range(x.bit_length()-5):
            if z < floor:
                break
            t = t*2/(q if z % 2 else 1)
            peak = max(peak, t)
            z = step(z)
        else:
            assert potential(x, a) - a**(x % 2)*potential(step(x), a) <= max(F(0), 1-peak)/x
            checked += 1
    print('local potential inequalities', checked)


def check_obstruction():
    # Exact surviving words, then seven final ones and four free steps.
    # Enumerate x itself to test the lift, the extra horizon and the cost.
    for j in (12, 14, 16):
        m = 1 << j
        ell = j-10
        residues = set()
        for x in range(m, 2*m):
            if x % 3 != 1 or x % 2 == 0:
                continue
            z, gain = step(x), F(1)
            for _ in range(ell):
                gain *= F(3 if z % 2 else 1, 2)
                z = step(z)
                if gain <= 1:
                    break
            else:
                if z % 128 != 127:
                    continue
                residues.add(x % (m//4))
                assert potential(step(x), F(1), 0) <= F(2, 3*x)
        # Count all surviving words independently.
        def survives(word):
            k = 0
            for i, bit in enumerate(word, 1):
                k += bit
                if 3**k <= 2**i:
                    return False
            return True
        assert len(residues) == sum(map(survives, product((0, 1), repeat=ell)))
        print('obstruction J', j, 'distinct forced classes', len(residues))
    for j in (38, 71):
        ell = j-10
        k = next(i for i in range(ell+1) if 3**i > 2**ell)
        b = F(comb(ell, k), 6*ell)
        print('J', j, 'unrestricted charge times M exceeds', int(b))


def returning_examples():
    for j, q in ((38, F(63, 20)), (71, F(31, 10))):
        h = 1 << j
        a = (3+F(1, h))/q
        path = [2*h-1]
        while path[-1] != 1 and len(path) < 5000:
            path.append(step(path[-1]))
        assert path[-1] == 1
        first = next(i for i, x in enumerate(path) if x < h)
        assert len(set(path)) == len(path)
        assert all(x % 2 for x in path[:8])
        assert first > max(i+x.bit_length()-1 for i, x in enumerate(path[:8]))
        for skip in (4, 0):
            v = [potential(x, a, skip) for x in path[:8]]
            assert v == [F(1, x) for x in path[:8]]
            charge = sum(v[i]-a*v[i+1] for i in range(1, 7))
            assert charge > a*v[1] > 1/(q*h)
        print('J', j, 'six internal surpluses exceed initial debit, first below H',
              first, 'steps to 1', len(path)-1)


if __name__ == '__main__':
    finite_controls()
    check_obstruction()
    returning_examples()
    certificate(38, F(63, 20), 1024, F(134, 10**14))
    certificate(71, F(31, 10), 1024, F(407, 10**25))
    certificate(38, F(3001, 1000), 1024, F(283, 10000), starts=True)
    certificate(71, F(3001, 1000), 1024, F(489, 100000), starts=True)
