"""Run with python3 prefix543.py. No dependencies."""
from collections import Counter
from math import comb, log


def certify(l, q, a, b):
    # For s=a/1000, r=b/1000, enclose q^(-a/b) above by x/D.
    def test(b, power):
        D = 10**12
        lo, hi = 0, D
        v, w = q**a, D**b
        while hi - lo > 1:
            x = (lo + hi) // 2
            if x**b * v > w:
                hi = x
            else:
                lo = x
        assert hi**b * v > w
        assert (D + (l-1)*hi)**b < w*l**power
    test(1000, 1000-a)   # rho(a/1000)<1
    test(b, 1000)        # (P1) with s decreased to a/1000
    def root(f, right):
        left = 0.
        for _ in range(60):
            mid = (left+right)/2
            if f(mid) < 0:
                left = mid
            else:
                right = mid
        return right
    f = lambda s: log(1+(l-1)*q**(-s))
    star = root(lambda s: f(s)+(s-1)*log(l), 1.)
    ceiling = star/(1-star)
    bound = root(lambda d: (1+d)*f(star/(1+d))-log(l), ceiling)
    print(f"{l=} {q=}  s*={star:.9f}  delta0={bound:.9f}  ceiling={ceiling:.9f}"
          f"  integer check s={a}/1000 delta={b-1000}/1000 PASS")


def check(l, q, n):
    def orbit(x, j):
        k = num = 0
        for i in range(j):
            m = q if x % l else 1
            d = (-m*x) % l
            num = m*num+d*l**i
            x = (m*x+d)//l
            k += (m > 1)
        return x, k, num  # numerator for W with denominator q^k
    count, weights = Counter(), Counter()
    for x in range(1, l**n):
        y, K, w = orbit(x, n)
        assert y*l**n == x*q**K+w and w*q <= (l**n-1)*q**K
        h = sum(w >= l**i*q**K for i in range(1, n+1))
        u = sum(x < l**i for i in range(n))
        z, k, v = orbit(x, h)
        out, t, e = orbit(z, n-h)
        assert out == y and k+t == K and w == v*q**t+l**h*e
        if w >= q**K:
            assert q*e >= (q-1)*q**K
        count[u,h,k,y,K] += 1
        weights[u,h,k,y] |= 1 << K
    for (u,h,k,y,K), a in count.items():
        assert a <= l*comb(h,k)*(l-1)**k
    for (u,h,k,y), mask in weights.items():
        assert q**(mask.bit_length()-(mask & -mask).bit_length()) <= l+l**(h+1)
    print(f"{l=} {q=} {n=} starts={l**n-1} groups={len(count)} PASS")


if __name__ == "__main__":
    for row in [(2,5,349,1360), (2,7,626,1720), (3,7,441,1460)]:
        certify(*row)
        check(*row[:2], 15 if row[0]==2 else 9)
