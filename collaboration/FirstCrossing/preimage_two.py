"""Exact interval and congruence test for TWO short transitions in a cycle."""
from fractions import Fraction as F
import sys
if not __debug__:
    raise RuntimeError("Enable assertions")

N, G = 28*10**18, 2**80-1
scale, low, high = 100000, 75340, 75514


def rows(n, g, lo, hi, unit, use_inverse=True):
    # x -> w -> y. The last rise must peak at or above 2g.
    for a in range(1, g.bit_length()):
        p = 3**a
        peak = (p*g >> a)-1
        for b in range(1, peak.bit_length()):
            top = peak >> b
            if top <= n:
                break
            u = a+b
            for c in range(1, (top+1).bit_length()):
                # x+1 = 2^a t. The condition on w+1 fixes t modulo 2^(b+c).
                t = (1-(1<<b))*pow(p, -1, 1 << (b+c)) % (1 << (b+c))
                if (t << a) > g:
                    continue
                q = 3**c
                peak1 = (q*(top+1) >> c)-1
                den = p*q
                for d in range(1, peak1.bit_length()):
                    if (peak1 >> d) <= n:
                        break
                    v = c+d
                    z = 1 << (u+v)
                    # w=(2^v y - W)/q, x=(z y - X)/den; C=1+X/z.
                    W = q-(1<<c)
                    X = (W << u)+q*(p-(1<<a))
                    lx = lw = ly = n
                    if use_inverse:
                        if b >= 2:
                            lx = 2*n
                        if d >= 2:
                            lw = 2*n
                        if not b % 2:
                            lw = max(lw, 3*n//2)
                        if not d % 2:
                            ly = 3*n//2
                    L = 1+max(ly, (lw*q+W) >> v, (lx*den+X) >> (u+v),
                              n*unit*(z+X)//(hi*z))
                    H = min(g-1, ((g-1)*den+X) >> (u+v),
                            (n*unit*(z+X)-1)//(lo*z))
                    if L > H:
                        continue
                    e = 1
                    while (H+1)*3**e < (2*g+1) << e:
                        e += 1
                    step = den << e
                    residue = ((z+X)*pow(z << e, -1, den) % den << e)-1
                    first = L+(residue-L) % step
                    if first > H:
                        continue
                    count = 1+(H-first)//step
                    for y in (first, first+(count-1)*step):
                        w, r = divmod((y << v)-W, q)
                        x, s = divmod(z*y-X, den)
                        assert r == s == 0 and lx < x < g and lw < w and ly < y < g
                        assert (y+1) % (1 << e) == 0
                        for start, k, l, end in ((x, a, b, w), (w, c, d, y)):
                            assert (start+1) % (2 << k) == 1 << k
                            assert ((start+1) >> k)*3**k == (end << l)+1
                        assert lo*z*y < n*unit*(z+X) < hi*z*y
                    yield a, b, c, d, first, e, count


def pair(x):
    assert x % 2
    a = b = 0
    while x % 2:
        x = (3*x+1)//2
        a += 1
    while not x % 2:
        x //= 2
        b += 1
    return x, a, b


def check_small(n, g, use_inverse):
    # Exact comparisons against forward iteration. Relax the charge window.
    expected = []
    for x in range(n+1+(n%2), g, 2):
        w, a, b = pair(x)
        y, c, d = pair(w)
        if b >= 2:
            q = (x-1)//2
            for _ in range(a+1):
                q = (3*q+1)//2 if q % 2 else q//2
            assert q == w << (b-2)
        if w <= n or not n < y < g:
            continue
        if use_inverse and ((b >= 2 and x <= 2*n) or (d >= 2 and w <= 2*n)
                            or (w % 3 == 2 and 2*w <= 3*n)
                            or (y % 3 == 2 and 2*y <= 3*n)):
            continue
        _, h, _ = pair(y)
        if ((y+1) >> h)*3**h < 2*g+1:
            continue
        C = 1+F(3**c-2**c, 2**(c+d))+F(3**c*(3**a-2**a), 2**(a+b+c+d))
        if F(1, 8) < C*n/y < 2:
            expected.append((a, b, c, d, y))
    got = []
    for a,b,c,d,y,e,m in rows(n,g,1,16,8,use_inverse):
        for j in range(m):
            z = y+j*(3**(a+c) << e)
            _, f, _ = pair(z)
            if ((z+1) >> f)*3**f >= 2*g+1:
                got.append((a,b,c,d,z))
    assert sorted(expected) == sorted(got) and expected
    return len(got)


def verify_bounds():
    A = F(317, 200)
    cap, Q = 3236827081141467829, 4640282259296926456
    assert cap+191*sum(A**j for j in range(78)) < Q
    # Positions 73 through 149 in the long piece have x >= 2^191-1.
    v = F(73,G)+F(77,2**191-1)
    assert F(755117,10**6)-F(153**2,2*N)-(N+1)*v/(1-v) > F(low,scale)
    assert F(755118,10**6)+F(153,N)+F(N+1,2*G+1) < F(high,scale)


if __name__ == "__main__":
    verify_bounds()
    if "--rows" in sys.argv:
        for record in rows(N, G, low, high, scale):
            print(*record)
    else:
        for n,g in ((256,4095),(8192,32767),(131072,393215)):
            print("controls",n,g,check_small(n,g,False),check_small(n,g,True))
