"""Critical density and signed derivative over all unit cells, no simulation."""
from math import exp, fsum, log, sqrt
from collections import Counter
from pathlib import Path


def constants():
    lo, hi = 1.6, 1.7
    for _ in range(60):
        mean = (lo + hi) / 2
        if mean*log(mean)-(mean-1)*log(mean-1) < log(3):
            lo = mean
        else:
            hi = mean
    return mean, (mean-1)/mean, log(mean/(mean-1))


a, r, theta = constants()


def step(z0, d0):
    """Solve both recurrences on the circuit of units by one affine closure."""
    size = 3*len(z0)
    length = 2*size//3
    half = (size+1)//2
    z = [0.0]*size
    d = [0.0]*size

    def turn(v, w):
        y = 1
        for _ in range(length):
            if y % 3 == 1:
                u = y//3
                p = (3/a)*z0[u]
                q = (3/a)*(d0[u]+(1-a)*z0[u])
            else:
                p = q = 0.0
            v, w = r*v+p, r*(w+v)+q
            y = y*half % size
            z[y], d[y] = v, w
        assert y == 1
        return v, w

    p, q = turn(0.0, 0.0)
    b = r**length
    v = p/(1-b)
    w = (q+b*length*v)/(1-b)
    turn(v, w)
    return z, d


def close(x, y):
    assert abs(x-y) <= 2e-10*(1+abs(y)), (x, y)


def direct(x, z, d):
    """Independent first-letter sum under the critical geometric law."""
    masses, derivatives = [], []
    y = x
    for e in range(1, 81):
        y = (2*y) % (3*len(z))
        if y % 3 == 1:
            scale = exp(-theta*(e-a))
            masses.append(scale*z[y//3])
            derivatives.append(scale*(d[y//3]+(e-a)*z[y//3]))
    return fsum(masses), fsum(derivatives)


def tests():
    z, d = [1.0], [0.0]
    parents = directchecks = 0
    print("depth  V(.01)  V(.50)  E_U[1/V]  D(.50)  U(D<0)  branch_entropy")
    for j in range(1, 12):
        z0, d0 = z, d
        z, d = step(z0, d0)
        size = len(z)
        for t, prev in ((z, z0), (d, d0)):
            for x, val in enumerate(prev):
                close(fsum(t[x::len(prev)])/3, val)
            close(fsum(t)/size, 1.0 if t is z else 0.0)
        parents += len(z0)
        if j <= 6:
            for x in range(size):
                v, w = direct(x, z0, d0)
                close(z[x], v)
                close(d[x], w)
                directchecks += 1
        v = sorted(sqrt(j+1)*p for p in z if p > 0)
        ds = sorted(w for i,w in enumerate(d) if i % 3)
        count = len(v)
        assert count == len(ds) == 2*size//3
        # The entropy of the first-letter posterior under the coded law
        # is the increase in relative entropy of the coded residue.
        def rel(vals):
            return fsum(p*log(p) for p in vals if p > 0)/len(vals)
        entropy = rel(z)-rel(z0)
        assert entropy > 0
        if j <= 6:
            tot = 0
            for y, base in enumerate(z0):
                if not base:
                    continue
                x = 3*y+1
                for e in range(1,81):
                    x = x*((size+1)//2) % size
                    mass = exp(-theta*(e-a))*base
                    tot += mass*log(z[x]/mass)
            close(tot/size, entropy)
        print(f"{j:2d} {v[count//100]:9.6f} {v[count//2]:8.5f} "
              f"{fsum(1/p for p in v)/count:9.5f} {ds[count//2]:9.5f} "
              f"{sum(x<0 for x in ds)/count:8.5f} {entropy:10.7f}")
    print("parent triples", parents, "direct comparisons", directchecks)


def costs(n, cap):
    """Count all reaching words by total, stopping after the given cap."""
    tab = [Counter() for _ in range(3**n)]
    def walk(left, slope, offset, total):
        if not left:
            tab[offset][total] += 1
            return
        power = 1
        for e in range(1,cap-total-left+2):
            power = power*((len(tab)+1)//2) % len(tab)
            walk(left-1, 3*slope*power % len(tab),
                 (offset+slope*power) % len(tab),total+e)
    walk(n, 1, 0, 0)
    return tab


def check_union():
    # The inequality before the last estimate in (6). Compare actual counts
    # on every cylinder to the sum over prefix words, with multiplicities.
    checked = strict = 0
    for j in range(1,6):
        cap = int(2*j*a+1.5/theta*log(2*j+1))+1
        prefix, full = costs(j,cap-j), costs(2*j,cap)
        for budget in range(2*j,cap+1):
            suffix = {s:sum(bool(t and min(t)<=budget-s) for t in prefix)
                      for s in range(j,cap-j+1)}
            for x, counts in enumerate(prefix):
                if not x % 3:
                    continue
                actual = sum(bool(t and min(t)<=budget) for t in full[x::3**j])
                charged = sum(v*suffix[s] for s,v in counts.items())
                assert actual <= charged
                checked += 1
                strict += actual < charged
    print("parent budgets", checked, "strict", strict)


def survival(n, b):
    """Flat survival by the one possible exit total at each step.

    To avoid truncating any surviving geometric tail, only retain totals
    which could still cross by time n. Any discarded mass survives.
    """
    cap = int(a*n-b)
    distribution = [1.0]
    crossings = []
    cover = []
    for j in range(1, n+1):
        # Unrestricted update to this step is a geometric convolution.
        vals = [0.0]*(cap+1)
        previous = 0.0
        for s in range(j,cap+1):
            previous *= r
            if s-1 < len(distribution):
                previous += (1-r)*distribution[s-1]
            vals[s] = previous
        k = int(a*j-b)
        if k >= j:
            assert fsum(vals[:k]) < 1e-14
            crossings.append(vals[k])
            cover.append(vals[k]*exp(theta*(k-a*j)))
            vals[k] = 0.0
        distribution = vals
    return 1-fsum(crossings), fsum(cover)


def check_overlap():
    from math import pi
    sigma = sqrt(a*(a-1))
    print("candidate entropy", "%.9f" % (theta*sigma**2/2),
          "overlap upper constant", "%.9f" % (1/(sqrt(2*pi)*theta*sigma)))
    z, d = [1.0], [0.0]
    for j in range(1, 12):
        z, d = step(z, d)
        overlap = fsum(min(p,1) for p in z)/len(z)
        for b in (0,0.25,1.0,1.5,log(j)/(2*theta)):
            q, w = survival(j,b)
            assert overlap <= q+w+1e-10
            assert w <= (1-q)*exp(-theta*b)+1e-10
    print("finite overlap comparisons", 11*5)
    print("depth  survival   cover  scaled_survival  scaled_bound")
    for n in (16,64,256,1024):
        q, w = survival(n,log(n)/(2*theta))
        scale = sqrt(n)/log(n)
        print(f"{n:4d} {q:11.7f} {w:9.7f} {q*scale:10.7f} {(q+w)*scale:12.7f}")


if __name__ == "__main__":
    tests()
    check_union()
    check_overlap()
