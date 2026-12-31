"""Walk complete witnesses and reconstruct every comparison at small horizons.

No extra packages. Run beside certificate.py with python3 -B examples.py.
This verifies trajectories, not the unknown absolute votes.
"""

from functools import lru_cache
from certificate import HEAD, UP, DOWN, walk, safe, need, corrections


def schedule(N, fast=0):
    """Return all suffix blocks except for the final three zeros."""
    a, d = (3**12)**3, (1 << 19)**3
    blocks = [(19, 12)]*3
    p, q = 3**(12*fast), 1 << (18*fast)
    extra = (8*N*q+5*p-1)//(5*p)
    if fast and 2*p >= N*q:
        extra = 0
    for _ in range(extra):
        s, f = (16, 10) if a*3**10 >= d << 16 else (19, 12)
        a *= 3**f
        d <<= s
        need(d <= a and 8*a < 9*d, "slope invariant")
        blocks.append((s, f))
    return blocks+[(18, 12)]*fast


@lru_cache(None)
def tables(s, f):
    values = corrections(s, f, {19: 5, 16: 4, 18: 16}[s])
    d, p = 1 << s, 3**f
    if s == 18:
        values = [c for c in values if c <= 16*p]
    low = {}
    for value in values:
        key = value % p
        low[key] = min(value, low.get(key, value))
    return {a % d: a for a in values}, low, sorted(values, reverse=True)


def seeds():
    pairs = {9: []}
    by_residue, _, _ = tables(19, 12)
    d, p = 1 << 19, 3**12
    for _ in range(3):
        layer = {}
        for gap, path in pairs.items():
            for a in by_residue.values():
                b = by_residue.get((a-gap*p) % d)
                if b is not None:
                    new = (gap*p+b-a)//d
                    layer.setdefault(new, path+[(a, b)])
        pairs = layer
    return pairs


@lru_cache(None)
def back(s, f, target):
    """An actual directed edge from the difference cover."""
    d, p = 1 << s, 3**f
    _, low, values = tables(s, f)
    for b in values:
        a = low.get((b-d*abs(target)) % p)
        if a is None or 2*(b-a) < d*{19: 6, 16: 3, 18: -16}[s]:
            continue
        if target < 0:
            a, b = b, a
        start, rem = divmod(d*target-b+a, p)
        need(rem == 0, "integer predecessor")
        return start, (a, b)
    raise ArithmeticError("no backwards link")


def join(lower, blocks):
    """Build the lower path from its block residues, starting at its output."""
    x, modulus = 0, 1
    for s, f, u in reversed(blocks):
        v, weight, _ = walk(u, s)
        need(weight == f, "block weight")
        t = ((x-v)*pow(3, -f, modulus)) % modulus
        x = u + (t << s)
        modulus <<= s
    v = walk(HEAD+4, 102)[0]
    return HEAD + ((((x-v)*pow(3, -65, modulus)) % modulus) << 102) + lower*modulus*(1 << 102)


def prefix(m, u):
    p, q = 8*u-5*m-74, 12*m-19*u+75
    need(p >= 1 and q >= 0, "block counts")
    blocks = [(11, 7, UP[i % 4]) for i in range(64)]
    blocks += [(19, 12, (456915, 109822)[i % 2]) for i in range(p)]
    blocks += [(8, 5, DOWN[i % 2]) for i in range(q)]
    need(102+sum(b[0] for b in blocks) == m, "total hidden length")
    x = join(0, blocks)
    marks = []
    for delta in (0, 4, 12):
        y, a, word = walk(x+delta, m)
        need(safe(word) and a == u, "actual prefix")
        marks.append(y)
    need(marks[0] == marks[2] == marks[1]+9, "actual output order")
    return x, marks[1]


def run(h, m, j, initial, fast=0):
    N = 1 << h
    blocks = schedule(N, fast)
    numer, denom = 3**(12*fast), 1 << (18*fast)
    need(numer <= 3**j*denom, "count pays for expansion")
    # j - floor(log_3(numer/denom)) <= floor(m/1600) is exact here,
    # since j and the right hand side are integers.
    need(m >= 1600 and numer*3**(m//1600) >= 3**j*denom, "reserve")
    L = 3+sum(s for s, _ in blocks)
    r = sum(f for _, f in blocks)
    n = m+L
    k = next(i for i in range(n*63//100, n+1) if 3**i >= 1 << n)+j
    u = k-r
    base, y = prefix(m, u)
    d = 1 << L
    inverse = pow(3, -u, d*N)
    for target in range(-N//2, N//2):
        prev, trail = target*8, []
        for s, f in reversed(blocks[3:]):
            prev, ab = back(s, f, prev)
            trail.append(ab)
        chain = initial[prev]+list(reversed(trail))
        need(len(chain) == len(blocks), "number of paired blocks")
        A = B = t = 0
        for (s, f), (a, b) in zip(blocks, chain):
            A, B = A*3**f+(a << t), B*3**f+(b << t)
            t += s
        need(3**r*9+B-A == d*target, "gap equation")
        low = (-A*pow(3, -r, d*N)) % (d*N)
        v = (low-y)*inverse % (d*N)
        x = base+(v << m)
        # Re-evaluate the suffix on the actual lifted outputs, with high
        # multiples of d*N discarded. Both have the correct prefix count.
        z = (y+3**u*v) % (d*N)
        endpoints = []
        for start in (z, z+9):
            end, weight, bits = walk(start, L)
            need(weight == r, "suffix weight")
            t, p = 1, 1
            for bit in reversed(bits):
                p *= 3**bit
                t *= 2
                need(p <= (3**j)*t, "right barrier")
            endpoints.append(end)
        need(endpoints[1]-endpoints[0] == target, "actual terminal gap")
        if target == -N//2:
            # One full n-step direct walk, start to finish, on all three.
            actual = []
            for delta in (0, 4, 12):
                end, a, bits = walk(x+delta, n)
                need(a == k and safe(bits), "direct n-step barrier")
                actual.append(end)
            need(actual[0] == actual[2] == actual[1]+target, "direct n-step gaps")
    print(h, N, L, r, m, n, k, j, 69*u-43*m-579, N)


if __name__ == "__main__":
    initial = seeds()
    print("h N L r m n k excess log2-block-bound gaps-tested")
    for h in range(1, 7):
        run(h, 1600, 0, initial)
    run(4, 6400, 4, initial)
    run(6, 19000, 0, initial)
    print("Expanding tails, varying excess")
    for h, fast in [(5, 1), (6, 3), (6, 5), (8, 8), (10, 10)]:
        j = next(q for q in range(fast+1) if 3**(12*fast) <= 3**q << (18*fast))
        run(h, 1600, j, initial, fast)
    print("PASS. Reconstructed suffix links and end-to-end trajectories.")
