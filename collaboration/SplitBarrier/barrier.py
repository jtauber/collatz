"""Finite identities for barrier.md. No fitted asymptotic constants."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product


def parameters():
    ln2 = D(2).ln()
    a, d = D('1.6'), D('1.7')
    for _ in range(208):
        y = (a+d)/2
        if y*y.ln()-(y-1)*(y-1).ln() < D(3).ln():
            a = y
        else:
            d = y
    q = (y/(y-1)).ln()/ln2
    assert 2*q > D(8)/3 and q < 2
    return y, q, ln2


def cylinder(w):
    x = 0
    M = 3**len(w)
    for e in reversed(w):
        x = (1+3*x)*pow(2, -e, M) % M
    return x


def crossing():
    # Finite alphabet restriction of the word sums. The probabilities used
    # are those of the full geometric law, without renormalisation.
    y, q, ln2 = parameters()
    comparisons = cells = firsts = 0
    for n in range(1, 7):
        M = 3**n
        for b in (1, 2, 4):
            cut = {}
            for k in range(1, n+1):
                g = b-D('1.5')*(D(n+1)/(n+1-k)).ln()/ln2
                for s in range(k, 4*k+1):
                    gap = q*(y*k-s)-g
                    assert abs(gap) > D('1e-45')
                    cut[k,s] = gap >= 0
            # Dynamic count by total, stopping immediately at the barrier.
            active = Counter({0: 1})
            death = Counter()
            for k in range(1, n+1):
                fresh = Counter()
                for s, m in active.items():
                    for e in range(1, 5):
                        if cut[k,s+e]:
                            death[k,s+e] += m
                        else:
                            fresh[s+e] += m
                active = fresh
            # Independent walk through all words, retaining actual cells.
            hit = set()
            all_mass = [F()] * M
            good_mass = [F()] * M
            for w in product(range(1, 5), repeat=n):
                x = cylinder(w)
                wt = F(M*M, 4**sum(w))
                all_mass[x] += wt
                for k in range(1, n+1):
                    if cut[k,sum(w[:k])]:
                        hit.add(w[:k])
                        break
                else:
                    good_mass[x] += wt
            assert Counter((len(w),sum(w)) for w in hit) == death
            bad = set()
            for w in hit:
                bad.update(range(cylinder(w), M, 3**len(w)))
            assert F(len(bad), M) <= sum(F(m, 3**k) for (k,s),m in death.items())
            assert all(all_mass[x] == good_mass[x] for x in range(M) if x not in bad)
            assert sum(good_mass)/M == sum(F(m*M,4**s) for s,m in active.items())
            # Atoms of the critical geometric tilt versus exact counts.
            for (k,s) in list(death)+[(n,s) for s in active]:
                P = (D(2)**q-1)**k * D(2)**(-q*s)
                assert abs(P * D(2)**(-q*(y*k-s))*3**k - 1) < D('1e-52')
                comparisons += 1
            firsts += len(hit)
            cells += M
    print('stopped prefixes:', firsts, 'cell positions:', cells, 'tilt tests:', comparisons)


def transfer(v, power):
    # All exponents, summing periodic tails on each finite quotient.
    m = len(v)
    out = [F()]*(3*m)
    for e in range(1, 2*m+1):
        a = F(3,2**e)**power / (1-F(1, 2**(power*2*m)))
        inv = pow(2, -e, 3*m)
        for i,x in enumerate(v):
            out[(1+3*i)*inv % (3*m)] += x*a
    return out


def dec(x):
    return D(x.numerator)/D(x.denominator)


def project(row, j):
    m = 3**j
    return [sum(row[x::m])/(len(row)//m) for x in range(m)]


def affinity(u, v):
    return sum(dec(x*y).sqrt() for x,y in zip(u,v))/len(u)


def comparisons():
    rows = [[F(1)]]
    f = [F(1)]
    t = [f]
    ratios = pairs = 0
    for n in range(1, 6):
        f = transfer(f, 1)
        tail = [transfer(x, 2) for x in rows]
        rows = [[x*x-sum(z) for x,z in zip(f,zip(*tail))]] + tail
        assert min(rows[0]) >= 0
        t.append(rows[-1])
        for h in range(1, n+1):
            qrows = [project(x,h) for x in rows[:h]]
            qrows = [[x*len(v)/sum(v) for x in v] for v in qrows]
            for j in range(1,h):
                assert project(qrows[j],j) == t[j]
                for i in range(j):
                    assert affinity(qrows[i],qrows[j]) <= (
                        affinity(project(qrows[i],j),t[j])+D('1e-55'))
                    pairs += 1
        for i in range(n):
            # Integral of V^s under t_i, s=2/3. Right-hand factor
            # E Z^(1-s) is computed by the weight-q transfer at q=2s.
            s = D(2)/3
            lhs = sum(dec(x)**s*dec(t[i][k % 3**i])**(1-s)
                      for k,x in enumerate(t[n]))/3**n
            v = [D(1)]
            for step in range(i):
                m = len(v)
                z = [D(0)]*(3*m)
                for e in range(1, 2*m+1):
                    inv = pow(2, -e, 3*m)
                    a = (D(3)/2**e)**(2*s)/(1-D(2)**(-4*s*m))
                    for k,x in enumerate(v):
                        z[(1+3*k)*inv % (3*m)] += x*a
                v = z
            rhs = (sum(x*dec(y)**(1-s) for x,y in zip(v,t[i]))/3**i *
                   sum(dec(y)**s for y in t[n-i])/3**(n-i))
            assert lhs <= rhs+D('1e-55')
            ratios += 1
    print('moving-prefix moment checks:', ratios, 'affinity comparisons:', pairs)


if __name__ == '__main__':
    with localcontext() as ctx:
        ctx.prec = 72
        crossing()
        comparisons()
