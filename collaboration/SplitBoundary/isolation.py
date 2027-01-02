"""Exact shortcuts for the prescribed-gap and isolation estimates."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from math import log, sqrt

if not __debug__:
    raise RuntimeError("Enable assertions")


def step(z):
    return ((3*z+1) if z % 2 else z)//2


def run(x, n):
    t = 0
    for _ in range(n):
        t += x % 2
        x = step(x)
    return x, t


def finish(a, k, n):
    x, u = run(a, n)
    y, v = run(a+k, n)
    orig = abs(v-u)
    j = n
    # Change the lift of the starting cylinder by a multiple of 2**j.
    def lift():
        nonlocal a, x, y
        a += 1 << j
        x += 3**u
        y += 3**v

    def advance():
        nonlocal x, y, j, u, v
        u += x % 2
        v += y % 2
        x, y = step(x), step(y)
        j += 1

    while u != v:
        h = abs(v-u)
        w = 3**h-1
        limit = (w & -w).bit_length()
        if (y-x) % (1 << limit) == 0:
            lift()
        start = j
        while (y-x) % 2 == 0:
            assert j-start < limit-1
            advance()
        if x % 2 != int(u < v):
            lift()
        advance()
        assert abs(v-u) == h-1
    assert j-n <= 4*orig
    restoration = j-n
    while x != y:
        b = y-x
        if b % 2 == 0:
            A, B = '0', '0'
        elif abs(b) == 1:
            A, B = ('001', '100') if b == 1 else ('100', '001')
        else:
            A, B = ('10', '01') if (3*b+1) % 4 == 0 else ('01', '10')
        for c, d in zip(A, B):
            if x % 2 != int(c):
                lift()
            assert y % 2 == int(d)
            advance()
        assert u == v and 6*abs(y-x) <= 5*abs(b)
    assert run(a, j) == run(a+k, j) == (x, u)
    return restoration, j-n


def mass(k, n, s):
    yes = 0
    total = 0
    for a in range(1, 1 << n, 2):
        x, y, u, v = a, a+k, 0, 0
        met = False
        for _ in range(n):
            u += x % 2
            v += y % 2
            x, y = step(x), step(y)
            met |= x == y and u == v and u <= s
        w = 3**(u-1)*2**(n-u)
        total += w
        if met:
            yes += w
    assert total == 5**(n-1)
    return F(yes, total)


def reached(i):
    # All words of the current length, grouped by weight and residue.
    rows = [{0}] + [set() for _ in range(i)]
    costs = {}
    for j in range(4*i+1):
        for y in rows[i]:
            costs.setdefault(y, j)
        for t in range(i, -1, -1):
            m = 3**t
            raw = rows[t] | ({3*y+1 for y in rows[t-1]} if t else set())
            rows[t] = {y*((m+1)//2) % m for y in raw}
    assert len(costs) == (2*3**(i-1) if i else 1)
    return costs


gaps = [k for k in range(-32, 33) if k]
checked = [finish(a, k, 10) for k in gaps for a in range(1024)]
print("signed restorations", len(checked), "max restoration and extension",
      *(max(col) for col in zip(*checked)))
p, r = F(3, 5), F(2, 5)
T = Counter({0: F(1)})
data = (Path(__file__).parent.parent/'SplitConverse/counts.txt').read_text()
for line in data.splitlines()[1:]:
    i, j, total, _, _ = map(int, line.split())
    T[i] += total*p**i*r**(j-i)

s = 7
finite = {k: mass(k, 12, s) for k in gaps if abs(k) <= 8}
assert min(finite.values()) > 0
for R in (2, 4, 8):
    lower = min(m for k, m in finite.items() if abs(k) <= R)
    for i in range(9):
        C = reached(i)
        wt = {y: p**i*r**(c-i) for y, c in C.items()}
        assert sum(wt.values()) == T[i]
        overlap = sum(min(w, max(wt.get((y+k) % 3**i, 0)
                              for k in finite if abs(k) <= R)) for y, w in wt.items())
        assert lower*overlap <= 2*(T[i]-T[i+s])
    print("R", R, "min finite mass", lower, "checked i=0..8, s=7")
for pc in (.60908976, .60908978):
    print("power at", pc, "%.8f" % (-log(2*sqrt(pc*(1-pc)))/(log(2)-log(3)/2)))
