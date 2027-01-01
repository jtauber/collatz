"""Independent finite tests for annulus sections 4-5. Run python3 -B pairs.py."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import prod
from bridge import advance, budgets, mix

if not __debug__:
    raise RuntimeError("Run without -O")


def squares(n, s):
    """Integrate prefix powers before projection, with no residue loop."""
    @lru_cache(None)
    def row(i, cost, debt):
        # Entries are the average itself, then the square masses for each
        # prefix depth starting at i. Work conditionally inside this cell.
        left = n-i
        if cost+left >= s[n]:
            weight = Q(4)**(s[n]-cost)*Q(16)**(-debt)
            return [weight/9**left] + [
                weight**2 * Q(1,45)**j * Q(1,81)**(left-j)
                for j in range(left+1)]
        if not left:
            weight = Q(4)**(s[n]-cost)*Q(16)**(-debt)
            return [weight,weight**2]
        stop = s[n]-cost-left+1
        value = [Q(0)]*(left+2)
        for e in range(1,stop+1):
            total = cost+e
            b = max(debt,s[n]-s[left-1]-total)
            nxt = row(i+1,total,b)
            value[0] += nxt[0]*(Q(4,3) if e == stop else 1)/3
            for j in range(left):
                value[2+j] += nxt[1+j]*(Q(16,15) if e == stop else 1)/3
        value[1] = value[0]**2
        return value

    raw = row(0,0,0)
    mean = Q(3,2)*raw[0]
    values = [Q(1)]+[Q(3,2)*x/mean**2 for x in raw[2:]]
    row.cache_clear()
    return mean,values


def inverse(word, x):
    for e in word:
        x = (2**e*x-1)//3
    return x


def numerator(word):
    value = 0
    for i,e in enumerate(word):
        value = value*(1<<e)+3**i
    return value


def full(n, s, mean):
    """Group periodic exponent tails separately at every position."""
    periods = [2*3**i for i in reversed(range(n))]
    start = s[n]-n+1
    prefixes = [defaultdict(lambda: defaultdict(Q)) for _ in range(n+1)]
    factors = {}
    for w in product(*(range(1,start+m) for m in periods)):
        cost = debt = 0
        weight = Q(1)
        ratio = [Q(1)]
        for i,e in enumerate(w):
            cost += e
            debt = max(debt,s[n]-s[n-i-1]-cost)
            r = Q(1,4)**periods[i] if e >= start else Q(0)
            weight /= 1-r
            ratio.append(ratio[-1]*(1-r)/(1+r))
        x = numerator(w)*pow(2,-cost,3**n) % 3**n
        assert inverse(w,x) == (x*(1<<cost)-numerator(w))//3**n
        weight *= Q(4)**(s[n]-cost)*Q(16)**(-debt)/mean
        for h in range(n+1):
            prefixes[h][w[:h]][x] += weight
            factors[w[:h]] = ratio[h]
    return prefixes,factors


def viable(t, x, j):
    words = [((),x)]
    for i in range(t):
        result = []
        for w,y in words:
            for e in range(1,7):
                z = y*(1<<e)-1
                if z%3 == 0 and z%9:
                    result.append((w+(e,), z//3 % 3**(t-i-1+j)))
        words = result
    assert len(words) == 1<<t
    return words


def avg(level,n,j,x):
    return sum((level.get(y,0) for y in range(x,3**n,3**j)),Q(0))/3**(n-j)


def check(n, s, base):
    mean, diag = squares(n,s)
    prefixes,factors = full(n,s,mean)
    raw = prefixes[0][()]
    assert all(raw[x]*mean == base[x] for x in raw)
    assert len(raw) == 2*3**(n-1)
    for h in range(1,n+1):
        fresh = sum((sum(p.values())/3**(n-h))**2*factors[v]
                    for v,p in prefixes[h].items())/(2*3**(h-1))
        assert fresh == diag[h]
    checks = displacements = 0
    for j in range(1,n):
        for h in range(j+1):
            changes = defaultdict(list)
            for v,level in prefixes[h].items():
                for x in set(y%3**j for y in level):
                    a = avg(level,n,j,x)
                    vals = tuple(avg(level,n,j+1,x+d*3**j)-a for d in range(3))
                    assert sum(vals) == 0
                    changes[x].append((v,vals))
            before = sum(factors[v]*sum(d*d for d in vals)
                         for cols in changes.values() for v,vals in cols)/(2*3**j)
            assert before <= 3**(j+1-h)*diag[h]
            for t in (1,2):
                after = Q(0)
                for x in range(3**(t+j)):
                    if x%3 == 0:
                        continue
                    words = viable(t,x,j)
                    parent = sum(avg(raw,n,j,y) for _,y in words)/(1<<t)
                    if j == 1:
                        assert parent == 1
                    for d in range(3):
                        lift = x+d*3**(t+j)
                        kids = viable(t,lift,j+1)
                        child = sum(avg(raw,n,j+1,y) for _,y in kids)/(1<<t)
                        delta = Q(0)
                        for (w,y),(ww,z) in zip(words,kids):
                            assert w == ww and z%3**j == y
                            for v,vals in changes[y]:
                                term = vals[z//3**j]/(1<<t)
                                delta += term
                                after += factors[v]*term**2
                        assert delta == child-parent
                        checks += 1
                    # Sample distinct labels in each parent and invert (9).
                    group = [w+changes[y][0][0] for w,y in words]
                    seen = set()
                    for g in group:
                        value = numerator(g)
                        assert value == (1<<sum(g))*x-3**len(g)*inverse(g,x)
                        assert (sum(g),value) not in seen
                        seen.add((sum(g),value))
                    for g,r in zip(group,group[1:]):
                        if sum(g)>sum(r):
                            g,r = r,g
                        b = sum(r)-sum(g)
                        z0,rem = divmod((1<<b)*numerator(g)-numerator(r),3**len(g))
                        assert not rem and inverse(r,x) == (1<<b)*inverse(g,x)+z0
                        displacements += 1
                assert after/(2*3**(t+j)) == before/(1<<t)
    return checks,displacements


def main():
    s = budgets(12)
    levels,cost = [[Q(1)]],[0]
    print("n budget normalized_sum_of_squares max_scaled_row")
    for n in range(1,13):
        mean,diag = squares(n,s)
        scaled = [float(d)*((i+1)*(n+1-i)/(n+1))**1.5 for i,d in enumerate(diag)]
        print(n,s[n],f"{float(sum(diag)):.9f}",f"{max(scaled):.9f}",flush=True)
        if n <= 3:
            levels,cost = advance(levels,cost,s[n]-s[n-1],Q(1))
            checks,translations = check(n,s,mix(levels,Q(1)))
            print("  all squares match. child differences:",checks,"affine pairs:",translations)
    print("PASS")


if __name__ == "__main__":
    main()
