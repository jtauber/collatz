"""Finite checks for SplitIncrements.md. Python 3.9+, standard library.

Exact rational checks on every cut through n=5. Certified finite differences
through n=11. No bound on the error in using them to estimate the limit.
"""
from fractions import Fraction as Q
from itertools import accumulate
from split_recovery import direct, transfer, project, require

SCALE = 1 << 84


def top(v, d):
    return sum(sorted(v, reverse=True)[:d])


def projected(rows):
    # Rows are densities, so average rather than sum over the last trit.
    return [[x/3 for x in row] for row in project(rows)]


def check_letter(parent, terminal, root):
    """Inequality (7), summing every exponent including periodic repeats."""
    m, period = 3*len(parent), 2*len(parent)
    best = [(-1, 0)]*m
    for e in range(1, period+1):
        a = Q(3, 2**e)
        inv = pow(2, -e, m)
        for y, mass in enumerate(parent):
            x = (1+3*y)*inv % m
            # Later exponents in this class have smaller multipliers.
            if a*mass > best[x][0]:
                best[x] = a*mass, a*a*terminal[y]
    for x, total in enumerate(direct(terminal, 2)):
        error = total - best[x][1]
        require(0 <= 2*error <= root[x], ("letter", m, x))


def check_scores(table, rows, n, h):
    for d in range(1, n+2):
        score = sum(top(v, d) for v in zip(*rows))/3**h
        left, right = table[n, h, d]
        require(left <= score <= right, ("score", n, h, d))


def exact_checks(table):
    """Compare direct forward exponent sums with the cyclic transfer.

    At each cut, group first exponents by their residue modulo ord(2).
    Within such a group the branch vectors are proportional, so the sum
    of their top-d scores is the score of the group.
    """
    f = [Q(1)]
    old = [f]
    b = [Q(1)]
    cases = 0
    for n in range(1, 6):
        parent = f
        f = direct(parent, 1)
        require(f == transfer_density(n), "first power")
        shifted = [direct(row, 2) for row in old]
        root = [x*x - y for x, y in zip(f, map(sum, zip(*shifted)))]
        require(min(root) >= 0, "root")
        b.append(sum(root)/len(root))
        check_letter(parent, old[-1], root)
        full = [root] + shifted
        rows, prev = full, old
        for h in range(n, 0, -1):
            check_scores(table, rows, n, h)
            m = 3**h
            t = [Q(1)]
            for _ in range(h):
                t = transfer(t, 2)
            for i in range(h, n+1):
                require(rows[i] == [b[n-i]*x for x in t], ("late", n, h, i))
            branches = [[] for _ in range(m)]
            period = 2*(m//3)
            for e in range(1, period+1):
                factor = Q(9, 4**e) / (1-Q(1, 4**period))
                for y, col in enumerate(zip(*prev)):
                    x = (1+3*y)*pow(2, -e, m) % m
                    branches[x].append([factor*a for a in col])
            bsorted = sorted(range(h, n+1), key=lambda i: b[n-i], reverse=True)
            for x, col in enumerate(zip(*rows)):
                parts = branches[x]
                require([sum(row[i] for row in parts) for i in range(n)]
                        == list(col[1:]), "branch decomposition")
            for d in range(1, n+2):
                direct_gain = (sum(top(v, d) for v in zip(*rows))
                               - 3*sum(top(v, d) for v in zip(*prev)))
                gain = 0
                for x, col in enumerate(zip(*rows)):
                    parts = branches[x]
                    delta = top(col, d)-sum(top(a, d) for a in parts)
                    left = max(0, d-h)
                    keep = bsorted[left:d]
                    small = list(col[:h])+[col[i] for i in keep]
                    small_parts = [a[:h-1]+[a[i-1] for i in keep] for a in parts]
                    value = top(small, d-left)-sum(top(a, d-left) for a in small_parts)
                    require(value == delta, ("terminal cancellation", n, h, d, x))
                    gain += delta
                require(gain == direct_gain, ("peeling", n, h, d))
                cases += 1
            rows, prev = projected(rows), projected(prev)
        check_scores(table, rows, n, 0)
        old = full
    print("Exact branch, terminal and increment checks:", cases, "(n,h,d) triples")


def transfer_density(n):
    f = [Q(1)]
    for _ in range(n):
        f = transfer(f, 1)
    return f


def lower(a, power):
    """Integer lower transfer at fixed scale, with a cyclic starting value."""
    m, factor = 3*len(a), 3**power
    out = [0]*m
    v = 0
    while True:
        before = v
        y = 1
        for _ in range(2*len(a)):
            if y % 3 == 1:
                v += factor*a[y//3]
            v >>= power
            y = (y + m*(y % 2))//2
            out[y] = v
        require(y == 1 and v >= before, "monotone circuit")
        if v == before:
            return out


def bounds(depth):
    """Return rigorous intervals for unnormalised top-d scores.

    Each entry after a circuit is low by <2 grid units for the given
    input. Both transfers are L1 contractions. See the note for the
    propagated error bound. Projection sums keep the original divisor.
    """
    f = [SCALE]
    tails = [f]
    table = {}
    for n in range(depth+1):
        if n:
            f = lower(f, 1)
            tails = [[x*x//SCALE for x in f]] + [lower(a, 2) for a in tails]
        rows = [[max(0, x-y) for x, y in zip(a, b)]
                for a, b in zip(tails, tails[1:])] + [tails[-1]]
        err = Q(2*(n+1)*(n*2**(n+2)+1+2*n), SCALE)
        for h in range(n, -1, -1):
            sums = [0]*(n+1)
            for col in zip(*rows):
                for i, v in enumerate(sorted(col, reverse=True)):
                    sums[i] += v
            for d, total in enumerate(accumulate(sums), 1):
                mid = Q(total, SCALE*3**n)
                table[n, h, d] = max(0, mid-err), mid+err
            if h:
                rows = project(rows)
    return table


def ratio(a, b):
    require(b[0] > 0, "positive denominator")
    quotients = [x/y for x in a for y in b]
    return min(quotients), max(quotients)


def difference(a, b):
    return a[0]-b[1], a[1]-b[0]


def rounded(interval):
    a, b = (round(x*10**8) for x in interval)
    require(a == b, ("precision", a, b))
    return ("-" if a < 0 else "") + f"{abs(a)//10**8}.{abs(a)%10**8:08d}"


def main():
    table = bounds(11)
    exact_checks(table)

    def gain(h, r, d):
        n = h+r
        return difference(table[n, h, min(d, n+1)], table[n-1, h-1, min(d, n)])

    print(" h   S(h,h,1)    gain/energy increment, r=0             r=1        r=2")
    print("                   d=1        d=2        d=3            d=1        d=1")
    for h in range(1, 12):
        energy = gain(h, 0, h+1)
        values = [ratio(table[h, h, 1], table[h, h, h+1])]
        values.extend(ratio(gain(h, 0, d), energy) for d in (1, 2, 3))
        values.extend(ratio(gain(h, r, 1), energy) for r in (1, 2) if h+r <= 11)
        print(f"{h:2}", " ".join(map(rounded, values)))
    print("Depth 11, all list sizes, h = 5, 11")
    for h in (5, 11):
        print(h, " ".join(rounded(ratio(table[11, h, d], table[11, h, 12]))
                          for d in range(1, 13)))
    require(max(b-a for a, b in table.values()) < Q(1, 10**14), "width")
    print("Intervals checked:", len(table), "max width < 1e-14")


if __name__ == "__main__":
    main()
