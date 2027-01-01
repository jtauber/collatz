"""First crossing at 152 rises. Exact bounds and the two-low-start test."""
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run without -O")

src = run_path(str(Path(__file__).with_name("comparisons.py")))
N, A, D1, D3, D4, extend, check, l2, h2, l3, h3 = (
    src[k] for k in "N A D1 D3 D4 extend check l2 h2 l3 h3".split())
B, high = 200000000, 2**80-1
p, q = 6724555128221608268, 4242721909926539673
P, Q = 7354673373747273033, 4640282259296926456
M = 67*N//50
lo, hi = F(7516,10000), F(75514,100000)


def margins():
    assert 3**200*(N+1)**200 < 2**317*N**200
    assert (8+F(133*152,10))*sum(A**i for i in range(152)) < 2**150
    assert 152*153 < N and 3*N < 2**67
    assert F(152*2**81,2**90-1) < 1 and 107*90*sum(A**i for i in range(46)) < D1[2]
    overhead = F(152*N,high)
    assert overhead < F(4,1000)
    print("bound D p q P Q floor(1000 times lower bound)")
    check("initial",2**150,2**191-1,152)
    check("high",extend(D1,151)+B,high,107)
    check("short",D1[2],high,152)
    cap = extend(D3,151)+B+extend(D4,76)
    check("one-two",cap,N,F(755,1000))
    check("three",extend(D3,149)+B+2*extend(D4,76),N,F(4247,1000))
    check("cut",extend(D3,144)+B+7*extend(D4,76),N,50)
    check("last",D3[2]+10*extend(D4,76),N,152)
    assert P*q-Q*p == 1 and cap < min(q+Q,2*Q)
    eps = F(10,N)
    assert F(755117,10**6) < N*(P*l2-Q*h3) < N*(P*h2-Q*l3) < F(755118,10**6)
    assert N*(q*l3-p*h2) > 3
    assert N*(P*l2-Q*h3) - F(150*N,high) - eps > lo
    assert N*(P*h2-Q*l3) + F(2,3)**28 + eps < hi
    assert (F(755,1000)-overhead-eps)*M > N
    assert M+1 < 2**66 and 3**27*(M+1) < high*2**28
    assert 2*3**65 < 2**(65+40)


def equal_endpoint():
    # m=n with 2^66 <= n and two low starts.
    assert 2*2**66 > 3*N
    assert (F(755117,10**6)-F(150*N,high))*2**66/N > F(198,100)
    assert 2/(F(755,1000)-F(4,1000))*F(100,98)<3
    assert 3*N+1 < 2**67 and (3*N+1)*3**25 < high*2**26
    assert 2*3**66 < 2**(66+41)
    pairs=[]
    for a in range(1,67):
        power = 3**a
        for b in range(1,41):
            R = F(power,2**(a+b))
            charge = min(1,R)*(1-F(2,3)**a)+min(1,1/R)
            if charge+F(2,N) < F(198,100):
                continue
            t = ((2**b-1)*pow(2**(26+b),-1,power)) % power
            assert t*2**26-1 >= 3*N
            pairs.append((a,b))
    print("equal endpoint pairs",pairs)


def test(h):
    rows = total = kept = longest = max_d = full = 0
    for a in range(1,66):
        power = 3**a
        for b in range(1,40):
            R = F(power,2**(a+b))
            if not F(1,2) < R < 2:
                continue
            coeff = R*(1-F(2,3)**a) if h else 1-F(1,2**b)
            # Strict lower and relaxed upper endpoints for w1.
            left = max(N+1,int(N*coeff/hi)+1)
            right = min(M,int(N*coeff/lo))
            # w1=-1 (mod 2^28),  2^b(w1+h)+1=0 (mod 3^a)
            t = ((1-h)*2**b-1)*pow(2**(28+b),-1,power) % power
            step = power*2**28
            first = left+((t*2**28-1-left) % step)
            if first > right:
                continue
            rows += 1
            for w1 in range(first,right+1,step):
                total += 1
                mult, rem = divmod(((w1+h)<<b)+1,power)
                assert rem == 0 and mult%2 and (w1+1)%2**28 == 0
                w0 = (mult<<a)-1
                if not N < w0 <= M or (w1 <= w0 if h == 0 else w0 <= w1):
                    continue
                kept += 1
                x, d = w1, a
                for j in range(1,152):
                    # Only the length of the last rise is needed.
                    u = x+1
                    length = (u & -u).bit_length()-1
                    assert length > 0
                    d += length
                    if j == 151:
                        full += 1
                        assert d < Q
                        break
                    y = (u >> length)*3**length - 1
                    x = y//(y & -y)
                    if x < high:
                        break
                longest, max_d = max(longest,j), max(max_d,d)
    print(h,rows,total,kept,longest,max_d,full,flush=True)


if __name__ == "__main__":
    margins()
    equal_endpoint()
    print("position progressions candidates ordered longest max_d full")
    test(0)
    test(1)
    print("PASS: no two-low failure")
