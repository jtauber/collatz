"""Arithmetic and small finite tests for the proposed analytic bounds.

Run python3 -B collaboration/crossing_audit.py. Only standard Python is needed.
All tests use exact integers or rational enclosures. No sampling. They do not
prove the probabilistic estimates or the theorem on two logarithms.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import ceil, comb, floor


def check(ok, where):
    if not ok:
        raise ValueError(where)


def log_bounds(q):
    """Enclose ln(q) by range reduction and the positive atanh series."""
    q = Q(q)
    check(q > 0, q)
    k = q.numerator.bit_length() - q.denominator.bit_length()
    x = q / Q(2)**k
    if x < 1:
        x *= 2
        k -= 1

    def series(v):
        z = (v - 1) / (v + 1)
        lo = 2 * sum(z**i / i for i in range(1, 65, 2))
        return lo, lo + 2*z**65 / (65*(1-z*z))

    a, b = series(x)
    c, d = series(Q(2))
    return a + min(k*c, k*d), b + max(k*c, k*d)


def scales(L):
    # L is an illustrative integer value of log n, independent of rounding n.
    B = 2 * ceil(5000*(L+2)**2)
    lo, hi = log_bounds(B)
    W0, W1 = L/hi, L/lo
    K0, K1 = (min(Q(2*L, 5), w*w/1000) for w in (W0, W1))
    T0, T1 = W0*K0/275, W1*K1/275
    t0, t1 = (max(0, floor(v-2*L)) for v in (T0, T1))
    check(t0 == t1, ("floor", L))
    check(W0 > 3000 and K0 > 9000 and T1 < L**2/100, ("scales", L))
    return t0


def constants():
    a, b = log_bounds(2)
    c, d = log_bounds(3)
    p0, p1 = Q("0.630929"), Q("0.630930")
    check(p0 < a/d < b/c < p1, "tilt")
    # Entropy decreases on (1/2,1).
    ent = lambda p, i: p*log_bounds(1/p)[i] + (1-p)*log_bounds(1/(1-p))[i]
    theta0, theta1 = ent(p1, 0)/b, ent(p0, 1)/a
    check(Q("0.9499") < theta0 < theta1 < Q("0.95"), "entropy")
    g0 = p0*log_bounds(p0/(1-p0))[0]/b
    g1 = p1*log_bounds(p1/(1-p1))[1]/a
    check(Q("0.48") < g0 < g1 < Q("0.4881"), "gamma")
    check(Q("0.3394") < g0/(g0+theta1) < g1/(g1+theta0) < Q("0.3395"), "ratio")
    for base, digits in ((Q(50, 17), 64251), (Q(9, 4), 85475)):
        lo, hi = log_bounds(base)
        check(digits < 100000*a/hi < 100000*b/lo < digits+1, "leading clock")
    for power, n in ((9, 31), (22, 209), (29, 329), (62, 943)):
        check((1-theta0)*(n-1)+Q(3, 2)*log_bounds(n)[1]/a < power
              < (1-theta1)*n+Q(3, 2)*log_bounds(n+1)[0]/b, ("threshold", power))
    check(2*(1-p1) > Q(36, 49), "atom")
    check(7+4*log_bounds(180)[1] < 36 and 1+Q(4, 30) < Q(6, 5), "stopping")
    check(Q(1, 2)+Q(7, 3)*(Q(1, 180)+Q(1, 5)) < 1, "triangular weight")
    check(42**2*27 < 219**2, "three segments")
    z = Q("0.41")
    tail = 39/z + Q("0.59")/z**2
    check(tail < 128 and
          sum((38+j)*Q(100, 58)**j for j in range(1, 9))+tail < 8400, "lattice")
    check(219*39*8400 < 2**27 and 219*39*128 < 2**21, "survivor factors")
    check(2**47 > (8*32*(1+1/Q("0.88")))**5, "first failure")
    slope = Q(409, 200)
    check(slope*g1 < 1 and slope*p1/39 < Q(1, 16) and slope*theta0 > Q(33, 17)
          and slope*Q(17, 50)/16 <= Q(1, 15), "depth budget")
    check(Q(1, 2)+Q(50, 136) < 1 and (1+Q(1, 32))**2*2 < 4, "depth closure")
    check(2**37+25*2**29 <= 2**38, "combined budget")
    print("Short clock and survival constants checked, thresholds 31, 209, 329, 943")
    # Flat barrier for the direct halving count.
    C = Q(9, 10)
    for l in range(1, 16):
        atom = max(comb(l,k)*p1**k*(1-p0)**(l-k) for k in range(l+1))
        check(atom**2*(1+l) < C**2, ("atom", l))
    u = Q("0.631")*17/16
    check(p0-(1-p0)/16 > Q(1, 2) and
          Q(17, 16) < C**2*2*Q("3.14")*u*(1-u), "large atom")
    check(Q("0.584") < (1-p1)/p1 < (1-p0)/p0 < Q("0.585"), "flat ratio")
    check(Q("0.584")**16 * Q("1.42")**25 > 1, "flat weight")
    check(-log_bounds(Q("0.585"))[1] > Q("0.53") and
          Q("0.53")*(Q(1, 2)+Q("0.584")/Q("0.416")) > 1, "flat slope")
    z0 = Q("0.415")
    mass = (4*C)**2*Q("1.271")*C*Q("1.42")*(Q(1, 2)/z0+Q("0.585")/z0**2)
    check(mass**2*27 < 504**2, "flat sum")
    check(Q("0.496")**25*3**16 > 1 and 2**(28*31) > 250**100, "flat rounding")
    check(1-p0 < Q("0.37"), "critical intercept")
    check(Q(3, 2)*log_bounds(32)[1] < (theta0-Q("0.65"))*31*a and
          Q(3, 64) < (theta0-Q("0.65"))*a, "small starts")
    print("Flat barrier, atom and halving budget checked")
    # Six-bit barrier and sharpened first-failure sum.
    check(Q("7.5")+4*log_bounds(Q("94.5"))[1] < Q("26.25") and
          1+Q(4, 21) < Q(5, 4), "smoothed moment")
    check((Q("4.5")**2*C)**2*27 < 95**2 and 5*C == Q("4.5"), "smoothed budget")
    check(6*g1*b < log_bounds(Q("7.62"))[0], "six-bit tilt")
    check(95*26*Q("7.62")*(22/z+Q("0.59")/z**2) < 1100000, "six-bit mass")
    check(9+2*log_bounds(65)[1]/a+Q(128, 15) < 32 and
          1/(65*a)+Q(1, 15) < Q(1, 4), "lower width")
    check(Q(3, 2)**128+2 < a*2**96/100, "rounding margin")
    check(-theta0*a < log_bounds(Q("0.52"))[0] and
          -Q("4.99")*theta0*a < log_bounds(Q("0.0375"))[0], "width factors")
    check(Q(4, 3)**3 < Q("1.54")**2, "polynomial ratio")
    check(-Q("1.899")*a < log_bounds(Q("0.269"))[0] and
          -Q("0.899")*log_bounds(6)[0] < log_bounds(Q("0.2"))[0], "endpoint tails")
    check(1+Q("0.269")*(1+2/Q("0.899"))+Q("0.2")/Q("0.899") < Q("2.1"),
          "sum along barrier")
    check(Q("1.52")*Q("1.54")*Q("2.1")*Q("0.0375") < Q(3, 16), "failure sum")
    check(slope*p1/26 < Q(1, 16) and
          Q(1100000, 5*2**19)+Q(3, 16)*Q(50, 17) < 1 and
          (5*(1+Q(1, 32)))**2*2 < 8**2, "new depth")
    check(26/z+Q("0.59")/z**2 < 68 and 95*26*68 < 2**18 and
          2**33+1+25*2**22 < 2**34, "new transfer")
    print("Six-bit barrier and compression constants checked")
    r0, r1 = Q("0.58"), Q("0.59")
    check(r0 < (1-p1)/p1 < (1-p0)/p0 < r1, "rho")
    check(-p1*log_bounds(r0)[0]/a < Q(1, 2), "tilt exponent")
    check(Q("0.630")*31/32*log_bounds(r1)[1] + log_bounds(1+r0**-2)[1]/2
          < Q("0.38"), "weighted label sum")
    check(2/(1-r1) + r1/(1-r1)**2 < 16 and r0**-8/(1-r1) < 1024, "tails")
    check(1/Q(20)-Q(1, 64)-Q(1, 36) > Q(1, 160), "main exponent")
    # sup (1+s)^2 2^(-s/160) = 2^(1/160) (320/(e log 2))^2.
    check(Q(101, 100)**160 > 2 and
          Q(101, 100)*(320/(Q("2.7")*a))**2 < 2**15, "polynomial cost")
    check(1-b > Q(1, 4) and Q("0.94")/32 > Q(1, 36) and b/36 < Q("0.12"),
          "decay exponents")
    check(2**60+24*2**62+2**66 < 2**72, "compression constant")
    check(72/c**2+1 < 100 and 2*c < 10*a, "valuation and separation")
    check(8*p0*(1-p1)/169 > Q(1, 92), "cost per carry")
    L = 100000
    check((L+1)*(2*L**4+2)*3**5 < L**6, "overshoot")
    check(log_bounds(100*L**7)[1] < Q(L, 1000), "power slack")
    check(log_bounds(100*L**3)[1] < Q(L, 2000), "exceptional union")
    check(2*(p0-Q(1, 2))**2 > Q("0.03"), "prefix")
    check(Q(119, 1000)*Q(2, 100) > Q(2, 1000), "middle count")
    check(Q(49, 1000) > Q(4, 100), "inner count")
    check(Q(349, 1000)/94 > Q(1, 275), "outer count")
    check((Q("0.0045")-Q(2, 5)/94)*L > b and
          Q(8999, 92)-Q(9000, 94) > b, "two parts of (7)")
    check(log_bounds(1600*2**10*(1+L**2)*(L**2+4)*3)[1] < L//2, "transfer")
    for low, high, gain, gap in ((600, 950, 580, 280), (150, 270, 130, 60)):
        check(low-gain >= 20 and gain//2-gap >= 5 and high-low >= 120, "scales")
    for v in (100000, 125000, 150000, 200000, 500000, 1000000):
        t = scales(v)
        print(f"log n = {v:>7}: t = {t:>9}, 2t = {2*t:>9}, saving t/18 >= {t//18} bits")


def order3(x):
    check(x != 0, "zero numerator")
    j = 0
    while x % 3 == 0:
        j += 1
        x //= 3
    return j


def barrier():
    """Exact first-failure counts under the six-bit paired barrier."""
    shifts = classes = doubles = rounded = 0
    sizes = (128, 129, 160, 209, 255, 256, 329, 512, 1024)
    cube = [3**a for a in range(max(sizes)+1)]
    # ceil(log2(3^a) + 1/100), including the extra bit near a power of two.
    width = [z.bit_length() + int(2*z**100 > 1 << (100*z.bit_length())) for z in cube]
    for n in sizes:
        for delta in (0, 1, n//15):
            shifts += 1
            row, dropped, loss = [1], 0, Counter()
            for i in range(1, n+1):
                row = [row[0]] + [x+y for x,y in zip(row, row[1:])] + [row[-1]]
                if i < 2*(n//12+1) and i % 2:
                    continue
                price = ((1+min(i,n-i))**2) << (6+delta)
                exponents = []
                for a, count in enumerate(row):
                    if cube[a]*price > 1 << i:
                        break
                    if not count:
                        continue
                    check(i >= 6 and 8*cube[a]*price > 1 << i, "deficit")
                    ell = n-i+width[a]
                    check(3*n <= 4*ell and ell <= n-5, "range")
                    check((((cube[a] << (n-i))+2) << n)+cube[n] <= 1 << (n+ell),
                          "affine rounding")
                    check(n-ell-delta >= 4, "net width")
                    loss[n-ell-delta] += 1
                    exponents.append(ell)
                    rounded += width[a] > cube[a].bit_length()
                    classes += 1
                    dropped += count << (n-i)
                    row[a] = 0
                check(len(exponents) <= 2 and len(set(exponents)) == len(exponents),
                      "first counts")
                doubles += len(exponents) == 2
            check(dropped+sum(row) == 1 << n, "partition")
            check(Q("1.54")*sum(m*Q("0.52")**d for d,m in loss.items()) < Q(3, 16),
                  "failure price")
            # 0.9499 < theta, 0.48 < gamma. Drop the favourable linear factor.
            check(sum(row)**2*(n+1)**3 < 1100000**2 << ((9499*n+4800*delta)*2//10000),
                  "survivor price")
    check(doubles and rounded, "barrier coverage")
    print(f"{shifts} six-bit barriers, {classes} failure classes, "
          f"{doubles} double failures, {rounded} extra width bits")


def residue(h, N, i, j):
    M = 3**j
    return (h*pow(2, i-N, M) + M//2) % M - M//2


def crossings():
    # Exhaust all pair-count continuations of length 7. Deduplicate identical
    # (time, precision, count) data before comparing two paths.
    N = 64
    paths = list(product(range(3), repeat=7))
    tested = left_early = unequal = 0
    for h in (1, 2, 3, 5, 7, 9, 27, 41, 101):
        for j0 in (1, 2, 4, 7):
            u = 8
            nu = residue(h, N, u, j0)
            J = order3(h - 2**(N-u)*nu)
            states = [set() for _ in range(7)]
            for path in paths:
                j, tau, left = j0, None, False
                last_i, last_z = u, nu
                for step, inc in enumerate(path, 1):
                    i = u + 2*step
                    j += inc
                    z = residue(h, N, i, j)
                    if 4*last_z != z:
                        check(4*abs(last_z)*3**inc + 9*abs(z) >= 3**j, "carry")
                        last_i = i
                    else:
                        check(z == 2**(i-last_i)*residue(h, N, last_i, j-sum(path[(last_i-u)//2:step])),
                              "quiet stretch")
                    last_z = z
                    if j <= J:
                        propagated = nu*2**(i-u)
                        if propagated != z:
                            left = True
                            check((z-propagated) % 3**j == 0, "overshoot divisibility")
                        continue
                    if tau is None:
                        tau = i
                        left_early += left
                        check(1 <= j-J <= 2, "count overshoot")
                    w, rem = divmod(z-2**(i-u)*nu, 3**J)
                    check(rem == 0 and w % 3 != 0, "residual unit")
                    prec = order3(h - z*2**(N-i))
                    check(prec >= j, "precision")
                    states[(i-tau)//2].add((tau, w, prec, j))
            for group in states:
                for t1, w1, a, i in group:
                    for t2, w2, b, j in group:
                        if t1 >= t2:
                            continue
                        delta = 2**(t2-t1)*w1 - w2
                        check(delta % 3**(min(a, b)-J) == 0, "comparison (3)")
                        tested += 1
                        unequal += min(a, b) > min(i, j) and delta != 0
    check(tested and left_early and unequal, "crossing coverage")
    print(f"{tested} two-path comparisons, {unequal} use extra precision with nonzero difference, "
          f"{left_early} paths leave the centred representative before crossing")


def translates():
    # Check the label arc and the exact affine phase changes under each
    # orientation flip by enumerating actual orbits in translated intervals.
    cases = flips = 0
    for n in (6, 8, 10):
        for s in (1, 3, 5):
            H = 2**s
            for x0 in (0, 7, 2**n-3, 2**(n+7)+59):
                phases = {}
                for x in range(x0, x0 + 2**n):
                    y, word, k, intercept = x, 0, 0, 0
                    for i in range(n):
                        if y & 1:
                            intercept = 3*intercept + 2**i
                            k += 1
                            word |= 1 << i
                            y = (3*y+1)//2
                        else:
                            y //= 2
                    M = 3**k
                    check(y*2**n == M*x + intercept, "affine identity")
                    label = (y*pow(M, -1, H)) % H
                    phase = (intercept*pow(2, -n-s, M)) % M
                    diff = (phase*H*2**n - M*(x0-2**n*label)) % (M*H*2**n)
                    check(diff == M*(x-x0)+intercept and diff*2**k <= M*2**n*(2**k+1),
                          "translated arc")
                    phases[word] = Q(phase, M)
                    cases += 1
                check(len(phases) == 2**n, "parity bijection")
                for word, z in phases.items():
                    for i in range(0, n, 2):
                        if (word >> i) & 3 != 1:
                            continue
                        j = 1 + bin(word % 2**i).count("1")
                        phase = Q(residue(1, n+s, i, j), 3**j)
                        check((phases[word ^ (3 << i)] - z - phase) % 1 == 0, "pair flip")
                        flips += 1
    print(f"{cases} source/translate/length cases, {flips} orientation flips")


if __name__ == "__main__":
    constants()
    barrier()
    crossings()
    translates()
