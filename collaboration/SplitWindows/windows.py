"""Integer checks for one and two windows. Standard library only."""
from itertools import product, combinations
from math import comb
from fractions import Fraction


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def greedy(a, d):
    """Stop when a gap costs no more than either endpoint."""
    i, j, paid = 0, len(a)-1, 0
    while j-i+1 > d:
        r = j-i+1-d
        gap, start = min((sum(a[k:k+r]), k) for k in range(i, j-r+2))
        if gap <= min(a[i], a[j]):
            return paid+gap, list(range(i, start))+list(range(start+r, j+1))
        if a[i] <= a[j]:
            paid += a[i]
            i += 1
        else:
            paid += a[j]
            j -= 1
    return paid, list(range(i, j+1))


def components(sub):
    return sum(i == 0 or sub[i-1]+1 != s for i, s in enumerate(sub))


def check_word(a, d, lists):
    n = len(a)-1
    tot = sum(a)
    unrestricted = sum(sorted(a)[:-d])
    opt = [tot, tot, tot]
    for sub, count in lists:
        v = tot-sum(a[k] for k in sub)
        opt[count] = min(opt[count], v)
    one = opt[1]
    two = min(one, opt[2])
    paid, kept = greedy(a, d)
    require(len(kept) == d and components(kept) <= 2, 'feasibility')
    require(paid == tot-sum(a[k] for k in kept), 'loss')
    require(unrestricted <= two <= min(paid, one), 'order')
    lower = sum(min(a[j], a[j+d]) for j in range(n-d+1))
    upper = both = 0
    for i in range(n-d+1):
        for j in range(i+d, n+1):
            r = j-i+1-d
            gap = min(sum(a[k:k+r]) for k in range(i, j-r+2))
            v = min(a[i], a[j])
            upper += v
            u = min(v, gap)
            both += u
            require(u*(2**(r-1)) <= min(a[i:j+1])*r*3**(r-1),
                    'rightward bound')
    require(lower <= one <= upper and paid <= both, 'deterministic bounds')
    return (unrestricted, two, paid, one)


def words():
    count = cases = 0
    gaps = [0, 0, 0]
    for n in range(1, 8):
        lists = {d: [(sub, min(3, components(sub)))
                     for sub in combinations(range(n+1), d)] for d in range(1, n+1)}
        for w in product(range(1, 5), repeat=n):
            count += 1
            g = [1 << (4*n)]
            for e in w:
                g.append(3*g[-1] >> e)
            for d, choices in lists.items():
                values = check_word(g, d, [(s,c) for s,c in choices if c <= 2])
                gaps[0] += values[0] < values[1]
                gaps[1] += values[1] < values[2]
                gaps[2] += values[1] < values[3]
                cases += 1
    require(all(gaps), 'strict comparisons')
    print('words', count, 'word and budget pairs', cases)
    print('strict comparisons: unrestricted < two, two < rule, two < one', *gaps)


def overlap():
    # Compute E min(1,A_k) from the full exponent distribution through
    # floor(k log_2 3). Integrate the infinite tail by subtraction.
    for k in range(1, 81):
        s = (3**k).bit_length()-1
        below = sum(Fraction(comb(u-1, k-1), 2**u) for u in range(k, s+1))
        above = 1-sum(Fraction(3**k*comb(u-1, k-1), 4**u) for u in range(k, s+1))
        c = 1-Fraction(sum(comb(s,j) for j in range(k)), 2**s)
        c += Fraction(sum(comb(s,j)*3**j for j in range(k)), 4**s)
        require(c == below+above, 'overlap')
        if k in (1, 2, 5, 10, 20, 40, 80):
            print('k', k, 'overlap', format(float(c), '.12g'))


if __name__ == '__main__':
    words()
    overlap()
