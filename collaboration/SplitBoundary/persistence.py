"""Exact controls for persistence.md. Python 3, run with assertions enabled."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

here = Path(__file__).parent
tables = run_path(str(here / "occupation.py"))
source = tables["source"]
log = source["log_bounds"]
checks = Counter()


def parameters():
    # r=2^-v and u=2^-v' rational. Only the gap v-v' matters in (7).
    a, A = source["a"], source["b"]
    for _ in range(12):
        mid = (a+A)/2
        if mid*log(mid)[1]-(mid-1)*log(mid-1)[0] < log(F(3))[0]:
            a = mid
        else:
            assert mid*log(mid)[0]-(mid-1)*log(mid-1)[1] > log(F(3))[1]
            A = mid
    alpha = 2*(a-log(F(3))[1]/log(F(2))[0])
    beta = alpha/3/8/(1+alpha/3/64)
    assert beta > F(1, 256)
    for r, u, slope in ((F(3, 8), F(7, 18), F(1, 8)),
                        (F(3908, 10000), F(39085, 100000), F(1, 256))):
        assert F(1, 4) < r < u < 1-1/a  # q < v' < v < 2
        # All logarithms in this test are natural. ln 2 cancels.
        gap = log(u/r)[0]
        top = A*log(1/r)[1]-log(F(3))[0]-log((1-r)/r)[0]
        bottom = a*log(1/r)[0]-log(F(3))[1]-log((1-r)/r)[1]
        assert 0 < 4*top < slope*gap
        ceiling = -((-4*10**6*top)//gap)
        assert ceiling-1 < 4*10**6*bottom/log(u/r)[1]
        print("r, u, slope, ceiling of 10^6 * 4D(v)/(v-v'):", r, u, slope, ceiling)


def sums(r, depth):
    # A_n(r,x) = sum r^S, without centering. One full cycle accumulates
    # the geometric series seed at cell 1, the next fills all unit cells.
    rows = [[F(1)]]
    for n in range(1, depth+1):
        m = 3**n
        src = rows[-1]
        a = [F()] * m
        x, y = 1, F()
        for lap in range(2):
            for _ in range(2*m//3):
                y = r*(y+(src[x//3] if x % 3 == 1 else 0))
                x = (x+m*(x % 2))//2
                a[x] = y
            assert x == 1
            if not lap:
                y /= 1-r**(2*m//3)
        assert sum(a) == (r/(1-r))**n
        for x in range(m):
            assert (a[x] > 0) == bool(x % 3)
            assert a[(x+m*(x % 2))//2] == r*(a[x]+(src[x//3] if x % 3 == 1 else 0))
        rows.append(a)
    return rows


def projections(cost, depth):
    r, u = F(3, 8), F(7, 18)
    A, B = sums(r, depth), sums(u, depth)
    factor = r/(3*(1-r))
    for j in range(1, depth):
        for x in range(3**j):
            if not x % 3:
                continue
            c = cost[j][x]
            assert r**c <= A[j][x] <= (r/u)**c * B[j][x]
            checks["tilts"] += 1
            for n in range(j+1, depth+1):
                lifts = range(x, 3**n, 3**j)
                prediction = A[j][x]*factor**(n-j)
                assert sum(A[n][z] for z in lifts) == len(lifts)*prediction
                checks["conditional_sums"] += 1
                counts = Counter(cost[n][z] for z in lifts)
                for t in range(min(counts), max(counts)+1):
                    prob = F(sum(v for k, v in counts.items() if k <= t), len(lifts))
                    assert prob*r**t <= prediction
                    checks["terminal_tests"] += 1
                    checks["positive_below_one"] += int(prediction < r**t)
                # First time the future minimum cost drops to or below
                # a line of slope two. Average the stopped density directly.
                for intercept in (-2, -1, 0, 1):
                    stopped = F()
                    early = 0
                    for z in lifts:
                        for i in range(j+1, n+1):
                            b = z % 3**i
                            if cost[i][b] <= c+2*(i-j)+intercept:
                                break
                        stopped += A[i][b]/factor**(i-j)
                        early += int(i < n)
                    assert stopped == len(lifts)*A[j][x]
                    checks["stopped_tests"] += 1
                    checks["mixed_stops"] += int(0 < early < len(lifts))
    assert checks["mixed_stops"] and checks["positive_below_one"]


def moving(cost, depth):
    # Integer indices at the exact log centerings by rational enclosures.
    for M in range(2, depth+1):
        for slope in (F(1, 256), F(1, 8), F(1, 2), F(1)):
            cut = [None]
            for j in range(1, M+1):
                lo, hi = tables["barrier"](j)
                inc = slope*(M-j)
                assert int(lo+inc) == int(hi+inc) and int(lo+inc) < lo+inc
                cut.append(1+int(hi+inc))
            # The backward implication uses X_M-X_{M-s} <= (4-a)s < 5s/2.
            assert source["a"] > F(3, 2)
            floors = []
            for s in range(1, M):
                change = (F(5, 2)+slope)*s
                assert int(lo+change) == int(hi+change) and int(lo+change) < lo+change
                floors.append(1+int(hi+change))
            seen = forced = failures = 0
            maximum = 0
            for x in range(3**M):
                if not x % 3:
                    continue
                count = sum(cost[j][x % 3**j] >= cut[j] for j in range(1, M))
                end = cost[M][x]
                must = sum(end >= k for k in floors)
                assert count >= must
                seen += count
                maximum = max(maximum, count)
                forced += must
                failures += count if end < cut[M] else 0
                checks["paths_at_slopes"] += 1
            checks["forced_hits"] += forced
            checks["earlier_hits"] += seen
            checks["hits_ending_nonpositive"] += failures
            if M == depth:
                print("depth, slope, earlier hits, ending nonpositive, max on path:",
                      M, slope, seen, failures, maximum)
    assert checks["hits_ending_nonpositive"] and checks["forced_hits"]


if __name__ == "__main__":
    parameters()
    costs = tables["histograms"](10)
    projections(costs, 6)
    moving(costs, 10)
    print(sorted(checks.items()))
