"""Small exact checks for restart.md. Scores in units of theta."""
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from runpy import run_path

params = run_path(str(Path(__file__).with_name("record_limit.py")))
a, hi = params["lo"], params["hi"]
depth = 10
# Integer units on the lower enclosing rational, no change of order
# on the entire bracket for scores and deficits 0, 1.
q, p = a.denominator, a.numerator
for i in range(-depth, depth+1):
    for shift in (-5, 0, 5):
        x, y = sorted((i*a+Fraction(shift, 5),
                       i*hi+Fraction(shift, 5)))
        assert x == y or int(x//1) == int(y//1) and x % 1 and y % 1


def extend(x, e, n):
    return ((3*x+1)*pow(2, -e, 3**n)) % (3**n)


def output(w, z=0, extra=0):
    for j, e in enumerate(reversed(w), 1):
        z = extend(z, e, j+extra)
    return z


def score(w):
    return p*len(w)-q*sum(w)


def survivors(n, b):
    # Yield chronological words with max prefix score - final <= b.
    if n == 0:
        yield ()
        return
    for w in survivors(n-1, b):
        for e in range(1, (score(w)+p+b)//q+1):
            yield (e,)+w


def bag(words):
    return Counter(map(sum, words))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    costs = [0]
    records = [[0]]
    winners = [{}]
    index = {b: defaultdict(list) for b in (0, q)}
    blocks, surv = [Counter()], [Counter({0: 1})]
    paths = [[()]]
    cells = good_checks = block_checks = 0
    for n in range(1, depth+1):
        costs = params["costs"](costs)
        assert len(costs) == 3**n
        winner = {}
        for b in index:
            for w in survivors(n, b):
                x = output(w)
                index[b][n, x].append(w)
                if not b:
                    if x not in winner or (sum(w), w) < (sum(winner[x]), winner[x]):
                        winner[x] = w
        prior = records[-1]*3
        new = [max(old, p*n-q*u) for old, u in zip(prior, costs)]
        # Only record-setting words have to be in the survival enumeration.
        increase = {x for x in range(3**n) if new[x] > prior[x]}
        assert increase == {x for x, w in winner.items() if score(w) > prior[x]}
        winners.append({x: winner[x] for x in increase})
        for x in increase:
            w = winner[x]
            assert score(w) == new[x]
            for i in range(1, n+1):
                suffix = w[-i:]
                y = output(suffix)
                assert winners[i][y] == suffix
                assert score(suffix)-records[i-1][y % 3**(i-1)] >= new[x]-prior[x]
                good_checks += 1
        records.append(new)
        cells += len(increase)
        words = list(survivors(n, 0))
        paths.append(words)
        surv.append(bag(words))
        # Count minimum blocks independently by the forward negative sums
        # on the initial n-1 letters in chronological order.
        first = [w for w in words if all(score(w[:i]) < 0 for i in range(1, n))]
        blocks.append(bag(first))
        # Renewal at the minimum over strictly positive reverse times.
        rhs = Counter()
        for i in range(1, n+1):
            for r, f in blocks[i].items():
                for s, g in surv[n-i].items():
                    rhs[r+s] += f*g
        assert rhs == surv[n]
        block_checks += len(rhs)
    print("depth, positive words, first blocks, coefficients:",
          depth, sum(map(len, paths[1:])), sum(sum(s.values()) for s in blocks), block_checks)
    print("record increases, inherited margin checks:", cells, good_checks)

    def candidates(w, z, extra, b):
        x = output(w, z, extra)
        return {u for i in range(1, len(w)+extra+1)
                for u in index[b][i, x % 3**i] if score(u) >= score(w)-b} | (
                    {()} if score(w) <= b else set())

    for b in index:
        cases = injections = new = equal = 0
        # One independent trit beyond the word. Include longer competitors.
        for n in range(1, depth):
            for w in paths[n]:
                for z in range(3):
                    before = candidates(w[1:], z, 1, b)
                    after = candidates(w, z, 1, b)
                    inherited = {w[:1]+u for u in before}
                    assert w in after and inherited <= after
                    equal += inherited == after
                    new += len(after-inherited)
                    cases += 1
                    injections += len(before)
        print("drawdown, cases, inherited, new, bijections:", b//q, cases, injections, new, equal)

    # At any fixed cell, the number with rank <= M counting all ties
    # at or above the observed score is at most M, even across lengths.
    checked = 0
    for x in range(3**depth):
        scores = [score(w) for i in range(1, depth+1)
                  for w in index[0].get((i, x % 3**i), ())]
        if not scores:
            continue
        ranks = [sum(t >= s for t in scores) for s in scores]
        for m in (1, 2, 4):
            assert sum(r <= m for r in ranks) <= m
            checked += 1
    print("all-length rank checks:", checked)


if __name__ == "__main__":
    main()
