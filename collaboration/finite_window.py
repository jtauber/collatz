"""An integer certificate for the finite continuation estimate in FiniteWindow.md.

Use Python 3.9+. Every inequality used in the computation rounds outwards,
or has an explicit common error allowance in the accompanying proof.
"""
from math import isqrt
from effective_audit import check, endpoints, passes

BITS = 72
S = 1 << BITS
MASK = (1 << 12)-1
ERR = S >> 34


def mul(z, w):
    x, y = z
    a, b = w
    return (x*a-y*b) >> BITS, (x*b+y*a) >> BITS


def tables():
    """Powers of exp(2*pi*i/2**depth) at four successive precisions."""
    out = []
    A = S*S
    cos = 0  # depth 2
    for depth in range(3, 49):
        sin = isqrt(A*(A-cos)//2)
        cos = isqrt(A*(A+cos)//2)
        if depth % 12 == 0:
            step = cos//S, sin//S
            row = [(S, 0)]
            for _ in range(MASK):
                row.append(mul(row[-1], step))
            out.append(row)
    return out


T1, T2, T3, T4 = tables()


def phase(residue, modulus):
    u = (residue << 48)//modulus
    return mul(mul(T1[u >> 36], T2[(u >> 24) & MASK]),
               mul(T3[(u >> 12) & MASK], T4[u & MASK]))


def data(n, t):
    """Prefix frequencies, numbers of prefixes and their free suffix counts."""
    check(n >= 128 and 2 <= t < n, "parameters")
    cut = 2*(n//12+1)
    check(cut <= 128, "precision budget")
    steps = set(endpoints(n))
    powers = [3**k for k in range(n+2)]
    lower = [next(k for k in range(i+1) if passes(n, i, powers[k]))
             if i in steps else 0 for i in range(n+1)]
    prefixes = [1]
    units = []
    inv = pow(2, -n-t, powers[cut])
    for i in range(cut):
        units.append([((inv << i) % powers[k+1], powers[k+1]) for k in range(i+1)])
        nxt = [0]*(i+2)
        for k, v in enumerate(prefixes):
            nxt[k] += v
            nxt[k+1] += v
        nxt[:lower[i+1]] = [0]*lower[i+1]
        prefixes = nxt
    suffixes = [1]*(n+1)
    for i in range(n, cut, -1):
        suffixes[:lower[i]] = [0]*lower[i]
        suffixes = [x+y for x, y in zip(suffixes, suffixes[1:])]
    total = sum(v*w for v, w in zip(prefixes, suffixes))
    return units, lower, prefixes, suffixes, total, lower[n]


def frequency(h, units, lower, prefixes, suffixes):
    """Upper bound for S times the sum over final weights of absolute sums."""
    row = [(S, 0)]
    for i, factors in enumerate(units):
        nxt = row+[(0, 0)]
        for k, z in enumerate(row):
            if z == (0, 0):
                continue
            u, m = factors[k]
            x, y = mul(z, phase(h*u % m, m))
            a, b = nxt[k+1]
            nxt[k+1] = a+x, b+y
        nxt[:lower[i+1]] = [(0, 0)]*lower[i+1]
        row = nxt
    return sum((isqrt(x*x+y*y)+1+ERR*v)*w
               for (x, y), v, w in zip(row, prefixes, suffixes))


def bound(n, t, K=4096, padding=3, degree=65535):
    H = 2**t
    check(K >= 4*H*padding and padding >= 1, "kernel length")
    units, lower, prefixes, suffixes, total, kmin = data(n, t)
    check(2*K-2 <= degree <= 65535, "Fourier degree")
    spectral = maximum = 0
    for h in range(1, degree+1):
        scaled = frequency(h, units, lower, prefixes, suffixes)
        if h <= 2*K-2:
            spectral += scaled
        maximum = max(maximum, scaled)
        if h % 8192 == 0:
            print("checked", h, flush=True)
    # Convolution of a padded interval with a positive quartic kernel.
    def cap(labels, r):
        # Consecutive labels in gamma, considered cyclically.
        check(1 <= labels < H and r > 0, "arc")
        beta = 16*r**3
        d = 2**kmin
        check(K*(labels*d+1)+2*r*H*d <= K*H*d, "padded width")
        num = beta*(K*(labels*d+1)+2*r*H*d)*(S*total+2*spectral)
        den = (beta-1)*K*H*S*d
        return min(total, (num+den-1)//den)

    hi = cap(1, padding)
    lo = total-cap(H-1, padding+1)
    print(f"n={n} t={t} K={K} padding={padding} cut={len(units)} kmin={kmin}")
    print("survivors", total)
    print("scaled sum at positive frequencies", spectral)
    print("arbitrary translate lower and upper ppm",
          10**6*lo//total, (10**6*hi+total-1)//total)
    # Selberg majorant. Twice the positive coefficient sum is <= 12.
    d = 2**kmin
    den = H*d*(degree+1)*S

    def selberg(labels):
        num = ((labels*d+1)*(degree+1)+H*d)*S*total
        num += 12*maximum*H*d*(degree+1)
        return (num+den-1)//den

    tight_lo = total-selberg(H-1)
    tight_hi = selberg(1)
    print("maximum scaled absolute sum", maximum)
    print("Selberg bounds in parts per billion",
          10**9*tight_lo//total, (10**9*tight_hi+total-1)//total)
    return lo, hi, tight_lo, tight_hi, total


if __name__ == "__main__":
    lo, hi, tight_lo, tight_hi, total = bound(512, 5)
    check(10**6*max(total-32*tight_lo, 32*tight_hi-total) < 32*16*total, "within 16 ppm")
    check(1000*hi < 33*total and 1000*lo > 28*total, "2.8 to 3.3 percent")
