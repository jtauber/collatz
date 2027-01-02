"""Reproduce with python3 disagreements.py. Integer and rational tests."""
from collections import Counter, defaultdict
from fractions import Fraction as R
from math import comb


def log_bounds(x):
    x = R(x)
    if x < 1:
        lo, hi = log_bounds(1/x)
        return -hi, -lo
    if x > 2:
        n = (x.numerator//x.denominator).bit_length()-1
        a, b = log_bounds(2)
        c, d = log_bounds(x/2**n)
        return n*a+c, n*b+d
    w = (x-1)/(x+1)
    lo = 2*sum(w**i/i for i in range(1, 41, 2))
    return lo, lo+2*w**41/(41*(1-w*w))


def constants():
    def entropy(t, i):
        return t*log_bounds(1/t)[i]+(1-t)*log_bounds(1/(1-t))[i]
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    p, v = R('0.60908976'), R('0.60908978')
    assert entropy(p, 0) > p*u3 and entropy(v, 1) < v*l3
    q = R('.488')
    # At fixed q the entropy decreases on this p interval.
    x = (p-q/2)/(1-q)
    upper = (1+q)*u2+(1-q)*entropy(x, 1)-2*p*l3
    assert upper < -R('.000019')
    p, v = R('.609'), R('.610')
    # Uniform quadratic upper bound for zeta. rho decreases here.
    z, r = R('.81'), R('.976')
    assert z*z > v*z+(1-p)**2 and r*r > 4*p*(1-p)
    b, d, eta = R('.616'), R(1, 2000), R(1, 100000)
    assert u3/l2 < R('1.585') and entropy(d, 1) < R('.00431')
    assert 1-b*u3/l2-eta/l2-2*d > R('.0226')
    assert -R('.0226')*log_bounds(z)[1]-entropy(d, 1) > R('.0004')
    assert -d*log_bounds(r)[1]-eta > R('.000002')
    assert 2*(b-v)**2 >= R('.000072')
    print("rational log enclosures PASS, D11 upper exponent before epsilon", float(upper))


def step(x):
    return (3*x+1)//2 if x%2 else x//2


def word(x, j):
    a = n = Q = 0
    for i in range(j):
        if x%2:
            a |= 1 << i
            n += 1
            Q = 3*Q+2**i
        x = step(x)
    return a, n, Q


def cylinders(j):
    groups = defaultdict(list)
    for x in range(2**j):
        a, n, Q = word(x, j)
        assert (3**n*x+Q) % 2**j == 0
        if n:
            groups[n, Q % 3**n].append((a, Q, x))
    coding = set()
    sizes = Counter()
    for (n, cell), rows in groups.items():
        for a, Q, x0 in rows:
            for a2, V, y0 in rows:
                if a == a2:
                    continue
                k, rem = divmod(Q-V, 3**n)
                assert k and not rem and (x0+k-y0)%2**j == 0
                x = x0+2**j*(1+abs(k))
                y = x+k
                u = v = d = L0 = 0
                tau = (a ^ a2).bit_length()
                lists = [1, 1]
                for i in range(j):
                    assert (x == y and u == v) == (i >= tau)
                    A, B = x%2, y%2
                    assert (A,B) == ((a >> i)&1, (a2 >> i)&1)
                    lists[A^B] = lists[A^B]*2+A
                    d += A^B
                    L0 += (u != v and A == B == 0)
                    r = v-u
                    z = 3**max(-r,0)*y-3**max(r,0)*x
                    x,y = step(x),step(y)
                    t = r+B-A
                    e = max(u+A,v+B)-max(u,v)
                    u,v = u+A,v+B
                    f,g = 3**max(-t,0),3**max(t,0)
                    assert 2*(f*y-g*x) == 3**e*z+f*B-g*A
                    if i+1 == tau:
                        assert x == y and u == v
                        assert 2**tau <= 3**u*abs(k)*2**(d+L0)
                assert d%2 == 0 and x == y and u == v == n
                tag = (k, *lists)
                assert tag not in coding
                coding.add(tag)
                sizes[n,k,d] += 1
    for (n,k,d), count in sizes.items():
        assert count <= comb(d,d//2)*comb(j-d,n-d//2)
    return len(coding)


def martingale(j):
    # For p=609/1000 each disagreement replaces its bit probability by 1/2.
    for k in (-19,-6,1,2,7,27):
        total = 0
        for start in range(2**j):
            x, y = start, start+k
            wt = 1
            for _ in range(j):
                wt *= 500 if x%2 != y%2 else (609 if x%2 else 391)
                x, y = step(x), step(y)
            total += wt
        assert total == 1000**j
    print("D3 at six signed gaps and length", j, "PASS")


def reverse():
    # c_r is a unit mod 3. Scale it to 1 modulo 3^l for l reverse steps.
    F = [1, 1000]
    for j in range(2, 11):
        F.append(391**2*F[-2]+max(609*F[-1],609*391*F[-2]))
    values = [1]
    for j in range(1, 11):
        m = 3**(j-1)
        values = [391*values[2*z % m] +
                  (609*values[((2*z-1)//3) % m] if 2*z%3 == 1 else 0)
                  for z in range(3*m)]
        assert max(values) <= F[j]
    print("D7 for all terminal classes through length 10 PASS")


if __name__ == "__main__":
    constants()
    martingale(12)
    reverse()
    print("D5 D6 D9 D11 ordered pairs by length 1..15")
    print([cylinders(j) for j in range(1, 16)])
