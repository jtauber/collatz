"""Check adaptive gap recovery on actual mergers and (G5)'s change of law."""
from collections import defaultdict


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def code(x, n):
    w = 0
    for j in range(n):
        w |= (x & 1) << j
        x = step(x)
    return w, x


def invert(w, n):
    # Recover the starting residue by reversing the prescribed bits.
    x = 0
    for i in reversed(range(n)):
        b = w >> i & 1
        x = (2*x-b)*pow(1+2*b, -1, 1 << (n-i)) % (1 << (n-i))
    return x


def recover(n, k, x, y):
    _, left = code(x, n)
    _, right = code(y, n)
    y += ((left-right)//3**k) << n
    checked = rounds = r = skip = 0
    for j in range(n):
        if r == 0:
            g = y-x
            assert g != 0
            width = abs(g).bit_length()+1
            if j+width <= n:
                a = code(x, width)[0]
                mask = a ^ code(y, width)[0]
                assert mask
                z = invert(a ^ mask, width)-invert(a, width)
                assert ((z+(1 << (width-1))) % (1 << width))-(1 << (width-1)) == g
                checked += 1
                if j >= skip:
                    rounds += 1
                    skip = j+width
        r += (y & 1)-(x & 1)
        x, y = step(x), step(y)
    assert r == 0 and x == y
    return checked, rounds


print("n  pairings   recovered_cuts   two_or_more_observations")
for n in range(2, 15):
    arms = defaultdict(lambda: ([], []))
    for x in range(1 << n):
        w, z = code(x, n)
        k = w.bit_count()
        arms[k, z % 3**k][w >> (n-1)].append(x)
    total = checks = twice = 0
    for (k, _), (left, right) in arms.items():
        for x in left:
            for y in right:
                a, b = recover(n, k, x, y)
                total += 1
                checks += a
                twice += b >= 2
    print(f'{n:2d} {total:9d} {checks:16d} {twice:26d}')

# p=2/3. At disagreements, the exponential martingale changes the
# next-bit probability to 1/2. Test the conditional sums at EVERY prefix.
nodes = 0
for g in range(-12, 13):
    if not g:
        continue
    for n in range(1, 11):
        sums = defaultdict(int)
        for x in range(1 << n):
            a, b = code(x, n)[0], code(x+g, n)[0]
            prod = 1
            for j in reversed(range(n)):
                prod *= 3 if (a ^ b) >> j & 1 else (4 if a >> j & 1 else 2)
                sums[j, a % (1 << j)] += prod
        for (j, _), v in sums.items():
            assert v == 6**(n-j)
            nodes += 1
print('conditional sums', nodes)
