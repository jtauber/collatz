"""Run with python3 rotation244.py. Calculations of logs are diagnostic only."""
from collections import Counter
from math import expm1, log, log1p


def numerator(w, L):
    n = 0
    for i in range(L):
        if (w >> i) & 1:
            n = 3*n+2**i
    return n


def decode(n, k, L):
    w = 0
    for i in range(L):
        if n % 2:
            k -= 1
            assert k >= 0
            n -= 3**k
            w |= 1 << i
        n //= 2
    assert k == n == 0
    return w


def audit(L):
    hist, cone = Counter(), Counter()
    nums = [numerator(w,L) for w in range(2**L)]
    for w in range(1,2**L):
        k, n = w.bit_count(), nums[w]
        assert decode(n,k,L) == w
        D = 2**L-3**k
        r = n % abs(D)
        hist[k,r] += 1
        cone[k,r] += w % 2
        # The product of (3*N_i+D)/(3*N_i) is exactly 2^L/3^k.
        a = b = 1
        s, v = 0, w
        small = n
        for i in range(L):
            cur = nums[v]
            assert (2**i*cur-3**s*r) % D == 0
            if v % 2:
                s += 1
                small = min(small, cur)
                a *= 3*cur+D
                b *= 3*cur
            v = (v >> 1) | ((v % 2) << (L-1))
        assert s == k and w == v and a*3**k == b*2**L
        G = abs(L*log(2)-k*log(3))
        assert small/abs(D) <= (1+1e-10)/(-3*expm1(-G/k))
    for (k,r), m in hist.items():
        G = abs(L*log(2)-k*log(3))
        assert m <= L*k*(1-1/(3*expm1(-G/k)))
        assert m <= 2*L*k*(1+(1+log1p(2*k/G))/G)
    maxima = lambda h: [max((m for (k,r),m in h.items() if (2**L>3**k)==flag), default=0)
                        for flag in (True,False)]
    print(L, len(nums)-1, *maxima(hist), *maxima(cone))


if __name__ == "__main__":
    print("L tested all_positive all_negative cone_positive cone_negative")
    for L in range(1,17):
        audit(L)
    print("PASS")
