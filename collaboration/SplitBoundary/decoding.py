"""Geometric decoding formulae. Direct cyclic transfer without a tail truncation."""
from cmath import exp as cexp
from math import fsum, log, isclose


def cycle(seed, r):
    # v(y)=seed(y)+r v(2y mod m). Enumerate the cycle of the units.
    m = len(seed)
    units = [1]
    while (y := 2*units[-1] % m) != 1:
        units.append(y)
    assert len(units) == 2*m//3
    x = 0.
    for y in reversed(units):
        x = seed[y]+r*x
    v = [0.]*m
    x /= 1-r**len(units)
    for y in reversed(units):
        x = v[y] = seed[y]+r*x
    assert max(abs(v[y]-seed[y]-r*v[2*y%m]) for y in range(m)) < 1e-14
    return v


def entropy(v):
    return -fsum(x*log(x) for x in v if x)


def power(x, z):
    return cexp(z*log(x)) if x else 0j


def b(z, p):
    return power(p, z)/(1-power(1-p, z))


def test(p):
    z = 1.01 + .02j
    q = 1-p
    prior = [1.]
    hin = -log(p)-q/p*log(q)
    print(f"p={p:.2f}     n     entropy loss   last increment    discordance")
    for n in range(1, 11):
        size = 3**n
        a = [0.]*size
        for y, mass in enumerate(prior):
            a[(3*y+1)*pow(2, -1, size) % size] = p*mass
        v = cycle(a, q)
        assert abs(fsum(v)-1) < 1e-13
        same = cycle([x*x for x in a], q*q)
        miss = 1-fsum(t/u for t, u in zip(same, v) if u)
        # Entropy of the first-letter posterior from the binary split.
        cond = fsum(entropy((a[y], q*v[(2*y)%size])) for y in range(size))
        delta = (cond-entropy(v))/p
        assert isclose(delta, hin+entropy(prior)-entropy(v), abs_tol=1e-12)
        assert 0 < miss <= delta < hin
        # The difference in the two power sums, written using just one bit.
        lhs = sum(power(x, z) for x in v) - b(z, p)*sum(power(x, z) for x in prior)
        rhs = sum(power(v[y], z)-power(a[y], z)-power(q*v[(2*y)%size], z)
                  for y in range(size))/(1-power(q, z))
        assert abs(lhs-rhs) < 1e-11
        if n <= 4 or n % 2 == 0:
            print(f"{n:13d}    {n*hin-entropy(v):13.9f}    {delta:13.9f}  {miss:13.9f}")
        prior = v


if __name__ == "__main__":
    for bias in (0.65, 0.75, 0.9):
        test(bias)
