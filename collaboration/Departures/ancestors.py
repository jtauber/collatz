"""Finite checks for ancestors.md. Standard library only, assertions on."""
from collections import Counter
from fractions import Fraction
from math import log2, sqrt
from outgoing import exact_lift, step

if not __debug__:
    raise RuntimeError("Enable assertions")


def backwards(z, k, budget):
    if k == 0:
        yield z, 0
    elif z % 3:
        for d in range(1, budget-k+2):
            a, rem = divmod((z << d)-1, 3)
            if rem == 0:
                assert step(a) == (z,d)
                for x,s in backwards(a,k-1,budget-d):
                    yield x,s+d


def lists(z, k, table, l):
    # Score in units 3^k / (z * denominator * 2^budget).
    row,den = table
    budget = 2*k+4
    while True:
        candidates = [(a, row[a % len(row)] << (budget-s))
                      for a,s in backwards(z,k,budget)]
        assert len({a for a,_ in candidates}) == len(candidates)
        best = sorted(candidates, key=lambda x: (-x[1],x[0]))[:l]
        early = sorted(candidates)[:l]
        # Missing weights are at most max(row)/2 in these units.
        # Missing heights are >= z*2^(budget+1-2k), by R_k >= (3/4)^k.
        if (len(best) == l and 2*best[-1][1] > max(row)
                and early[-1][0] < z << (budget+1-2*k)):
            break
        budget += 2
        assert budget <= 40
    head = best[0]
    proposed = ([head] + [e for e in early if e != head])[:l]
    scale = Fraction(3**k,z*den*(1 << budget))
    return ([v*scale for _,v in best], [v*scale for _,v in proposed],
            [v*scale for _,v in early], budget, len(candidates))


def audit():
    tables = [([1],1)]
    for _ in range(5):
        tables.append(exact_lift(*tables[-1]))
    checks = count = deepest = 0
    print("n k full_mass; four guesses: optimal, head then smallest, smallest (masses)")
    for n in range(1,6):
        row,den = tables[n]
        for k in range(1,n+1):
            totals = [0]*4
            for z in range(1,2*len(row),2):
                full = Fraction(row[z%len(row)],den*z)
                if z%3 == 0:
                    assert full == 0
                    continue
                opt, rule, raw, cap, length = lists(z,k,tables[n-k],4)
                for j in range(1,5):
                    assert 0 <= sum(rule[:j]) <= sum(opt[:j]) <= full
                    assert 0 <= sum(raw[:j]) <= sum(opt[:j])
                    checks += 1
                totals = [x+y for x,y in zip(totals,(full,sum(opt),sum(rule),sum(raw)))]
                count += length
                deepest = max(deepest,cap)
            print(n,k,*("%.8f"%x for x in totals))
    print("prefixes checked, candidate records, max total cutoff", checks, count, deepest)


def uniform(bits):
    # Labels of all starts through each date, grouped by the observed value.
    N = 1 << bits
    states = list(range(N//2+1,N,2))
    print("N k list unique_endpoints retained_starts sample_size")
    for k in range(1,bits+1):
        states = [step(x)[0] for x in states]
        if k not in (4,8,12,16,20):
            continue
        counts = Counter(states)
        for t in (-1,0,1):
            l = max(1,round(2**((2-log2(3))*k+t*sqrt(2*k))))
            retained = sum(min(l,c) for c in counts.values())
            assert sum(min(Fraction(1),Fraction(l,c))*c for c in counts.values()) == retained
            print(N,k,l,len(counts),retained,len(states))


if __name__ == "__main__":
    audit()
    uniform(20)
