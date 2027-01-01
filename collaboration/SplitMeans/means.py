"""Checks for means.md. Standalone Python, standard library, assertions enabled."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from math import prod


def log_bounds(x):
    """Bounds for ln x, with rational arithmetic and a geometric tail."""
    z = (x - 1) / (x + 1)
    mid = 2 * sum(z**i / i for i in range(1, 83, 2))
    err = 2 * abs(z)**83 / (83 * (1 - z*z))
    return mid - err, mid + err


def constants():
    a, b = F('1.64179412077'), F('1.64179412078')
    l, u = log_bounds(F(3))
    def entropy(x, upper):
        return x * log_bounds(x)[upper] - (x-1)*log_bounds(x-1)[1-upper]
    assert entropy(a, 1) < l and entropy(b, 0) > u
    c, d = log_bounds(F(2))
    low, high = 2*(a-u/c), 2*(b-l/d)
    for name, lo, hi in [('y*', a, b), ('alpha', low, high),
                         ('alpha/2', low/2, high/2), ('1/(2 alpha)', 1/(2*high), 1/(2*low))]:
        n = 10**8
        print(name, 'in', (int(lo*n), int(hi*n)+1), '* 10^-8')


def transfer(v, power=2):
    """All exponents by periodicity modulo three times the old modulus."""
    m = len(v)
    u = [v[0]*0 for _ in range(3*m)]
    for e in range(1, 2*m+1):
        inv = pow(2, -e, 3*m)
        f = F(3, 2**e)**power / (1 - F(1, 2**(power*2*m)))
        weight = D(f.numerator)/D(f.denominator) if isinstance(v[0], D) else f
        for i, x in enumerate(v):
            u[inv*(1+3*i) % (3*m)] += weight*x
    return u


def mean(v, kind):
    if kind == 'min':
        return min(v)
    if kind == 'harmonic':
        return len(v)/sum(1/x for x in v)
    if kind == 'arithmetic':
        return sum(v)/len(v)
    if kind == 'geometric':
        return (prod(v).ln()/len(v)).exp()
    return (sum(x.sqrt() for x in v)/len(v))**2


def g(v, kind):
    m = len(v)
    a = transfer(v)
    return [mean(a[i::m], kind) if i % 3 else v[0]*0 for i in range(m)]


def witness_checks():
    exact = decimal = 0
    for kind in ('min', 'harmonic', 'arithmetic', 'geometric', 'half'):
        numeric = kind in ('geometric', 'half')
        t = [D(1) if numeric else F(1)]
        tol = D('1e-54') if numeric else F(0)
        t1 = t = transfer(t)
        for s in range(1, 3 if kind == 'harmonic' else 4):
            t = transfer(t)
            c = mean([x/t1[1] for x in t[1::3]], kind)
            assert abs(c - mean([x/t1[2] for x in t[2::3]], kind)) <= tol
            v = t
            orbit = [v]
            for _ in range(s):
                v = g(v, kind)
                orbit.append(v)
            assert all(y+tol >= c*x for x, y in zip(t, v))
            if numeric:
                gamma = (c.ln()/s).exp()
            else:
                # A smaller rational multiplier suffices to check a one-step witness.
                gamma = F(1, 2)
                while gamma**s > c:
                    gamma /= 2
            w = [sum(row[i]/gamma**k for k, row in enumerate(orbit[:-1]))
                 for i in range(len(t))]
            assert all(y+tol >= gamma*x for x, y in zip(w, g(w, kind)))
            if numeric:
                decimal += 2*len(t)//3
            else:
                exact += 2*len(t)//3
    print('block and one-step tests on unit cells:', exact, 'rational,', decimal, 'decimal')


def information():
    """Pointwise mixture inequalities, before taking logs."""
    f = [F(1)]
    rows = [f]
    t = [f]
    count = 0
    for n in range(1, 6):
        f = transfer(f, 1)
        tail = [transfer(x) for x in rows]
        rows = [[x*x - sum(v) for x, v in zip(f, zip(*tail))]] + tail
        assert min(rows[0]) >= 0
        t.append(rows[-1])
        for h in range(1, n+1):
            m = 3**h
            p = [[sum(row[x::m]) / (3**(n-h)) for x in range(m)] for row in rows]
            b = [sum(row)/m for row in p]
            M, late = sum(b), sum(b[h:])
            for x in range(m):
                if not x % 3:
                    continue
                A = sum(row[x] for row in p[:h])
                assert sum(row[x] for row in p[h:]) == late*t[h][x]
                P = (A + late*t[h][x])/M
                for j in range(h):
                    pi = p[j][x]
                    if not pi:
                        continue
                    Q = pi/b[j]
                    ideal = min(Q/t[h][x], M/b[j])
                    assert ideal/(1+A/pi) <= Q/P <= (M/late)*ideal
                    count += 1
    print('exact row/point mixture comparisons:', count)


if __name__ == '__main__':
    constants()
    with localcontext() as ctx:
        ctx.prec = 72
        witness_checks()
    information()
