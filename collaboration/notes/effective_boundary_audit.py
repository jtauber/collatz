"""Exact local checks for EffectiveBoundary.md, run with python3 -B.

The finite examples test identities at small sizes, without invoking the
large-height assumptions. Neither external analytic input is verified here.
"""
from fractions import Fraction as R
from itertools import product

from crossing_audit import check, log_bounds


def parameters():
    ln2, ln2_hi = log_bounds(2)
    ln3, ln3_hi = log_bounds(3)
    p0, p1 = ln2/ln3_hi, ln2_hi/ln3

    def entropy(p, side):
        return p*log_bounds(1/p)[side]+(1-p)*log_bounds(1/(1-p))[side]

    lo = entropy(p1, 0)/ln2_hi
    hi = entropy(p0, 1)/ln2
    check(R("0.9499555271") < lo < hi < R("0.9499555272"), "entropy")
    check(p1*log_bounds(p1/(1-p1))[1]/ln2 < R("0.489"), "tilt cost")
    check(p0 > R("0.63") and 2/p1 > R("3.16"), "tilt and separation")
    check(1-R("0.04")-R(40, 2048) > 0, "nonnegative h")
    for j in (11, 12):
        check((40*p0-2*j)*100 > j, ("stop", j))
    log12 = log_bounds(12)[1]
    check(316*ln2-log12 > 1 and 116*ln2 > log12, "radical height and gap")
    n = 2**40
    check(R(12, 11)+1/p0-1+R(1, n) < 2, "height upper")
    check(R(12, 11)*(1/p0-1) < R("0.64"), "affine remainder")
    check(1-R(12, 11)*(1-lo) > R("0.94"), "small inputs")
    check((1+24*R(22, 7))*64 < 2**13 and 2*R(22, 7)**2 < 32,
          "moment sample and kernel costs")

    Q = 65536
    beta, e, ratio, c = map(R, ("0.945409", "0.055", "0.35", "0.695"))
    check(hi-(1-hi)*(1-R(40, Q))/11 < beta, "base slope")
    check(c*e < R("0.04") and c*e*ratio**10*n > 2, "tolerance")
    check(1-c*e > 1/R("1.05"), "induction width")
    check(1 < beta+e < R(7, 6) and 3**3*2**7 < 16**3, "base and rounding")
    check(c*(R("0.489")+(1-lo)/11) < R("0.344"), "high counts")
    check(1-c*beta < R("0.344"), "restart")
    check((ratio-R("0.344"))*e*ratio**10*n > 22+38*41, "absorption")
    check(R("1.05")**11 < 2 and beta+e*ratio**11 < R("0.94541"), "clock")
    print("Rational checks passed for the two stops, radical, bandwidth and 11 restarts.")


def offset(bits):
    value = 0
    for i, bit in enumerate(bits):
        value = (1+2*bit)*value+bit*2**i
    return value


def pieces():
    # Short analogues with two ones per piece and a possibly empty suffix.
    # Compare an actual trajectory against the factored binary-source angle.
    cases = 0
    for t in range(4, 13):
        for bits in product((0, 1), repeat=t):
            stops = [i+1 for i, b in enumerate(bits) if b][1::2]
            if len(stops) < 2:
                continue
            x = -offset(bits)*pow(3, -sum(bits), 2**t) % 2**t
            y = x
            for b in bits:
                check(y % 2 == b, "parity lifting")
                y = ((1+2*b)*y+b)//2
            check(2**t*y == 3**sum(bits)*x+offset(bits), "affine law")
            for f in (1, 2, 5, 11):
                u, phase = 0, 0
                for v in [*stops, t]:
                    phase -= (2**u * offset(bits[u:v]) * f *
                              pow(3, -sum(bits[:v]), 2**(t-u)))
                    u = v
                check((phase-f*x) % 2**t == 0, "source phase")
                cases += 1
    print(f"{cases} exact phase checks including empty suffixes.")


def restarts():
    # Exercise both failure locations and all starts passing both tests.
    seen = [0, 0, 0]
    for n in range(4, 11):
        t = n+2
        for base in (0, 1, 2**t-3, 10**20+7):
            groups = {}
            for x in range(base, base+2**n):
                state, count = x, 0
                failure = None
                for j in range(1, t+4):
                    b = state % 2
                    count += b
                    state = ((1+2*b)*state+b)//2
                    # delta = 1. Compare 3^count and 2^(j-1) exactly.
                    if j in (n, t) and failure is None and 3**count < 2**(j-1):
                        failure = j, count, state
                if failure is None:
                    seen[2] += 1
                    continue
                j, w, y = failure
                seen[int(j == t)] += 1
                groups.setdefault((j, w), []).append(y)
                z, label = y, w
                for _ in range(t+3-j):
                    b = z % 2
                    z, label = ((1+2*b)*z+b)//2, label+b
                check((z, label) == (state, count), "paired restart")
            for (j, w), values in groups.items():
                check((max(values)-min(values)+1)*2**j <=
                      2**n*3**w+3**j+2*2**j, "interval size")
    check(all(seen), "all branches")
    print(f"Restart checks passed. First failure, second failure, both pass = {seen}.")


if __name__ == "__main__":
    parameters()
    pieces()
    restarts()
