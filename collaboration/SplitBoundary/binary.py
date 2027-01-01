"""Finite audit of binary.md. Standard library only, assertions required."""
from cmath import exp
from fractions import Fraction
from itertools import combinations
from math import comb, pi
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).parent
tables = run_path(str(here/"occupation.py"))
budgets = [0]+[tables["thresholds"](i)[0] for i in range(1,11)]


def signed(x, m):
    return (x+m//2)%m-m//2


def check_bits():
    identities = tests = jumps = 0
    for D in range(3,8):
        period = 2**(D-2)
        assert len({pow(3,j,2**D) for j in range(period)}) == period
        # Chosen b,D to exercise the exact congruences, not the asymptotic cutoff.
        b = 128
        q = 122
        for star in (1,-5):
            r = star << b
            assert signed(r,3**q) == r
            for I in range(period):
                A = -star*pow(3,I-q,2**D) % 2**D
                for mask in range(2**D):
                    i = I
                    for d in range(1,D+1):
                        if not (mask >> (d-1))&1:
                            continue
                        i += 1
                        m = 3**(q-i)
                        a = (A*3**(i-I))%2**d
                        ri = signed(r*pow(2,-b-d,m),m)
                        assert ((ri << d)-star-a*m) % (m << d) == 0
                        if abs(signed(a,2**d))*4 >= 2**d:
                            assert abs(ri)*8 >= m
                            tests += 1
                        identities += 1
                    m = 3**(q-i-1)
                    S = b+D+1
                    out = signed(r*pow(2,-S,m),m)
                    delta,rem = divmod(r-(out << S),m << b)
                    assert rem == 0 and abs(delta) <= 1+2**(D+1)
                    jumps += 1
    print("binary phase identities, large-phase implications, jump reconstructions",
          identities,tests,jumps)


def words(n,total,floor=False):
    for cuts in combinations(range(1,total),n-1):
        times = cuts+(total,)
        if floor and any(t < total-budgets[n-j] for j,t in enumerate(times,1)):
            continue
        yield times


def image(times, modulus):
    return sum(3**j*pow(2,-s,modulus) for j,s in enumerate(times))%modulus


def check_switch():
    tested = 0
    for n in range(2,8):
        m = 3**n
        for times in words(n,budgets[n]+1):
            t = (0,)+times
            for j in range(n-1):
                if (t[j+1]-t[j],t[j+2]-t[j+1]) != (3,2):
                    continue
                alt = t[:j+1]+(t[j+1]+1,)+t[j+2:]
                def deficit(path):
                    return max(budgets[n]-budgets[n-i]-v for i,v in enumerate(path))
                assert deficit(t) == deficit(alt)
                delta = (image(t[1:],m)-image(alt[1:],m))%m
                assert (16*delta*2**t[j]-3**j)%m == 0
                tested += 1
    print("deficit and phase switches",tested)


def endpoint(n,critical):
    m = 3**n
    total = budgets[n] if critical else 8*n//5
    counts = [0]*m
    for times in words(n,total,critical):
        y = 0
        # Invert the order of composition explicitly for a second endpoint check.
        for j in range(n-1,-1,-1):
            e = times[j]-(times[j-1] if j else 0)
            y = (3*y+1)*pow(2,-e,m)%m
        assert y == image(times,m)
        counts[y] += 1
    if not critical:
        assert sum(counts) == comb(total-1,n-1)
    return counts


def fft3(x):
    m = len(x)
    if m == 1:
        return x
    a,b,c = (fft3(x[i::3]) for i in range(3))
    return [a[i%(m//3)]+exp(-2j*pi*i/m)*b[i%(m//3)]
            +exp(-4j*pi*i/m)*c[i%(m//3)] for i in range(m)]


def probes():
    print("n family words support max_primitive sum_nonzero_modulus^12")
    checked = 0
    for n in range(3,11):
        for critical in (True,False):
            cnt = endpoint(n,critical)
            m,total = 3**n,sum(cnt)
            ft = fft3([v/total for v in cnt])
            prim = max(abs(z) for i,z in enumerate(ft) if i%3)
            assert abs(sum(abs(v)**2 for v in ft)-m*sum(v*v for v in cnt)/total**2)<1e-8
            print(n,"bridge" if critical else "8/5",total,sum(v>0 for v in cnt),
                  f"{prim:.7f}", f"{sum(abs(z)**12 for z in ft[1:]):.7f}")
            if n>6:
                continue
            # Integer cyclic convolution. No FFT used to certify coverage.
            support = [(i,v) for i,v in enumerate(cnt) if v]
            out = cnt
            for _ in range(11):
                new = [0]*m
                for i,v in enumerate(out):
                    if v:
                        for j,w in support:
                            new[(i+j)%m] += v*w
                out = new
            assert sum(out) == total**12
            discrepancy = max(abs(Fraction(m*v,total**12)-1) for v in out)
            assert float(discrepancy) <= sum(abs(z)**12 for z in ft[1:])+1e-10
            assert min(out) > 0
            checked += m
    print("cells covered by exact twelve-fold sums across both families",checked)


def costs():
    depth = 8
    costs = tables["histograms"](depth)
    checked = 0
    for n in range(2,depth+1):
        m = 3**(n-1)
        vals = [costs[n][(3*u-1)%(3*m)] for u in range(m)]
        branch = [[(3*u+a)*pow(b,-1,m)%m for a,b in ((0,2),(1,4),(5,16))]
                  for u in range(m)]
        assert sorted(v for row in branch for v in row)==[i//3 for i in range(3*m)]
        assert all(vals[v]<=vals[u]+3 for u,row in enumerate(branch) for v in row)
        for s in range(min(vals),max(vals)+2):
            f = [int(x>=s) for x in vals]
            b = sum(s-3<=x<s for x in vals)
            for q in range(1,n):
                M = 3**q
                part = [sum(f[i::M]) for i in range(M)]
                assert M*sum(v*v for v in part)-sum(f)**2 <= 2*q*b*m
                checked += 1
    print("exact low-trit projections checked",checked)


def reverse_checks():
    from math import log2
    checks = recovered = switched = 0
    for n in range(2,10):
        Q = 3**n
        for total in sorted({4*n//3,int(n*log2(3)),8*n//5}):
            for times in words(n,total):
                # Z_n = num/Q, using the reversed cumulative times.
                rev = [0]+[total-t for t in reversed(times[:-1])]+[total]
                num = sum(3**(n-i-1) << t for i,t in enumerate(rev[:-1]))
                x = image(times,Q)
                assert num%Q == (x << total)%Q
                v,den = num,Q
                for i in range(n-1):
                    v = 3*v-den
                    assert (v & -v) == 1 << (rev[i+1]-rev[i])
                    v >>= rev[i+1]-rev[i]
                    recovered += 1
                for l in range(min(total,7)+1):
                    digit = (num*pow(Q,-1,1 << l))%(1 << l)
                    quotient,rem = divmod(num-Q*digit,1 << l)
                    assert rem == 0 and quotient%Q == (x << (total-l))%Q
                    checks += 1
                for j in range(1,n-1):
                    if (rev[j+1]-rev[j],rev[j+2]-rev[j+1])!=(1,2):
                        continue
                    alt = rev[:j+1]+[rev[j+1]+1]+rev[j+2:]
                    new = sum(3**(n-i-1) << t for i,t in enumerate(alt[:-1]))
                    assert 9*(new-num) == (2*3**(n-j)) << rev[j]
                    switched += 1
    print("reversal identities, recovered binary valuations, reverse switches",
          checks,recovered,switched)
    # Exhaust possible states of the crossing argument at small depths.
    tests = 0
    for j in range(1,10):
        m = 3**j
        for r in range(-m//2+1,m//2+1):
            if r%3 == 0 or 12*abs(r)>=m:
                continue
            e = 1
            while 4*(abs(r)<<e) < m:
                e += 1
            for carry in (-1,0,1):
                assert 12*abs(signed((r<<e)+carry*m,3*m)) >= 3*m
                tests += 1
    print("first-trigger phases at equality",tests)


def shift_distribution(vals, cnt):
    """Integer cyclic convolution with indicator of each initial cost layer."""
    m,T = len(vals),sum(cnt)
    assert len(cnt)==m and T < 2**24
    def pack(seq):
        return int.from_bytes(b"".join(v.to_bytes(3,"little") for v in seq),"little")
    packed = pack(cnt)
    diff = [0]*(2*max(vals)+1)
    for s in sorted(set(vals)):
        mask = pack(int(x==s) for x in vals)
        # Each ordinary convolution coefficient is at most T. No carries.
        product = (mask*packed).to_bytes(6*m,"little")
        for i,x in enumerate(vals):
            u,v = 3*i,3*(m+i)
            diff[x-s] += (int.from_bytes(product[u:u+3],"little")+
                           int.from_bytes(product[v:v+3],"little"))
    assert sum(diff)==m*T
    assert sum(i*diff[i] for i in range(-max(vals),max(vals)+1))==0
    if m<=243:
        direct = [0]*len(diff)
        for i,x in enumerate(vals):
            for j,h in enumerate(cnt):
                direct[vals[(i+j)%m]-x] += h
        assert diff==direct
    return diff


def shifts():
    rows = tables["histograms"](10)
    print("depth shift up>=3 down>=3 up>=6 down>=6 highest_increase")
    for n in (6,8,9,10):
        m = 3**(n-1)
        vals = [rows[n][(3*u-1)%(3*m)] for u in range(m)]
        for label in ("bridge","8/5","Haar"):
            cnt = ([1]*m if label=="Haar" else endpoint(n-1,label=="bridge"))
            hist = shift_distribution(vals,cnt)
            prob = [sum(hist[direction*i] for i in range(h,max(vals)+1))/sum(hist)
                    for h in (3,6) for direction in (1,-1)]
            print(n,label,*(f"{v:.8f}" for v in prob),max(i for i in range(max(vals)+1) if hist[i]))


if __name__ == "__main__":
    check_bits()
    check_switch()
    probes()
    costs()
    reverse_checks()
    shifts()
