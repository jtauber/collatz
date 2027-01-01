"""Finite checks for Part III. Standard library only, no input data."""
from fractions import Fraction as Q


def check(ok, what):
    if not ok:
        raise ArithmeticError(what)


def small():
    """Exact finite tests, separate from the asymptotic proof."""
    from split_recovery import direct, transfer
    from math import comb
    f, rows, noise = [Q(1)], [[Q(1)]], [[Q(1)]]
    print("n, good words, collision miss for d=n, refresh miss for d=n")
    for n in range(1, 6):
        prev = f
        f = direct(prev, 1)
        rows = [[x*x-y for x, y in zip(f, direct([a*a for a in prev],2))]] + [
            direct(r,2) for r in rows]
        noise = [[Q(1)]*(3**n)] + [transfer(r,2) for r in noise]
        check(all(min(r)>=0 for r in rows), "positive")
        check([sum(col) for col in zip(*rows)] == [x*x for x in f], "total")
        check(all(sum(r)==3**n for r in noise), "refresh mass")
        for i in range(n+1):
            # Conditional trits through the date have exactly the tilted law.
            r = rows[i]
            z = sum(r) / 3**n
            check(all(sum(r[j::3**i]) == z * 3**(n-i) * noise[i][j]
                      for j in range(3**i)), "projection")
        # Compare powers directly for the strict barrier. Use all letters of
        # the correct total, with an explicit copy of each good word.
        from itertools import combinations
        m, total = 3**n, (3**n).bit_length()-1
        count = 0
        lower_bound = [[Q(0)]*m for _ in range(n+1)]
        for cuts in combinations(range(1,total),n-1):
            ends = (0,)+cuts+(total,)
            if any(2**t >= 3**i for i,t in enumerate(ends) if i):
                continue
            count += 1
            es = [v-u for u,v in zip(ends,ends[1:])]
            x = 0
            before = [0]*n
            for i in reversed(range(n)):
                x = (3*x+1)*pow(2,-es[i],m) % m
                before[i] = x
            whole = Q(m,2**total)
            for i,e in enumerate(es):
                # Sum all other branches by the full geometric transfer
                # minus this individual first letter, with Haar at the end.
                j = n-i
                ff = [Q(1)]
                for _ in range(j-1):
                    ff = transfer(ff,1)
                tail = transfer(ff,1)
                y = before[i] % 3**j
                z = ((pow(2,e,3**j)*y-1) % (3**j))//3
                other = tail[y]-Q(3,2**e)*ff[z]
                lower_bound[i][x] += Q(3**i,2**ends[i])*whole*other
            lower_bound[n][x] += whole**2
        check(n*count >= comb(total-1,n-1), "rotation")
        check(all(x<=y for a,r in zip(lower_bound,rows) for x,y in zip(a,r)),
              "planted words, including multiplicity")
        for table in (noise,rows):
            for col in zip(*table):
                for d in range(1,n+1):
                    miss = sum(sorted(col)[:n+1-d])
                    window = sum(col)-max(sum(col[i:i+d]) for i in range(n+2-d))
                    price = sum(min(col[i],col[j]) for i in range(n)
                                for j in range(i+d,n+1))
                    check(miss <= window <= price, "interval charge")
        def last_miss(tab):
            return sum(min(col) for col in zip(*tab))/sum(map(sum,tab))
        print(n,count,"%.10f %.10f" % (last_miss(rows), last_miss(noise)))


if __name__ == "__main__":
    small()
    print("PASS")
