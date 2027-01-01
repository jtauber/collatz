"""Independent spot checks for Gemini §183. Finite, one thread, standard library."""
from collections import Counter
from math import comb, factorial, fsum, pi, sin, cos
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")

source = run_path(str(Path(__file__).with_name("occupation.py")))


def first_step(tbl):
    # The least first letter on u is 1 iff the remainder is a unit AND
    # the candidate matches the exact minimum. Use the smaller letter in a tie.
    for n in (9, 10, 11):
        m, M = n-1, 3**(n-1)
        total = 8*m//5
        trits = Counter()
        for e in range(1, total-m+2):
            trits[pow(2, -e, 3)] += comb(total-e-1, m-2)
        assert sum(trits.values()) == comb(total-1, m-1)
        starts = Counter()
        for u in range(M):
            y = (2*u-1) % M
            if y % 3 and tbl[n][3*u-1] == 1+tbl[m][y]:
                starts[y % 3] += 1
        killed = sum(a*b for i, a in starts.items() for j, b in trits.items() if (i+2*j) % 3 == 0)
        pairs = sum(starts.values()) * sum(trits.values())
        print("n, d=1 starts by y trit, words by shift trit, killed, pairs, fraction",
              n, starts[1], starts[2], trits[1], trits[2], killed, pairs, f"{killed/pairs:.9f}")

    # The switch of first letter does not force an increase in the total.
    n = 9
    m, M = n-1, 3**(n-1)
    w = (1,)*(m-1)+(8*m//5-m+1,)
    Y = 0
    for e in reversed(w):
        Y = (3*Y+1)*pow(2, -e, M) % M
    for u in range(M):
        y = (2*u-1) % M
        if not y % 3 or (y+2*Y) % 3:
            continue
        v = (u+Y) % M
        if (tbl[n][3*u-1] == 1+tbl[m][y] and
                tbl[n][3*v-1] < tbl[n][3*u-1] and
                tbl[n][3*v-1] == 3+tbl[m][(4*(y+2*Y)+1) % M]):
            print("forced switch with total decrease: n,u,word,Y,v,B(u),B(v)",
                  n, u, w, Y, v, tbl[n][3*u-1], tbl[n][3*v-1])
            return
    raise AssertionError("no witness")


def certificate(g, budget):
    # Prove the departures from the finite reference using integers throughout.
    B, Q = 3**7, 3**14
    U, scale = 2*Q//3, 10**11
    p, den = 3141592653589793, 10**15
    def atan(k, n):
        return sum(F((-1)**i, (2*i+1)*k**(2*i+1)) for i in range(n))
    low = 16*atan(5, 14)-4*atan(239, 15)
    high = 16*atan(5, 15)-4*atan(239, 14)
    assert F(p-1, den) < low < high < F(p+1, den)
    err = F(22, 7)**27/factorial(27)+F(2, scale)+F(1, den)
    eps = F(1, 10**9)
    assert 2*err+err**2 < eps

    def phase(j):
        # Taylor through degree 26, Horner in Z[i] with a common denominator.
        assert 2*abs(j) <= Q
        a, b = 2*p*j, den*Q
        re, im, q = 1, 0, 1
        for k in range(26, 0, -1):
            q *= k*b
            re, im = q-a*im, a*re
        return (re*scale//q, im*scale//q)

    part = [j if 2*j < B else j-B for j in range(B)]
    small, large = [phase(j) for j in part], [phase(B*j) for j in part]
    print("certified: s H N lower and upper ratio times 10^7, outward")
    for s, Hs in ((4, (80, 81, 728, 729)), (5, (81,))):
        xs = [i for i in range(Q) if i % 3 and g[i] > budget+s]
        N = len(xs)
        assert N == {4: 831, 5: 3}[s]
        energy = 0
        for h in range(1, max(Hs)+1):
            re = im = 0
            for x in xs:
                j, r = divmod(x*h, B)
                a, b = small[r]
                c, d = large[(j+(2*r > B)) % B]
                re += a*c-b*d
                im += a*d+b*c
            energy += re*re+im*im
            if h in Hs:
                norm = F(U-1, h*N*(U-N))
                value = F(energy, scale**4)*norm
                margin = (2*eps+eps**2)*h*N*N*norm
                lower = int(10**7*(value-margin))
                upper = 1+int(10**7*(value+margin))
                assert (10**7 < lower if s == 4 else upper < 10**7)
                print(s, h, N, lower, upper)


def band(tbl):
    n, Q, H = 14, 3**14, 3**4
    budget = source["thresholds"](n)[0]
    assert H == Q//9**5
    U = 2*Q//3
    # Build phase sums by cost layer, no FFT and no subtraction of close energies.
    print("depth, floor d, Q, H, 3H/Q, finite reference", n, budget, Q, H,
          f"{3*H/Q:.12g}", f"{2*H/(U-1):.12g}")
    print("excess s, cells C>floor(d)+s, cutoff, D, ratio to finite reference")
    g = tbl[n]
    layers = {s: [] for s in (3, 4, 5)}
    for x, val in enumerate(g):
        if x % 3 and val > budget+3:
            layers[min(5, val-budget-1)].append(x)
    sums = [0j]*(9*H+1)
    count = 0
    for s in (5, 4, 3):
        xx = layers[s]
        count += len(xx)
        for h in range(1, 9*H+1):
            t = (2*pi)/Q
            angles = [(h*x % Q)*t for x in xx]
            sums[h] += complex(fsum(map(cos, angles)), fsum(map(sin, angles)))
        for cutoff in (H-1, H, 9*H-1, 9*H):
            D = 2*fsum(abs(z)**2 for z in sums[:cutoff+1])/(count*(U-count))
            print(s, count, cutoff, f"{D:.12g}", f"{D*(U-1)/(2*cutoff):.9f}")


if __name__ == "__main__":
    tbl = source["histograms"](14)
    first_step(tbl)
    band(tbl)
    certificate(tbl[14], source["thresholds"](14)[0])
