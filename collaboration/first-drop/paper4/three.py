"""Finite checks for three.md. No floating point or third-party modules."""
from collections import Counter


def require(value, label):
    if not value:
        raise ArithmeticError(label)


def powers(K):
    # f[b] = floor(log_2(3^b)), including b=0.
    f = [0]
    power = 1
    records = []
    best = None
    for b in range(1, K+1):
        power *= 3
        j = power.bit_length()-1
        f.append(j)
        # Compare distances to nearest integers by exponentiating base 2.
        if power*power < 1 << (2*j+1):
            num, den = power, 1 << j
        else:
            num, den = 1 << (j+1), power
        if best is None or num*best[1] < best[0]*den:
            best = num, den
            records.append(b)
    return f, [j-b for b, j in enumerate(f)], records


def odd_rows(stop):
    # Truncated Pascal recursion, with bit b the parity at weight b.
    c, row = [0], [1]
    power = 1
    b = 0
    for r in range(1, stop+1):
        if power < 1 << r:
            b += 1
            power *= 3
        c.append(b)
        row.append((row[-1] ^ (row[-1] << 1)) & (-1 << b))
    return c, row


def linear_power(d):
    # (1+x)^d in F_2[x].
    p = 1
    while d:
        lsb = d & -d
        p ^= p << lsb
        d -= lsb
    return p


def check_kernel(B, q, d, a):
    # Put U in [-l,1-u), V in [0,1). A fractional phase at i
    # qualifies for U if it is < beta or >= 3 beta - 1.
    P = 1
    for b in range(B):
        if a[b]:
            P ^= linear_power(d[b]+1) << b
    cols = []
    for i in range(q):
        if i == 0 or d[i] > d[i-1]:
            j = d[i]
        elif i >= 3 and d[i]-d[i-3] == 1:
            j = d[i]+1
        else:
            continue
        v = P << i
        for bit in range(j.bit_length()):
            if (j >> bit) & 1:
                v ^= v << (1 << bit)
        cols.append(v)
    nu = len(cols)
    cols.extend(linear_power(d[i]+1) << i for i in range(B+q))
    base = {}
    for v in cols:
        while v:
            lead = v.bit_length()
            if lead not in base:
                base[lead] = v
                break
            v ^= base[lead]
    require(len(cols) > len(base), "nontrivial kernel")
    return nu, len(cols)-len(base)


def direct(n, L, ell):
    # Literal trajectories, including the actual first drop. The earliest
    # bit of the suffix is the most significant in this representation.
    k = c[n]
    b = k-1-ell
    pad = ((1 << b)-1) << (L-b)
    targets = (pad | 2, pad | 1)
    Q, B = 1 << (n+3), 1 << n
    signs = [[0]*Q for _ in range(2)]
    for residue in range(Q):
        x = y = (1 << 20) + residue
        a = bits = 0
        for r in range(1, n+4):
            odd = y & 1
            if r <= n:
                a += odd
                if r > n-L:
                    bits = (bits << 1) + odd
            y = (3*y+1)//2 if odd else y//2
            if y < x:
                break
        if r > n and a == k and bits in targets:
            signs[targets.index(bits)][residue] = 1 if y < x else -1
    require(all(sum(line) == 0 for line in signs), "signed population")
    totals = []
    for multiplier in (1, 3, 5, 7):
        W = B*multiplier
        u, v = signs
        left, right = sum(u[:W]), sum(v[:W])
        gain = 0
        for x in range(Q):
            require((left & right) & 1, "both odd")
            gain += left*right < 0
            j = (x+W) % Q
            left += u[j]-u[x]
            right += v[j]-v[x]
        require(16*gain >= Q, "at least one in sixteen")
        totals.append(gain)
    print("n L ell period disagreements for widths B,3B,5B,7B", n, L, ell, Q, *totals)


if __name__ == "__main__":
    require(3**41 < 2**65, "slope for ceiling term")
    require(749*1681 + 1484*164*48 < 164*48*1681, "room for all moves")
    K = 2048
    f, d, records = powers(K+12)
    c, row = odd_rows(f[K]+12)
    odd = lambda m, b: (row[m] >> b) & 1
    a = [odd(f[b], b) for b in range(K+1)]
    identity = 0
    instances = Counter()
    two = []
    three = []
    small = set()
    for b in range(K+1):
        m = f[b]
        require(c[m] == b and c[m+1] == b+1, "last date")
        if a[b]:
            identity ^= linear_power(d[b]+1) << b
        if m < 4:
            continue
        n = m+1
        if c[n+1] == c[n] and c[n+3] == c[n]+2:
            require(d[b+1] == d[b]+1 and d[b+2] == d[b]+1, "two-bit phase")
            short = odd(m-1, b)
            require(short == a[b] ^ ((d[b] == d[b-1])*a[b-1]), "two-bit test")
            if short:
                two.append(n)
        if not a[b]:
            continue
        n = next(n for n in range(m+1, m+5)
                 if c[n+1] == c[n] and c[n+3] == c[n]+2)
        k = c[n]
        r = n-m
        instances[r] += 1
        require(k-b == (0, 1, 2, 2, 3)[r], "count")
        require((r == 4) == (d[b+3] == d[b]+2 and d[b+1] == d[b]),
                "exceptional phase")
        L = 4 if r == 4 else 3
        if L == 3:
            three.append((b, n))
        choices = (b-1, b) if r == 1 else (b,)
        ell = next(j for j in choices if odd(n-L, j))
        need = k-1-ell
        require(0 <= need <= L-2, "padding")
        for ending in ((1,0), (0,1)):
            bits = (1,)*need + (0,)*(L-need-2) + ending
            require(all(ell+sum(bits[:i]) >= c[n-L+i] for i in range(1,L+1)),
                    "positivity")
        if n <= 13:
            small.add((n,L,ell))
    require(identity % (1 << (K+1)) == 1, "generating function")
    print("Identity through degree", K)
    print("Odd rows by n-m", sorted(instances.items()))
    print("Distinct dates certified by the three-bit construction", len(set(n for b,n in three)))
    print("Dates passing the separate two-bit parity test", len(two))
    print("First ten of the latter", two[:10])
    last = 0
    for X in range(10, f[K]+3):
        R = X-3
        while f[last+1] < R:
            last += 1
        b = last
        while not a[b]:
            b -= 1
        require(c[R]-1 <= f[b] < R, "most recent deletion")
        n = next(n for n in range(f[b]+1, f[b]+5)
                 if c[n+1] == c[n] and c[n+3] == c[n]+2)
        require(c[R] <= n <= X, "four-bit coverage")
    print("Four-bit recurrence checked for X from 10 to", f[K]+2)
    for B in (4, 12, 41, 100):
        q = next(q for q in records if q >= 4*B+32)
        nu, nullity = check_kernel(B,q,d,a)
        b, n = next((b,n) for b,n in three if b >= B)
        require(b <= q*q, "quantitative witness")
        print("B q dimension_U nullity first_b date", B, q, nu, nullity, b, n)
    for case in sorted(small):
        direct(*case)
    print("PASS")
