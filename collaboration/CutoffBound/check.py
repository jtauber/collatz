"""Backward check of bound.md. Only integers and rational numbers."""
from bisect import bisect_left
from fractions import Fraction as F
from pathlib import Path

H, K, D, P, L = 2**38, 7, 512, 4096, 330
# Units for grid entries are K / D. Locate a successor by binary search.
grid = [(D + i % D) * 2**(i // D) for i in range(D*L+1)]
assert all(x < y for x, y in zip(grid, grid[1:]))


def next_odd(num, den):
    # Input z = num / den in the unscaled units of bound.md.
    a = (3*H+1)*(num+den)*D
    b = 2*H*den*K
    return bisect_left(grid, -(-a//b))


first = [next_odd(j*K, P) for j in range(1, P+1)]
assert 0 in first and max(first) <= D
odd = [0] + [next_odd(v*K, D) for v in grid[1:-D]]
assert all(i < v <= i+D for i, v in enumerate(odd) if i)
assert all(grid[i] == 2*grid[i-D] for i in range(D+1, len(grid)))


def backward():
    # Scores per rank in units 2^(h-L) at height h. The last score includes
    # both the immediate 1 and the unrounded tail allowance of bound.md.
    a = [0] + [1 + 500 * 2**((i+3*D-1)//(3*D)) for i in range(1, len(grid))]
    for h in range(L-1, 0, -1):
        pay = 2**(L-h) if h >= 34 else 0
        b = [0] + [pay+a[odd[i]] for i in range(1, D+1)]
        b.extend(pay+a[odd[i]]+a[i-D] for i in range(D+1, h*D+1))
        a = b
    return F(K*sum(a[i] for i in first), P*2**L)


def small(h):
    # One residue per binary word. Recover exact minimum initial z by
    # solving the unrounded inequalities from the last step back.
    limits = {}
    for x in range(2**h, 2**(h+1)):
        bits = []
        for j in range(h):
            bits.append(x % 2)
            x = (3*x+1)//2 if bits[-1] else x//2
        u = F(K)
        for j in reversed(range(h)):
            u = F(2*H, 3*H+1)*u-1 if bits[j] else 2*u
            u = max(u, K if j else 0)
        limits[tuple(bits)] = max(0, K-u)
    assert len(limits) == 2**h
    # Compute rounded minimum live bin for each word independently.
    for bits, length in limits.items():
        rank = 1
        for bit in reversed(bits[1:]):
            rank = bisect_left(odd, rank) if bit else rank+D
        count = P-bisect_left(first, rank) if bits[0] else 0
        assert F(count*K, P) >= length
    return len(limits)


print('Word/residue and unrounded length comparisons:', sum(small(h) for h in range(1, 13)))
value = backward()
# Compare to the FORWARD result exactly, not just its printed decimal.
import runpy
forward = runpy.run_path(str(Path(__file__).with_name('product.py')))
shell, partial, tail, ends, bound = forward['certificate']()
assert value == partial + tail
fac = max(sum(F(1, j) for j in range(16, 32) if (j+r) % 3) for r in range(3))
total = (fac*value + F(8*37, H))/3
assert total == bound and total < F(147, 1000)
print('Backward total equals forward partial plus tail exactly.')
print('Log bound times 10^12 rounded up:', -(-total*10**12//1))
