"""Exact checks for FourPiece.md. Run python3 -B collaboration/four_piece_audit.py.

Standalone small moment tables use integer arithmetic throughout. No external
moment files are read. The separate deeper-table branch assumes 448 (26).
"""
from fractions import Fraction as R
import argparse
from itertools import product

from crossing_audit import check, log_bounds


def source_law(depth, bias):
    """Integer masses of all binary source residues with a common denominator."""
    p, den = bias.numerator, bias.denominator
    weights = [1]
    for _ in range(depth):
        m = len(weights)
        pairs = [(weights[y]*(den-p), weights[(3*y+2) % m]*p)
                 for y in range(m)]
        weights = [v for pair in pairs for v in pair]
    check(sum(weights) == den**depth, "source mass")
    return weights, den**depth


def gap_law(depth, bias, scale=1 << 80):
    """Pointwise LOWER enclosure. The entire error is the missing mass."""
    p, den = bias.numerator, bias.denominator
    weights = [scale]
    for _ in range(depth):
        m = 3*len(weights)
        nxt = [0]*m
        # The two nonzero residue classes mod 3 form one orbit.
        x, acc = 1, 0
        for step in range(128+2*m//3):
            y = x
            x = (y+(y % 2)*m)//2
            injection = weights[y//3] if y % 3 == 1 else 0
            acc = ((den-p)*acc+p*injection)//den
            nxt[x] = acc
        weights = nxt
    check(0 <= scale-sum(weights) < scale//10**10, "gap mass error")
    return weights, scale


def circular_square(weights, den):
    """Exact cyclic convolution by squaring one integer without digit carries."""
    size = ((den*den).bit_length()+7)//8
    n = len(weights)
    packed = int.from_bytes(b"".join(w.to_bytes(size, "little") for w in weights),
                            "little")
    digits = (packed*packed).to_bytes(2*n*size, "little")
    read = lambda k: int.from_bytes(digits[k*size:(k+1)*size], "little")
    result = [read(i)+read(i+n) for i in range(n)]
    check(sum(result) == sum(weights)**2, "convolution mass")
    return result


def primitive(prime, depth, bias):
    weights, den = (source_law if prime == 2 else gap_law)(depth, bias)
    n = prime**depth
    m = n//prime
    z = circular_square(weights, den)
    if n <= 100:
        check(z == [sum(w*weights[(j-i) % n] for i, w in enumerate(weights))
                    for j in range(n)], "direct convolution")
    whole = n*sum(x*x for x in z)
    projection = m*sum(sum(z[i::m])**2 for i in range(m))
    check(whole >= projection, "primitive mass")
    return R(whole-projection, den**4)+4*(n-m)*R(den-sum(weights), den)


def moment_row(P, depth, bound, growth, loss):
    a, L, eps = map(R, (bound, growth, loss))
    check(a <= (L-1)*L**(depth-1), ("primitive step", P, depth))
    check(log_bounds(L)[1] < eps*log_bounds(P)[0], ("growth", P, depth))
    return depth, a, eps


def rate(name, binary, ternary, b, a, Q, U, slope, cost, targets):
    b, a, U, slope, cost = map(R, (b, a, U, slope, cost))
    _, _, e2 = binary
    _, _, e3 = ternary
    l2, u2 = log_bounds(2)
    l3, u3 = log_bounds(3)
    p0, p1 = l2/u3, u2/l3

    def cross(v):
        return (p1*log_bounds(1/v)[1]+(1-p0)*log_bounds(1/(1-v))[1])/l2

    lower_B = (p0*log_bounds(1/a)[0]+(1-p1)*log_bounds(1/(1-a))[0])/u2+e3/4
    g = log_bounds(b/(1-b))[1]/l3
    r = log_bounds(a/(1-a))[0]/u3-g-e3/4
    A = cross(b)+e2/4
    B = cross(a)+e3/4
    check(0 < r and A < lower_B <= B and A+(B-A)/(1+4*r) <= U < 1,
          (name, "mix"))
    check(U-(1-U)*(1-R(13, Q))/3 <= slope, (name, "slope"))
    check(g+(1-U)/3 <= cost, (name, "penalty"))
    z = R(1)
    for i in range(1, 13):
        shrink = (z-slope)/(z+cost)
        check(R(2, 2**60) < shrink < R("0.05"), (name, "shrink", i))
        z = z*(1-shrink)+R(1, 10**9)
        if i in targets:
            check(z < R(targets[i]), (name, "induction", i))
            print(name, i, "steps, exponent ceiling in 1e-12 units", -(-z*10**12//1))


def scalars():
    p0 = R("0.63")
    check(log_bounds(2)[0] > p0*log_bounds(3)[1], "tilt")
    check((13*p0-8)*100 > 4 and (13*p0-6)*100 > 3, "four stops")
    check((1-R("0.05")-R(13, 2048))/3 > R("0.3"), "extension")
    check(R("1.58")*log_bounds(2)[1] < log_bounds(3)[0] and
          log_bounds(3)[1] < R("1.585")*log_bounds(2)[0], "log ratio")
    check(316*log_bounds(2)[0]-log_bounds(12)[1] > 1 and
          116*log_bounds(2)[0] > log_bounds(12)[1], "height contradiction")
    check(R(4, 3)+R("0.585")+R(1, 2**60) < 2, "height")
    check(R(4, 3)*R("0.585") < R("0.79"), "restart error")
    check(2**16*3**25 < 2**56 and 1+8*R(22, 7) < 32 and
          2*R(22, 7)**2 < 32, "moment and Fejer")
    check(R(20, 19)**12 < 2 and 81+14*61 < R(2**60, 10**9), "budget")


def offsets():
    # Check maximum cut and local integer factorization for every short word.
    def affine(w):
        return sum(2**i*3**sum(w[i+1:]) for i, bit in enumerate(w) if bit)

    cases = 0
    for size in range(1, 13):
        for w in product((0, 1), repeat=size):
            W, e = max((2**j*3**sum(w[j:]), -j) for j in range(size+1)
                       if j == size or w[j])
            e = -e
            left, right = w[:e], w[e:]
            check(W >= max(2**size, 3**sum(w)) and affine(w) <= size*W,
                  "cut width")
            check(affine(w) == 3**sum(right)*affine(left)+2**e*affine(right),
                  "cut identity")
            mod = 3**sum(right)
            gap = sum(3**i*pow(2, -j, mod) for i, j in enumerate(
                j for j, bit in enumerate(reversed(right), 1) if bit))
            check((affine(right)-2**len(right)*gap) % mod == 0, "geometric gaps")
            cases += 1
    print(cases, "exact checks of the cut and ternary identity")


def main(full):
    scalars()
    offsets()
    for P in [2, 3]:
        primitive(P, 4, R("0.615"))
    b9 = moment_row(2, 9, "0.000044635365", "1.00004462", "0.000065")
    a9 = moment_row(3, 9, "0.015353682232", "1.013764", "0.01245")
    a11 = moment_row(3, 11, "0.008023040369", "1.0074492", "0.006756")
    b16 = moment_row(2, 16, "0.000015891804", "1.000015888018", "0.0000229214")
    a25 = moment_row(3, 25, "0.000556631919", "1.000549343306", "0.0004998966")
    rate("9/9", b9, a9, "0.605", "0.615", 2048, "0.953621", "0.93826",
         "0.404", {3: "0.94", 6: "0.93831", 9: "0.938262"})
    rate("9/11", b9, a11, "0.605", "0.615", 2048, "0.952371", "0.93660",
         "0.405", {3: "0.93824", 6: "0.93665", 9: "0.936602"})
    rate("16/25", b16, a25, "0.627", "0.630", 2**18, "0.950079895",
         "0.9334407", "0.4894", {3: "0.93598", 6: "0.93355", 9: "0.933445",
                                12: "0.933441"})
    rows = [(2, b9, "0.605"), (3, a9, "0.615")]
    if full:
        rows += [(2, b16, "0.627"), (3, a11, "0.615")]
    for P, (depth, bound, _), v in rows:
        result = primitive(P, depth, R(v))
        check(result <= bound, ("local primitive", P, depth))
        print(P, depth, "local primitive upper in 1e-12 units", -(-result*10**12//1))
    print("Depth 25 at three is imported from 448 (26), never recomputed here.")
    if not full:
        print("Use --full to recompute the 2/16 and 3/11 rows too.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    main(parser.parse_args().full)
