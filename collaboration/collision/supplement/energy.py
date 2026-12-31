"""Two exact decompositions of all finite densities and an alphabet-period audit."""
from fractions import Fraction as Q
from collections import defaultdict

N = 7


def check(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


# The infinite geometric first-letter sum satisfies a cyclic difference equation
# b(y/2) = b(y)/2 + 3 a((y-1)/3)/2 on y = 1 mod 3, with zero source elsewhere.
def advance(a):
    m = 3*len(a)
    out = [Q(0)]*m
    y, u = 1, Q(0)
    period = 2*len(a)
    for lap in range(2):
        for _ in range(period):
            u = (u + (3*a[y//3] if y % 3 == 1 else 0))/2
            y = (y+m*(y % 2))//2
            out[y] = u
        check(y == 1, 'cycle')
        if lap == 0:
            u /= 1-Q(1, 2**period)
    check(sum(out) == m, 'mass')
    check(all(sum(out[y::len(a)]) == 3*v for y, v in enumerate(a)), 'projection')
    return out


# Forward tree. Stop the second walk at its first crossing of 1, but visit
# every record of the first walk. Pruning uses the best possible continuation.
def prefixes(first):
    levels = defaultdict(list)

    def visit(k, gain, offset, maximum, initial):
        if k and gain > maximum:
            levels[k].append((gain, offset, initial))
            if first:
                return
        maximum = max(maximum, gain)
        if k == N:
            return
        g, e = 3*gain/2, 1
        while g*Q(3, 2)**(N-k-1) > maximum:
            visit(k+1, g, offset+g/3, maximum, initial or e)
            g /= 2
            e += 1

    visit(0, Q(1), Q(0), Q(1), 0)
    return levels


def expand(rows, densities, n, mark=None):
    m = 3**n
    result = [Q(0)]*m
    for i in range(1, n+1):
        for g, b, first in rows[i]:
            if mark is not None and mark != first:
                continue
            for x, val in enumerate(densities[n-i]):
                z = b+g*x
                y = z.numerator*pow(z.denominator, -1, m) % m
                result[y] += g*val
    return result


# Independent summation of the infinite alphabet by residues of the exponent.
# Equal letter classes do not imply equal letters. Sum squares before folding.
def branches(a, b):
    p, m = 2*len(a), len(b)
    offdiag = Q(0)
    wrong = Q(0)
    for y in range(m):
        total = diagonal = grouped = Q(0)
        z = y
        for e in range(1, p+1):
            z = (2*z) % m
            if z % 3 == 1:
                term = 3*a[z//3]*2**(p-e)
                total += term
                diagonal += term**2
                grouped += (term/(2**p-1))**2
        check(total/(2**p-1) == b[y], 'alphabet', y)
        diagonal /= 4**p-1
        check(0 <= diagonal <= b[y]**2, 'negative interaction')
        offdiag += b[y]**2-diagonal
        wrong += b[y]**2-grouped
    check(wrong < offdiag, 'same residue class was counted as same letter')
    return offdiag/m


def main():
    record, hit = prefixes(False), prefixes(True)
    rho, cap = [[Q(1)]], [[Q(1)]]
    E, split = [Q(1)], [Q(1)]
    monotone = {p:Q(1) for p in (3, 4, 5)}
    print('depth  cap_mass  energy  increment')
    for n in range(1, N+1):
        m = 3**n
        prev = rho[-1]
        b = advance(prev)
        rho.append(b)
        above = expand(hit, rho, n)
        f = [x-y for x, y in zip(b, above)]
        check(min(f) >= 0, 'cap')
        cap.append(f)
        check(expand(record, cap, n) == above, 'maximum decomposition', n)
        # Hold the first letter fixed even for the record at time zero.
        # Beyond the last possible initial letter the whole branch is capped.
        max_first = max(first for k in range(1, n+1) for _, _, first in record[k])
        for e in range(1, max_first+2):
            removed = expand(hit, rho, n, e)
            check(removed == expand(record, cap, n, e), 'marked', n, e)
            for y, high in enumerate(removed):
                z = y*2**e % m
                full = 3*prev[z//3]/2**e if z%3 == 1 else Q(0)
                check(0 <= full-high <= f[y], 'marked cap', n, e, y)
        # Reconstruct the signed martingale increment with all suffix differences.
        h = [[Q(1)]]
        for j in range(1, n+1):
            h.append([x-cap[j-1][y % 3**(j-1)] for y, x in enumerate(cap[j])])
        delta = [v-prev[i % len(prev)] for i, v in enumerate(b)]
        check([x+y for x, y in zip(h[n], expand(record, h, n))] == delta, 'signed sum')
        E.append(sum(x*x for x in b)/m)
        D = E[n]-E[n-1]
        check(sum(x*x for x in delta)/m == D, 'orthogonality')
        for p in monotone:
            moment = sum(x**p for x in b)/m * Q(2**p-1, 3**(p-1))**n
            check(moment > monotone[p], 'moment', p)
            monotone[p] = moment
        if n <= 5:
            J = branches(prev, b)
            check(J == D, 'distinct branches')
            # Unconditional masses of collision with each possible common length.
            # A matching initial letter has unconditional probability 1/3.
            split = [J/m]+[x/3 for x in split]
            check(sum(split) == E[n]/m, 'collision probability')
            for k in range(n+1):
                check(sum(split[k:])/sum(split) == E[n-k]/E[n], 'tail', k)
                target = E[n-k]-E[n-k-1] if k<n else Q(1)
                check(split[k]/sum(split) == target/E[n], 'atom', k)
        # Integer arithmetic controls all decisions. Decimal columns are for display.
        print(n, sum(f)/m, format(float(E[n]), '.9f'), format(float(D), '.9f'))
    check(E[1:3] == [Q(5, 3), Q(15, 7)], 'initial energies')
    check(E[2]-E[1] > E[3]-E[2] < E[4]-E[3], 'turn')
    print('marked decompositions, signed sum, orthogonality and moments through depth', N)
    print('infinite-alphabet branches and split distribution through depth 5')
    print('energy PASS')


if __name__ == '__main__':
    main()
