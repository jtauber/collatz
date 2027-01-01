"""Finite checks for odd_lists.md. Run with python3 -B check_odd_lists.py."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb

from check_prediction import direct, propagated, scores


def check_columns():
    """Both inequalities at rho=1/3, clearing denominators by 2*3**ell."""
    tests = 0
    for f in product(range(4), repeat=6):
        # Three times the negative mass, including the final step to zero.
        loss = sum(max(0, a-3*b) for a, b in zip(f, f[1:] + (0,)))
        for ell in range(1, 8):
            scale = 3**ell
            best = sum(sorted(f, reverse=True)[:ell])
            assert 2*scale*best <= (scale-1)*(2*sum(f)+loss)
            for i, a in enumerate(f):
                assert 2*scale*sum(f[i:i+ell]) >= (scale-1)*(3*a-loss)
            tests += 1
    print("Column and length pairs, each with six list starts:", tests)


def check_restart():
    """Test retained counts against the full mixture with exact rounding."""
    k, R = 8, 12
    cells = 0
    for N in (769, 1047, 1529):
        width = [N*3**i // 2**k for i in range(k+1)]
        mass = [Fraction(comb(k, i), 2**k * w) for i, w in enumerate(width)]
        retained = range(2, 7)
        rho = min(mass[i+1]/mass[i] for i in retained)
        whole, part = Counter(), Counter()
        for i, w in enumerate(width):
            for (y, t, j), count in propagated(w, R).items():
                cell = (y, t+k, i+j)
                whole[cell] += mass[i]*count
                if i in retained:
                    part[cell] += mass[i]*count
        assert sum(whole.values()) == 1
        for (y, t, j), p in part.items():
            assert whole[y, t, j+1] >= rho*p
            cells += 1
    print("Retained site/date/count cells with a matched successor:", cells)


def compare(N, R):
    joint = propagated(N, R)
    assert joint == direct(N, R)
    columns = defaultdict(lambda: defaultdict(Counter))
    for (y, t, j), weight in joint.items():
        columns[y][t][j] = weight
    best, policy = [0]*4, [0]*4
    for dates in columns.values():
        # First pair in lexicographic order among ties.
        _, t, j = min((-w, n, i) for n, col in dates.items() for i, w in col.items())
        for h in range(4):
            best[h] += max(sum(sorted(col.values(), reverse=True)[:h+1])
                           for col in dates.values())
            policy[h] += sum(dates[t][j+r] for r in range(h+1))
    date = scores(joint, (1, 0))[0]
    assert policy[0] == best[0] == scores(joint, None)[0]
    assert all(a <= b <= date for a, b in zip(policy, best))
    print(N, R, date, *(f"{a}/{b}" for a, b in zip(policy, best)))


if __name__ == "__main__":
    check_columns()
    check_restart()
    print("N R date optimum   modal-pair policy / optimum with 1 to 4 odd guesses")
    for m in (9, 12, 15, 18):
        compare(2**m, 2**(m//3))
