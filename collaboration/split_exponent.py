"""Finite checks for SplitExponent.md. Standard library only, no input data."""
from array import array
from fractions import Fraction as Q
from math import log, log2


def check(ok, what):
    if not ok:
        raise ArithmeticError(what)


def indices(k):
    """For y_j = 4^(-j), tabulate the unit inputs x_j = (y_j-1)/3."""
    m = 3**k
    n = m//3
    # Number each residue on 2 mod 3 by the i for which it is 4^(-i)/2.
    index = array('i', [-1]) * n
    z = (m+1)//2
    fourth = pow(4, -1, m)
    for i in range(n):
        check(z % 3 == 2 and index[z//3] == -1, "unit orbit")
        index[z//3] = i
        z = z*fourth % m
    check(z == (m+1)//2, "unit period")
    inv4 = pow(4, -1, 3*m)
    a, b = array("i"), array("i")
    y = 1
    for _ in range(n):
        check(y//3 % 3 == 0, "nonunit")
        y = y*inv4 % (3*m)
        x = y//3
        check(x % 3 == 2, "two")
        a.append(index[x//3])
        y = y*inv4 % (3*m)
        x = y//3
        check(x % 3 == 1, "one")
        b.append(index[(2*x % m)//3])
        y = y*inv4 % (3*m)
    check(y == 1, "full period")
    return a, b


def lower(v, a, b):
    """One lower transfer. Start a little before the orbit wraps, with zero."""
    n = len(v)
    out = [max(v)*3]*n
    t = 0
    for i in range(max(-24, -n), 0):
        t = (t + 24*v[a[i]] + 48*v[b[i]]) >> 6
    pos = 0
    for i, j in zip(a, b):
        t >>= 2
        if t < out[pos]:
            out[pos] = t
        t = (t + 6*v[i]) >> 2
        if t < out[pos+1]:
            out[pos+1] = t
        t = (t + 3*v[j]) >> 2
        if t < out[pos+2]:
            out[pos+2] = t
        pos += 3
        if pos == n:
            pos = 0
    return out


def direct_check(v, k):
    """Check all lifts by halving on the full orbit. No grouped updates."""
    m = 3**k
    M = 3*m
    # h[2^(-1-2i)] = 2*v[i], h[2^(-2-2i)] = v[i].
    h = [0]*m
    y = 1
    for value in v:
        y = (y + m*(y % 2))//2
        check(not h[y], "coset 2")
        h[y] = 2*value
        y = (y + m*(y % 2))//2
        check(not h[y], "coset 1")
        h[y] = value
    check(y == 1 and sum(bool(x) for x in h) == 2*len(v), "support")
    # Start with a zero lower bound and floor on BOTH halves.
    t = 0
    slack = None
    for lap in range(2):
        for j in range(2*m):
            if y % 3 == 1:
                t += 3*h[y//3]
            t //= 2
            y = (y + M*(y % 2))//2
            if lap:
                diff = 250*t - 233*h[y % m]
                if slack is None or diff < slack:
                    slack = diff
            check(y != 1 or j == 2*m-1, "premature return")
        check(y == 1, "period")
    check(slack > 0, "direct certificate")
    print("full orbit:", 2*m, "unit lifts, minimum 250*lower - 233*h =", slack)


def certificate(k=14, steps=55):
    a, b = indices(k)
    v = [1 << 60]*len(a)
    for _ in range(steps):
        v = lower(v, a, b)
    check(min(v) > 0, "positive")
    u = lower(v, a, b)
    gap = min(250*x-233*y for x,y in zip(u,v))
    check(gap > 0, "grouped certificate")
    print("depth",k,"steps",steps,"entries",len(v),"min",min(v),"max",max(v))
    print("grouped minimum 250*lower - 233*v =",gap)
    del a, b, u
    direct_check(v, k)


def constants():
    # b = 3 * 2^(-u/v), B = b^2 * exp(H(u/v))/3.
    u, v = 113, 67
    check((3*250)**v < 233**v * 2**u, "b < 233/250")
    check(3**v * u**u * 200**v > 181**v * 2**(2*u) * v**v * (u-v)**(u-v),
          "B > 181/200")
    print("integer powers: b < 233/250, B > 181/200")
    def H(a):
        return a*log(a)-(a-1)*log(a-1)
    a = u/v
    b = 3*2**(-a)
    from math import exp
    print("decimal illustrations: b %.10f B %.10f R %.10f" %
          (b, b*b*exp(H(a))/3, exp(H(log2(3)))/3))


def small():
    """Exact finite tests, separate from the asymptotic proof."""
    from split_recovery import direct, transfer
    from math import comb
    f, rows, noise = [Q(1)], [[Q(1)]], [[Q(1)]]
    def image(partials):
        return sum(3**i * pow(2,-s,3**7) for i,s in enumerate(partials)) % 3**7
    for partials in ((1,2,3,4,5,9,11),(1,2,3,4,7,10,11)):
        check(all(67*s<=113*i for i,s in enumerate(partials,1)), "barrier")
        check(image(partials) == 1700, "collision")
    print("depth 7: two good words share 1700 mod 2187")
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
        # Raise to power 67 for the one-sided barrier. Use all letters of
        # the correct total, with an explicit copy of each good word.
        from itertools import combinations
        m, total = 3**n, (113*n)//67
        count = 0
        lower_bound = [[Q(0)]*m for _ in range(n+1)]
        for cuts in combinations(range(1,total),n-1):
            ends = (0,)+cuts+(total,)
            if any(67*s>113*i for i,s in enumerate(ends)):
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
    constants()
    small()
    certificate()
    print("PASS")
