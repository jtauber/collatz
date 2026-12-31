"""Small independent checks of the finite identities in ancestor.md."""
from fractions import Fraction as Q
from math import log

def records(n):
    """Build the best gain at exactly each depth, ignoring gains <= 1."""
    levels = [[Q(1)]]
    for k in range(1, n+1):
        m = 3**k
        exact = [Q(0)]*m
        # Compose inverse letters through the equivalent forward maps.
        # y = (3*x+1)/2^l. Only totals s with 2^s < 3^k matter.
        def visit(used, total, y):
            if used == k:
                exact[y] = max(exact[y], Q(m, 1 << total))
                return
            for l in range(1, m.bit_length()-total-(k-used-1)):
                visit(used+1, total+l, ((3*y+1)*pow(2, -l, m)) % m)
        visit(0, 0, 0)
        levels.append(exact)
    best = [Q(1)]
    intervals = []
    for k, exact in enumerate(levels[1:], 1):
        old = best*3
        intervals.extend((h, g, Q(1, 3**k)) for h, g in zip(old, exact) if g>h)
        best = list(map(max, old, exact))
    assert all(1 < g/h <= Q(3, 2) for h, g, _ in intervals)
    for x in sorted(set(best)-{Q(1)} | {Q(2), Q(4), Q(8)}):
        mass = sum(w for h, g, w in intervals if h < x <= g)
        assert mass == Q(sum(v >= x for v in best), 3**n)
    print("depth", n, "record intervals", len(intervals), "distinct maxima", len(set(best)))

def constant():
    # log(3/2) = 2 atanh(1/5), bracket the remaining geometric series.
    u = Q(1,5)
    lower = sum(2*u**j/j for j in range(1, 19, 2))
    upper = lower + 2*u**19/(19*(1-u*u))
    # Coefficients computed from the geometric sums over j>=1.
    a = 1+Q(3,4)*Q(1,3)
    b = Q(1,3)+Q(3,8)*Q(1,7)
    c = Q(3,8)
    def bound(value):
        return Q(5,18)/(a*value + b/2 + c/3)
    assert bound(upper) > Q(33658456, 10**8)
    assert bound(lower) < Q(33658457, 10**8)
    assert abs(float(bound(upper))-1/(4.5*log(1.5)+39/56+9/20)) < 1e-14
    print("first lower bound", float(bound(upper)))
    # j=0, j=1, and the sum of three geometric tails starting at j=2.
    total = Q(4,3)+Q(5,12)+Q(3,8)*Q(1,2)+Q(3,4)*Q(1,12)+Q(1,3)*Q(1,56)
    assert total == Q(337,168)
    assert Q(9,2)*upper < 2
    result = Q(5,18)/total/upper
    assert Q(34152570,10**8) < result < Q(5,18)/total/lower < Q(34152571,10**8)
    print("integrated lower bound", float(result))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run without -O")
    constant()
    records(9)
    print("PASS")
