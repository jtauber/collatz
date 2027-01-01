"""Rational upper bounds on the all-depth record constant in bridge.md."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path


def log_bounds(x):
    assert x >= 1
    z = (x-1)/(x+1)
    lo = 2*sum(z**i/i for i in range(1, 100, 2))
    return lo, lo + 2*z**101/(101*(1-z*z))


def sign(x):
    # x log x - (x-1) log(x-1) = log x + (x-1) log(x/(x-1))
    u, v = log_bounds(x)
    w, y = log_bounds(x/(x-1))
    p, q = log_bounds(Q(3))
    if v+(x-1)*y < p:
        return -1
    assert u+(x-1)*w > q
    return 1


lo = Q("1.641794120772480")
hi = Q("1.641794120772481")
assert sign(lo) < 0 < sign(hi)
t0, t1 = Q("0.93927733083846"), Q("0.93927733083847")
assert t0 < log_bounds(hi/(hi-1))[0] < log_bounds(lo/(lo-1))[1] < t1
K0, K1 = t0*t0*lo*(lo-1)/2, t1*t1*hi*(hi-1)/2


def costs(previous):
    """Minimum at one depth, via the cycle of divisions by two."""
    size = 3*len(previous)
    length = 2*size//3
    half = (size+1)//2
    infinity = 10**6
    current = [infinity]*size
    y, u = 1, infinity
    for _ in range(2*length):
        u += 1
        if y % 3 == 1:
            u = min(u, previous[y//3]+1)
        y = y*half % size
        current[y] = u
    assert max(current[1::3]+current[2::3]) < 100
    return current


def integrals(j, u):
    """Enclose (s+theta*a-1)exp(s), s=theta*(a*j-u) >= 0."""
    assert lo*j >= u
    x0 = t0*(lo*(j+1)-u)-1
    x1 = t1*(hi*(j+1)-u)-1
    assert x0 > 0
    return (x0*3**j*(lo-1)**(u-j)/hi**u, x1*3**j*(hi-1)**(u-j)/lo**u)


def average(records, values):
    count = Counter(records)
    return tuple(sum(values[k][i]*v for k, v in count.items())/len(records) for i in (0, 1))


def suffix_test(n, history, levels, ranks):
    """Independently enumerate words able to set a positive record."""
    size = 3**n
    best = {}
    seen = 0

    def visit(i, u, x, word, width):
        nonlocal seen
        if i == n:
            seen += 1
            if x not in best or (u, word) < best[x][:2]:
                best[x] = u, word, width
            return
        for e in range(1, int(n*lo)-u-(n-i-1)+1):
            m = 3**(i+1)
            y = ((3*x+1)*pow(2, -e, m)) % m
            # Work at the lower rational endpoint. All distinct levels
            # up to this horizon keep their computed order on the bracket.
            j, v = levels[history[i][y % (m//3)]]
            local = (i+1-j)*lo-(u+e-v)
            visit(i+1, u+e, y, (e,)+word, min(width, local))

    visit(0, 0, 0, (), lo-1)
    records = 0
    for x in range(size):
        before = history[n-1][x % (size//3)]
        now = history[n][x]
        if x not in best:
            assert now == before
            continue
        u, word, width = best[x]
        assert max(before, ranks[n, u]) == now
        j, v = levels[before]
        direct = max(0, (n-j)*lo-(u-v))
        assert direct == max(0, width)
        if direct:
            assert now > before and word[-1] == 1
            records += 1
    return seen, records


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    max_n = 12
    # Rank all possible nonnegative record levels by exact comparison.
    levels = [(j, u) for j in range(max_n+1) for u in range(j, int(lo*j)+1)]
    assert all(int(j*lo) == int(j*hi) for j in range(1, max_n+1))
    levels.sort(key=lambda pair: lo*pair[0]-pair[1])
    assert all(hi*j-u < lo*k-v for (j, u), (k, v) in zip(levels, levels[1:]))
    rank = {key: i for i, key in enumerate(levels)}
    vals = [integrals(*k) for k in levels]
    approx = [float(t0*(lo*j-u)) for j, u in levels]
    independent = run_path(str(Path(__file__).with_name("entropy.py")))["envelope"]
    costs_n = [0]
    records = [0]
    scores = [0.0]
    history = [records]
    seen = wins = 0
    last = average(records, vals)
    upper = 2
    print("depth cells  distinct  floor and ceiling of 10^6 * J_n / K")
    for n in range(1, max_n+1):
        costs_n = costs(costs_n)
        records = [max(old, rank.get((n, u), 0)) for old, u in zip(records*3, costs_n)]
        if n <= 8:
            history.append(records)
            checked, increased = suffix_test(n, history, levels, rank)
            seen += checked
            wins += increased
        scores = independent(scores, n)
        assert len(records) == len(scores) == 3**n
        assert all(abs(approx[r]-z) < 1e-11 for r, z in zip(records, scores))
        current = average(records, vals)
        lower, new = (current[0]-last[1])/K1, (current[1]-last[0])/K0
        assert 0 < lower <= new < upper
        assert int(10**6*lower) == int(10**6*new)
        print(f"{n:2d} {len(scores):7d} {len(set(records)):5d}"
              f" {int(10**6*lower):12d} {int(10**6*new)+1:10d}")
        upper, last = new, current
    print(f"suffix margin through depth 8: {seen} words, {wins} increases")
    assert upper < Q(632852, 1000000)
    print("all record levels independently checked, rational upper bound passed")


if __name__ == "__main__":
    main()
