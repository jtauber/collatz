"""Checks for (J12)–(J17). Use the independent depth histograms and binary enumeration."""
from collections import defaultdict
from decimal import Decimal as D, getcontext
from pathlib import Path

getcontext().prec = 70
counts, options = defaultdict(int), defaultdict(int)
for line in (Path(__file__).parent.parent / "SplitConverse/counts.txt").read_text().splitlines()[1:]:
    k, i, new, first, _ = map(int, line.split())
    counts[i, k] = counts[i-1, k] + new
    options[i, k] = first


def count(i, k):
    if k < 0:
        return 0
    return 1 if k == 0 else counts[min(i, 4*k), k]


def first_count(i, k):
    if i <= 4*k:
        return options[i, k]
    return options[4*k, k] + (i-4*k)*count(i-1, k-1)


lo, hi = D("1.6"), D("1.7")
for _ in range(210):
    a = (lo + hi)/2
    if a*a.ln() - (a-1)*(a-1).ln() < D(3).ln():
        lo = a
    else:
        hi = a
p = 1/a
r = 1-p
tol = D("1e-57")
t = D(".08")
mgf = r*t.exp() + p*(-t*(a-1)).exp()
prev_z, prev_h, prev_t = D(1), D(0), D(1)
cells = {(0, 0)}
overlaps = defaultdict(int)
print("i    total cells   mergers     sqrt(i) Z_i      H_i")
for i in range(1, 17):
    # Grow parity prefixes by their last bit, retaining the state mod 3**k.
    even = {(k, (x * pow(2, -1, 3**k)) % 3**k) for k, x in cells}
    odd = {(k+1, ((3*x + 1) * pow(2, -1, 3**(k+1))) % 3**(k+1)) for k, x in cells}
    common = even & odd
    assert len(even) == len(odd) == len(cells)
    cells = even | odd
    z = h = trans = loss = diff = tilted_loss = D(0)
    for k in range(i+1):
        mass = count(i, k)
        assert mass == sum(j == k for j, _ in cells)
        e = count(i-1, k) + count(i-1, k-1) - mass
        assert e == sum(j == k for j, _ in common)
        overlaps[k] += e
        if k:
            assert overlaps[k] == first_count(i, k) - mass
        w = r**i * (p/r)**k
        x = a*k-i
        z += mass*w
        h += mass*w*x
        loss += e*w
        diff += e*w*x
        trans += mass*w*(-t*x).exp()
        tilted_loss += e*w*(-t*x).exp()
    assert abs(z + loss - prev_z) < tol
    assert abs(h + diff - prev_h) < tol
    assert abs(trans + tilted_loss - mgf*prev_t) < tol
    prev_z, prev_h, prev_t = z, h, trans
    print(f"{i:2d} {len(cells):11d} {len(common):9d}   {D(i).sqrt()*z:13.9f}   {h:12.9f}")
