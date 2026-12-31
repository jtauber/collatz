"""Exact checks for CarrySpectrum.md. Run python3 -B collaboration/carry_spectrum_audit.py.

No third-party packages. Checks local constants, the carry/difference identity,
two finite changes of weights and stopped segmentation. It does not execute
the EffectiveABC proof or substitute a finite experiment for the onset.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import ceil, gcd

from crossing_audit import check, log_bounds, residue


def constants():
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    p0, p1 = a/d, b/c
    mu0, mu1 = 2*p1*(1-p1), 2*p0*(1-p0)

    def entropy(p, side):
        return p*log_bounds(1/p)[side]+(1-p)*log_bounds(1/(1-p))[side]

    th0, th1 = entropy(p1, 0)/b, entropy(p0, 1)/a
    check(F("0.9499555271") < th0 < th1 < F("0.9499555272"), "theta")
    check(p1*log_bounds(p1/(1-p1))[1]/a < F("0.489"), "tilt cost")
    check(F("0.63") < p0 < p1 < F("0.631"), "count")
    # Standard rational bounds 3.14 < pi < 22/7.
    y = F(9, 4)
    check(mu0*F("3.14")**2/2 > y and
          mu1*F(22, 7)**4/24 < y*y/2*(1-y/12), "cosine envelope")
    check(F("0.64")*c/b > F("1.014"), "precision")
    check(F("0.014")*a*1000 - log_bounds(12)[1] > 1, "radical lower onset")
    check(F("0.001")*a*10000 > log_bounds(12)[1], "radical gap")
    for scale, Q, prefactor in [(400, 65536, 10**6), (2400, 2**19, 10**7)]:
        check(F(2*(scale+1), Q) < F("0.013"), "height loss")
        check(prefactor//scale >= 1000, "change of scale")
    check(1+F(1, 400)+(c/a-1)+F(3, 10**6) < 2, "height")
    B = 390
    q = F("0.00565")
    check(-y*(B-1)/169 < log_bounds(q)[0], "single digit")
    check(F(401, 2*B)*log_bounds(1+2*q/(1-q**3))[1]/a < F("0.0085"),
          "all digits")
    n = 2**40
    check(B*F("0.64") < 250 and (250-B*F("0.64"))*(n//2400) > 4*B,
          "segment fit")
    check((p0*400-251)*n//400 > 1, "first count")
    check((p0*400-250)*(n//2400) > 2*(12+2*41), "paired count")
    check(780*41+5 < F("0.0005")*(n//400), "shape count at paired length")
    check(4+8+F(3, 2)*41 < F("0.001")*(n//2400), "barrier conditioning")
    check(2*F(22, 7)**2 < 32, "Fejer coefficient")
    check((1-th1-F("0.009"))*(n//400) > F("0.000102")*n, "total count")
    check(F("0.041")*(F(n, 400)-1) > F("0.000102")*n, "floor loss")
    check(F("0.34")**6/16 < F("0.000097") and 22+41 < F("0.000003")*n,
          "initial exponent")
    err = F("0.000202")
    check(F("0.7")*err*n < (n//400)/2 and
          1-F("0.7")*err > 1/F("1.01"), "width budget")
    check(1-F("0.7")*F("0.949") < F("0.336") and
          F("0.489")*F("0.7") == F("0.3423"), "two cases")
    check(F("0.35")-F("0.3423") > F("0.007") and
          F("0.007")*err*F("0.35")**4*n > 44, "absorption")
    check(err*F("0.35")**5 < F("0.000002") and F("1.01")**5 < 2 and
          6+5*F(401, 400) < 12, "clock")
    check((c/a-1)*F(401, 400) < F("0.60") and F("0.000002")*n > 2, "halving")
    print("Rational scalar checks passed for the two cutoffs, digit sum and clock.")
    # CarrySpectrum (16) and the separate conditional transfer (M1)-(M4).
    check(F("2.25")*F("0.970")/169 > F("0.0129"), "slope exponent")
    check(log_bounds(F("0.006"))[0] > -F("0.0129")*400 and
          2/((1-F("0.006")**3)*a) < 3, "slope prefactor")
    check(log_bounds(F("0.0000025"))[0] > -F("12.9"), "example slope")
    check(F("0.63")*(1-F(11,12)-F("0.004"))-F("0.012") > F(12,n) and
          F("0.63")*(1-F(10,12)-F("0.004"))-F(1,12)-F("0.011") > F(11,n),
          "twelfth stop")
    check(c/b > F("1.58") and 2*F(1,2048) < F("0.001") and
          F("0.00158")*10**6*a - log_bounds(12)[1] > 1 and
          F("0.00058")*n*a > log_bounds(12)[1], "sample separation")
    check(d/a+F(1,12)+F(1,n) < 2 and F(13,12)*(d/a-1) < F("0.64"),
          "sample height and envelope")
    check((1+24*F(22,7))*64 < 2**13, "sample cost")
    slope = F("0.945786")
    check(1-F(13,12)*(1-th1) < slope and
          th1+F("0.34")**5/16 < F("0.95025"), "conditional exponent")
    check(1-F("0.7")*slope < F("0.338") and
          22+38*41 < F("0.007")*F("0.0045")*F("0.35")**5*n and
          slope+F("0.0045")*F("0.35")**6 < F("0.9458") and
          F("1.01")**6 < 2, "conditional recursion")
    print("Short extensions and conditional transfer constants checked.")


def carries(n, s, u, j, path, h):
    nu = residue(h, n+s, u, j)
    digits = []
    cost = F(nu, 3**j)**2
    for t, inc in enumerate(path, 1):
        next_nu = residue(h, n+s, u+2*t, j+inc)
        value, rem = divmod(4*nu-next_nu, 3**j)
        check(rem == 0 and abs(value) <= 6, "digit")
        digits.append(value)
        j += inc
        nu = next_nu
        cost += F(nu, 3**j)**2
    check(sum(v*v for v in digits) <= 169*cost, "quadratic cost")
    local = F(0)
    for i, d in enumerate(digits):
        if not d:
            continue
        left = i > 0 and digits[i-1] != 0
        right = i+1 < len(digits) and digits[i+1] != 0
        q = 3**path[i]
        local += F(d*d, 16+q*q+36*left+4*q*right)
    check(local <= cost, "adjacent quadratic cost")
    return tuple(digits)


def adjacent():
    p0, p1 = F("0.630929"), F("0.630930")
    weights = (F("0.137"), F("0.467"), F("0.399"))
    check((1-p0)**2 < weights[0] and 2*p1*(1-p0) < weights[1]
          and p1*p1 < weights[2], "pair weights")
    limits = list(map(F, ["0.009", "0.031", "0.031", "0.064"]))
    checks = []
    for (left, right), limit in zip(product(range(2), repeat=2), limits):
        value = F(0)
        for i, mass in enumerate(weights):
            divisor = 16+9**i+36*left+4*3**i*right
            exponent = F(9*194, 4*divisor)
            # Truncating the positive series for exp(exponent) below
            # gives an upper bound for exp(-exponent) by reciprocation.
            term = total = F(1)
            for k in range(1, 80):
                term *= exponent/k
                total += term
            x = 1/total
            value += mass*2*x/(1-x**3)
        check(value < limit, ("run cost", left, right))
        checks.append(ceil(value*10**7))
    a, b, c, d = limits
    check(a+b*c/(1-d) < F("0.0101"), "run sum")
    check(F(201, 390)*log_bounds(F("1.0101"))[1] < F("0.0075")*log_bounds(2)[0],
          "run pressure")
    n = 2**40
    check(F(402, 32768) < F("0.013") and F(2402, 2**18) < F("0.013"),
          "smaller heights")
    check(F("0.63")*200 >= 126 and (125-195*F("0.64"))*(n//1200) > 781 and
          2*(12+2*41) < n//1200, "new fits")
    check(F("0.042")*(F(n, 200)-1) > F("0.000205")*n, "new exponent")
    err = F("0.000305")
    check(F("0.7")*err*n < (n//200)/2 and 1-F("0.7")*err > 1/F("1.01"),
          "new depth")
    check(err*F("0.35")**4 == F("0.00000457690625") < F("0.000005") and
          6+4*F(201, 200) < 11, "new clock")
    print("Run costs rounded up at 1e-7:", *checks)


def collisions():
    # The onset matters, even when n = 400s.
    check(carries(400, 1, 2, 1, (1,), 1) == carries(400, 1, 2, 1, (1,), 0)
          == (0,), "negative control")
    tests = aliases = primitive = 0
    for n, s in ((16, 3), (29, 4), (400, 1), (800, 2), (1200, 3)):
        for u, j in ((0, 1), (2, 1), (4, 3), (6, 6)):
            M = n+s-u
            for path in product(range(3), repeat=4):
                if 100*sum(path) < 64*s:
                    continue
                q = j+sum(path)
                seen = {}
                for h in range(2**s):
                    tests += 1
                    digits = carries(n, s, u, j, path, h)
                    if digits not in seen:
                        seen[digits] = h
                        continue
                    aliases += 1
                    t = seen[digits]
                    g = h-t
                    a = residue(h, n+s, u, j)-residue(t, n+s, u, j)
                    check(a*4**len(path) == residue(h, n+s, u+2*len(path), q) -
                          residue(t, n+s, u+2*len(path), q), "propagation")
                    U = (1 << M)*a
                    V = U-g
                    b, rem = divmod(V, 3**q)
                    check(rem == 0 and U*V > 0, "signed difference")
                    r = gcd(U, V)
                    height = max(abs(U), abs(V))//r
                    check(gcd(min(abs(U), abs(V))//r, g//r) == 1, "primitive")
                    check(6*abs(a*b)*(g//r)*3**(q-j) <= 12*height*2**s, "radical")
                    primitive += r > 1
    check(aliases and primitive, "coverage")
    print(f"{tests} carry lists, {aliases} small-size coincidences, "
          f"{primitive} with nontrivial common divisor.")


def stopped():
    # A rational substitute for the cosine checks the probabilistic steps
    # without numerical quadrature. Its analytic envelope is not used.
    n, s, B, cap = 14, 3, 3, 2
    p = F(63, 100)
    mass = ((1-p)**2, 2*p*(1-p), p**2)
    shapes = defaultdict(lambda: [F(0)]*(2**s))
    segments = {}
    visited = 0

    def segment(u, j, v, gain, h):
        key = (u, j, v, gain, h)
        if key in segments:
            return segments[key]
        m = rhs = F(0)
        for word in product(range(3), repeat=v-u):
            if sum(word) != gain or sum(word[:-1]) >= cap:
                continue
            weight = tilt = F(1)
            a = j
            for i, inc in enumerate(word, u):
                z = F(residue(h, n+s, 2*i, a), 3**a)
                X = 1-4*z*z
                weight *= mass[inc]*(X if inc == 1 else 1)
                tilt *= mass[inc]*(1-4*mass[1]*z*z)**(B-1)
                a += inc
            m += weight
            rhs += tilt
        check(m**B <= rhs, "change of weights")
        segments[key] = m
        return m

    for word in product(range(3), repeat=n//2):
        shape, local = [], 0
        for i, inc in enumerate(word, 1):
            local += inc
            if local >= cap:
                shape.append((i, local))
                local = 0
                if len(shape) == B:
                    break
        if len(shape) != B:
            continue
        visited += 1
        for h in range(2**s):
            a, weight = 1, F(1)
            for i, inc in enumerate(word):
                weight *= mass[inc]
                if inc == 1 and i < shape[-1][0]:
                    z = F(residue(h, n+s, 2*i, a), 3**a)
                    weight *= 1-4*z*z
                a += inc
            shapes[tuple(shape)][h] += weight
    for shape, values in shapes.items():
        moments = [F(0)]*B
        for h, direct in enumerate(values):
            u, j, m = 0, 1, F(1)
            for b, (v, gain) in enumerate(shape):
                value = segment(u, j, v, gain, h)
                m *= value
                moments[b] += value**B
                u, j = v, j+gain
            check(direct == m, "stopped shape factorisation")
        check(sum(values)**B <= moments[0]*moments[1]*moments[2], "frequency Holder")
    check(visited and len(shapes) > 1, "shapes")
    print(f"{visited} stopped paths, {len(shapes)} shapes, "
          f"{len(segments)} exact changes of weights.")


def support_sum():
    # Enumerate binary supports independently of the run expansion.
    J = {key: F(number, 1000) for key, number in
         zip(product(range(2), repeat=2), [9,31,31,64])}
    price = J[0,0]+J[0,1]*J[1,0]/(1-J[1,1])
    total = [F(1)]
    for k in range(1, 13):
        explicit = F(0)
        for word in product(range(2), repeat=k):
            term = F(1)
            path = (0,)+word+(0,)
            for i in range(1,k+1):
                if path[i]:
                    term *= J[path[i-1], path[i+1]]
            explicit += term
        # Either start with zero or take one nonempty run, followed
        # by a forced zero unless that run fills the entire support.
        recursive = total[-1]
        for l in range(1, k+1):
            weight = J[0,0] if l == 1 else J[0,1]*J[1,1]**(l-2)*J[1,0]
            recursive += weight*total[max(0, k-l-1)]
        check(recursive == explicit <= (1+price)**k, ("supports", k))
        total.append(recursive)
    print("8190 nonempty-length support patterns through 12 positions checked.")


def guessing():
    # Use the actual p=63/100 surrogate without any simulated continuations.
    # These are finite checks of the passage from guessing to counts only.
    p = F(63, 100)
    rho = (1-p)/p
    sources = checks = 0
    for n, s in ((8, 3), (10, 5), (11, 6), (12, 4)):
        for start in (0, 3, 2**n-11, 3**100+51):
            records = defaultdict(Counter)
            for x in range(start, start+2**n):
                sources += 1
                bits = []
                y = x
                for i in range(n+s):
                    bits.append(y%2)
                    y = (3*y+1)//2 if y%2 else y//2
                rec = tuple(sum(bits[i:min(n,i+2)]) for i in range(0,n,2))
                records[rec][tuple(bits[n:])] += 1
            for rec, words in records.items():
                check(sum(words.values()) == 2**rec[:n//2].count(1), "record size")
            for t in range(n+s+1):
                high = guess = 0
                for rec, words in records.items():
                    k = sum(rec)
                    if k < t-s:
                        continue
                    high += sum(cnt for v,cnt in words.items() if k+sum(v) >= t)
                    guess += max(words.values())*p**k*(1-p)**(n-k)
                check(high*(1-p)**n <= guess*rho**t*(1+1/rho)**s, "total-count tilt")
                checks += 1
    print(f"{sources} actual translated sources, {checks} total-count cutoffs.")


def samples():
    # Exact phase factorization in MomentTransfer, including suffix and
    # two pieces with different starting positions and cumulative counts.
    cases = 0
    for t in (8, 11, 12):
        for word in product((0, 1), repeat=t):
            def offset(w):
                F0 = 0
                for i, bit in enumerate(w):
                    if bit:
                        F0 = 3*F0 + 2**i
                return F0
            k = sum(word)
            mod = 3**k
            full = offset(word)*pow(2, -t, mod)
            for cut in (1, 2):
                phase = 0
                for start, end in ((0, cut), (cut, t-3), (t-3, t)):
                    piece = word[start:end]
                    b = sum(word[:end])
                    width = max([2**len(piece)] +
                                [2**i*3**sum(piece[i:]) for i, bit in enumerate(piece) if bit])
                    check(width >= 3**sum(piece) and offset(piece) <= len(piece)*width,
                          "shape width")
                    phase += offset(piece)*pow(2, start-t, 3**b)*3**(k-b)
                check((phase-full) % mod == 0, "piece phases")
                cases += 1
    print(f"{cases} exact phase factorizations. The external moment is not tested.")


if __name__ == "__main__":
    constants()
    adjacent()
    collisions()
    stopped()
    support_sum()
    guessing()
    samples()
