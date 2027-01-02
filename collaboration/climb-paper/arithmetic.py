"""Independent arithmetic checks for the climbs manuscript.

No Lean dependencies. These checks do not replace the exhaustive
certificates, the earlier pair rows, or the compiled Lean proofs.
"""
from fractions import Fraction as F
from itertools import accumulate
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Enable assertions")


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def five(x):
    assert x > 0 and x & 1
    rises, falls = [], []
    for _ in range(5):
        a = l = 0
        while x & 1:
            x = step(x)
            a += 1
        while not x & 1:
            x //= 2
            l += 1
        rises.append(a)
        falls.append(l)
    return rises, falls


def check_split(x):
    original, _ = five(x)
    moved = (original[0]-1) % 4
    z = x
    for _ in range(moved):
        z = step(z)
    rises, falls = five(z)
    s = list(accumulate(rises))
    f = [0] + list(accumulate(falls))
    assert s[0] % 4 == 1 and sum(original) == s[4]+moved
    assert (z+1)*2**moved == (x+1)*3**moved
    for _ in range(moved):
        assert (z+1) % 3 == 0
        z = 2*((z+1)//3)-1
    assert z == x
    z = (x+1)*3**moved//2**moved-1
    M = 2**(s[4]+f[4])
    terms = [2**(s[i]+f[i])*pow(3,-s[i],M)*(1-2**falls[i])
             for i in range(4)]
    assert (sum(terms)-z-1) % M == 0
    k = s[4]+2
    b = f[2]
    base = (sum(terms[:2])-1) % 2**(k+b)
    suffix = ((sum(terms[2:])//2**b) % 2**k)
    assert z % 2**b == base % 2**b
    assert z//2**b % 2**k == (base//2**b+suffix) % 2**k
    return sum(original)


def witnesses():
    for x in range(1, 2**16, 2):
        check_split(x)
    print("checked split and restoration on 32768 small starts")
    witness = 0x2d3ab4a7ab7e4bf2556fc9dbfffffff
    assert witness < 2**122 and check_split(witness) == 145
    assert five(witness)[0] == [30, 72, 28, 14, 1]
    cases = (
        0x3e62e2e6e203f7dc871e3b57a87538958b5b3762e7fffffffff,
        0x2d6687d3e6014ba5b6ebe27b6d6a1a529d3afddd0ffffffffff,
        0xa777432f04f9e0b695006471d7d829ffffffffffffffffffff,
        0x14eee865e09f3c16d2a00c8e3afb053ffffffffffffffffffff,
    )
    print("start, bits, rises, falls through fourth, total odd, first hit")
    for x, expected in zip((witness,)+cases, (1033,1952,1579,2073,2074)):
        assert x < 2**202
        rises, falls = five(x)
        assert check_split(x) == sum(rises)
        assert x == witness or sum(rises) > 225
        y = x
        for t in range(4096):
            if y == 1:
                break
            y = step(y)
        assert t == expected and y == 1
        print(hex(x), x.bit_length(), *rises, '/', *falls[:4], '/', sum(rises), t)


def new_height(h, odd, climbs):
    return h + 179*odd - 305*climbs


def plans():
    assert 3**306 < 2**485
    assert (1536+1)**306 < 2*1536**306
    tail = [(333,4,354), (532,4,554), (852,4,879)]
    for initial in ([(125,4,144),(203,4,223)],
                    [(122,5,145),(203,4,223)],
                    [(122,5,145),(202,5,225)],
                    [(122,5,145),(202,5,225),(329,5,356)]):
        h, a, price = 306*122, 0, 0
        print("B, climbs, price, entry, slack, exit")
        for B, r, P in initial + (tail if len(initial)==2 else tail[1:]):
            slack = 306*B-h
            assert slack >= 0
            h1 = new_height(h,P,r)
            print(B,r,P,h,slack,h1)
            h, a, price = h1, a+r, price+P
        assert h <= 440953 and price <= 2288
        print("totals", a, price, h, "shift", a+13)
    for P in [225,226,227]:
        h = new_height(new_height(61762,P,5),354,4)
        print("price and last two margins", P, 306*532-h,
              306*852-new_height(h,554,4))
    assert new_height(440953,2970131,34) <= 532742806
    assert new_height(532742806,6580868245,29) <= 1178508152627


def log_bounds(u):
    r = F(u-1,u+1)
    n = 135
    lo = 2*sum(r**(2*i+1)/(2*i+1) for i in range(n))
    return lo, lo + 2*r**(2*n+1)/((2*n+1)*(1-r*r))


lo2, hi2 = log_bounds(2)
lo3, hi3 = log_bounds(3)


def jump(datum, upper, factor=1):
    A,B,C,D = datum
    assert A*D-B*C == 1
    assert C*hi2-D*lo3 < 0 and 0 < upper < factor*(A*lo2-B*hi3)
    if factor > 1:
        assert D >= (factor-1)*B
    return B+D


def measure(n, a, b, bound):
    assert n <= 2**a and 0 < bound < 2**b
    assert (65**n-41**n)*(231+a+58*b) <= 24*bound*41**(n-1)


def arc(j):
    q = 11*(j//4) + 2*(3*((j%4)//2)+2*(j%2))
    return min(81*q, 2*(97*j+49+16*(j%2)))


def bound(j,h,rows=()):
    total = 0
    for H in rows:
        if j < 2:
            break
        total += H-1
        h = new_height(h,H-1,2)
        j -= 2
    for _ in range(j):
        total += h//306
        h = new_height(h,h//306,1)
    return total


def tail(j):
    return 0 if j <= 0 else 6580868245 + bound(max(0,j-29),1178508152627)


def tests(a):
    def W(j):
        return 2972419 + (0 if j <= 50 else tail(max(1,j-50-(a-16))))
    def Z(j):
        return 90 + W(max(0,j-5))
    def G(j):
        return 97 + W(max(0,j-4))
    def F48(j):
        return 47 + Z(max(0,j-3))
    def cap(f,d,K):
        nonlocal checks
        assert all(n*f(j) < j*K for j in range(1,d+1)), (a,n,d,K)
        checks += d
    checks = 0
    n, N = a+77, 2**38
    rows = (62,93,146,233,368,589,930,1474,2340,3721,5945,9463,15065,
            23984,38186,60797,96801,156010,251537,409984,672096,1226406,
            1827255,2949080,4647329,7433187,11889038,25909210,42617943,64838980)
    K0 = jump((272500658,171928773,357638239,225644606),
              F(11*(n//4)+2*(3*((n%4)//2)+2*(n%2)),4*N))
    cap(lambda j:bound(j,306*49,rows),60,K0)
    P,K = 10439860591,6586818670
    big = jump((P,K,103768467013,65470613321),
               F(60,2**49)+F(arc(n-60),324*N),9)
    assert big == 72057431991
    cap(F48,n-8,2*K)
    assert F(n-8,2**48)+F(arc(8),324*N) < 2*(P*lo2-K*hi3)
    cap(F48,n-2,big)
    cap(G,n-16,big)
    k1 = jump((114208327604,72057431991,103768467013,65470613321),
              F(n-16,2**77)+F(14,2**48)+F(arc(2),324*N))
    cap(F48,n,k1)
    k2 = jump((217976794617,137528045312,1193652440098,753110839881),
              F(n,2**48))
    cap(G,n,k2)
    k3 = jump((630118245525664765,397560349370386783,6724555128221608268,
               4242721909926539673),F(n,2**77))
    h = new_height(306*49,rows[0]+rows[1]-2,4)
    cap(lambda j:bound(j,h,rows[2:]),n,k3)
    k4 = jump((550543198726409845420360681,347354084702895683704606156,
               828567267217721441067369971,522767741723052913024237917),
              F(n,2**(h//306)))
    measure(n,7,90,k4)
    assert k4 == 870121826425948596728844073
    A = lambda j:2644+47+Z(max(0,j-4))
    D = lambda j:2644+59+Z(max(0,j-5))
    margin1 = K-A(n-5)-A(n//2)
    margin2 = K-D(4)-D(n-4)
    assert (margin1,margin2) == (25,1)
    upper = F(n-5,2048)+F(1,32)+F(arc(4),324)
    assert upper < F(2776,1000) < F(2782,1000) < N*(P*lo2-K*hi3)
    print("floor 38",n,"caps",checks,"margins",margin1,margin2,
          "arc", arc(n-60),"second pair height",h)
    n, N = a+120, 2**71
    checks = 0
    assert jump((630118245525664765,397560349370386783,6724555128221608268,
                 4242721909926539673), F(arc(n),324*N)) == k3
    cap(G,n-9,k3)
    K2 = jump((123139092617126647266,77692117359936589403,
               202780263237295321099,127940101513462006853),
              F(n-9,2**77)+F(arc(9),324*N))
    cap(Z,n,K2)
    cap(G,n-1,K2)
    cap(W,n-5,K2)
    K3 = jump((325919355854421968365,205632218873398596256,
               12261796429850908150604,7736332199829210068325),
              F(n-5+4*2**42+2**45,2**119))
    cap(W,n,K3)
    K4 = jump((3864812267597295609689840565,2438425051595107335801557824,
               4693379534815017050757210536,2961192793318160248825795741),
              F(n,2**122))
    measure(n,8,110,2**109)
    assert 2**173*n*2**(109*58) < 2**9322
    assert 2**173*n*2**(94*58) < 2**5847
    H = 2954331+tail(n-22)
    low = 2961877+tail(n-25)
    assert H < 2**94 and low < K4
    print("floor 71",n,"caps",checks,"K2,K3,K4",K2,K3,K4)
    print("two restarts",H,low,"K4 margin",K4-low)



def new_lists():
    """Read the actual literals used by Lean and check every listed walk."""
    root = Path(__file__).resolve().parents[1]
    def lists(path, label):
        text = (root/path).read_text()
        hits = re.findall(r'def (?:'+label+r') : List ℕ :=\s*\[([^\]]*)\]', text)
        return [int(k, 0) for hit in hits for k in hit.split(',') if k.strip()]

    def forward(x, length):
        for j in range(1, length+1):
            x = step(x)
            if x == 1:
                return j
        raise AssertionError(x)

    def verify(path, label, size, t):
        starts = lists(path, label)
        assert len(set(starts)) == len(starts) == size
        times, sums = [], []
        for x in starts:
            assert x % 2 == 1
            q = x
            odd = [0]
            landing = [x]
            for _ in range(t):
                k = 0
                while q & 1:
                    k += 1
                    q = step(q)
                while not q & 1:
                    q //= 2
                assert k > 0
                landing.append(q)
                odd.append(odd[-1]+k)
            if t == 5:
                B, P = {4:(202,225),6:(329,356)}[size]
                assert x < 2**B and check_split(x) == odd[5] > P
            if t == 7:
                assert x < 2**46 and odd[7] >= 60
                q = x
                for _ in range(512):
                    q = step(q)
                assert q <= 16015472
            if t == 9:
                assert 1024 <= x < 2**43 and landing[1] >= 2**43
                assert min(landing[2:9]) >= 2**46 and odd[7] <= 59 and odd[9] >= 69
            times.append(forward(x, 4096))
            sums.append(odd[t])
        print("sevenStarts" if t == 7 else label, size, "odd range", min(sums), max(sums),
              "latest first hit", max(times), "sum of times", sum(times))
    verify("NextRise.lean", "exceptions202", 4, 5)
    verify("NextRise.lean", "exceptions329", 6, 5)
    verify("NineRise/SevenData.lean", r"block\d\d", 3185, 7)
    verify("NineRise/Prefix.lean", "xs", 21, 9)


def last_arc(s):
    """Direct rational tests of the short cut and the determinant comparison."""
    n, N = s+69, 2**38
    assert 1025**306 > 2**305*513**306
    assert new_height(306*43, 68, 9) == 22585 < 306*74
    assert new_height(306*46, 59, 7) < 306*74
    assert new_height(306*49, 47, 3) < 306*74
    assert new_height(306*74, 90, 5) <= 306*122
    # This strict failure is why Falls77.land_four is needed.
    assert new_height(306*77, 97, 4) > 306*122
    assert 306*5847 <= 1915674 <= 306*6261
    assert new_height(1915674,7546,3) <= 3265493 < new_height(306*6261,7546,3)
    def W(j):
        return 2972419+(0 if j <= 50 else 6580868245+bound(max(0,j-50-s),1178508152627))
    def Z(j):
        return 90+W(max(0,j-5))
    def D(j):
        return 59+Z(max(0,j-7))
    def A(j):
        return 47+Z(max(0,j-3))
    def J(j):
        return 68+Z(max(0,j-9))
    def charge(j):
        return F(97*j+49+16*(j%2),162) if j else F()
    def high(d,f,k):
        assert 2*n <= 3*d <= 3*n
        margin = k-f(d)-f(n//2)
        assert margin > 0
        return margin
    K0 = jump((272500658,171928773,357638239,225644606), F(n,N))
    assert K0 == 397573379 and n*D(62) < K0
    P, K = 10439860591, 6586818670
    V = N*(P*lo2-K*hi3)
    big = jump((P,K,103768467013,65470613321), (F(62,256)+charge(n-62))/N, 10)
    assert big == 72057431991
    high(n-7,D,2*K)
    assert F(n-7,256)+charge(7) < 2*V
    def landed(f):
        return lambda j:2644+min(Z(j-1),f(j-1))
    margins = (high(n-13,landed(Z),K),high(n-10,landed(A),K),high(n-6,landed(D),K))
    assert margins == (119,72,60)
    assert K-5288-Z(4)-J(n-5) == 51 and J(n) == 65853838900 < big
    B = [0,1,2,charge(1)+charge(2),charge(4)]
    assert charge(3) <= B[3]
    worst = max(B[j]+F(6-j,32)+F(4,256)+F(3,2048)+F(n-13,2**26) for j in range(5))
    assert worst < F(2777123,10**6) < F(2782623,10**6) < V
    for d, f in [(n-2,D),(n-6,A),(n-14,Z)]:
        high(d,f,big)
    large = F(2,32)+F(4,256)+F(8,2048)+F(n-14,2**36)
    assert large < F(82032,10**6)
    K1 = jump((6186238995107,3903082244717,1193652440098,753110839881),large/N)
    K2 = jump((630118245525664765,397560349370386783,6724555128221608268,
               4242721909926539673),F(n,2**74))
    K3 = jump((550543198726409845420360681,347354084702895683704606156,
               828567267217721441067369971,522767741723052913024237917),F(n,2**122))
    assert Z(n) == 4156845942139 < K1 == 4656193084598
    assert W(n) < K2 == 4640282259296926456
    assert K3 == 870121826425948596728844073
    measure(n,7,90,K3)
    print("shift",s,"n",n,"margins",*margins,"single", float(worst),
          "large", float(large),"W(n)",W(n))

if __name__ == '__main__':
    witnesses()
    plans()
    new_lists()
    for a in [21,22,23]:
        tests(a)
    for s in [35,36]:
        last_arc(s)
