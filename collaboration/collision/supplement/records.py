"""Exact test of the common-prefix formula (16), with no exponent cutoff."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache

N = 11


def check(ok, *msg):
    if not ok:
        raise ArithmeticError(msg)


# Generate in reverse order. Every suffix must have multiplier above 1.
# At each extension the positivity constraint gives a finite exact alphabet.
def records():
    levels = [[((), Q(1), Q(0))]]
    for _ in range(N):
        new = []
        for w, g, b in levels[-1]:
            e = 1
            while 3*g > 2**e:
                new.append(((e,)+w, 3*g/2**e, (3*b+1)/2**e))
                e += 1
        levels.append(new)
    return levels


def residue(b, m):
    return b.numerator * pow(b.denominator, -1, m) % m


# Direct LHS. At depth k+1 record words transport functions of one further
# ternary digit. Different lengths are compared by reduction modulo 3^(i+1).
def image(level, k, f):
    result = defaultdict(Q)
    for _, g, b in level:
        for x, val in enumerate(f):
            result[residue(b+g*x, 3**(k+1))] += g*val
    return result


# Independently evaluate a suffix pair by removing the affine letters
# successively. On the common cylinder use its three child representatives.
def decode(y, w):
    for e in w:
        y, rem = divmod(y*2**e-1, 3)
        check(rem == 0, 'not in cylinder')
    return y % 3


def suffix_pairs(left, right, i, j, f, h):
    lookup = defaultdict(list)
    for a, g, b in left:
        lookup[residue(b, 3**i)].append((a, g))
    weights = defaultdict(Q)
    for w, t, z in right:
        y = residue(z, 3**j)
        for a, g in lookup[y % 3**i]:
            if a and w and a[0] == w[0]:
                continue
            s = sum(f[decode(x, a)] * h[decode(x, w)]
                    for x in (y, y+3**j, y+2*3**j))
            weights[min(g, t)] += g*t*s/3**(j+1)
    return weights


# Independent tilted walk with rational state probabilities. No record list.
@lru_cache(None)
def survive(t):
    states = {0: Q(1)}
    probs = [Q(1)]
    for k in range(1, N+1):
        next_states = defaultdict(Q)
        for total, mass in states.items():
            d = total+1
            while 2**d < t*3**k:
                next_states[d] += mass * Q(3, 4**(d-total))
                d += 1
        states = next_states
        probs.append(sum(states.values(), Q(0)))
        check(probs[-1] <= probs[-2], 'survival increased')
    return probs


def test(R, f, h):
    left = [image(level, i, f) for i, level in enumerate(R)]
    right = [image(level, j, h) for j, level in enumerate(R)]
    tested = strict = nonzero = wrong_prefix = wrong_empty = 0
    for d in range(N+1):
        terms = []
        for i in range(N+1-d):
            j = i+d
            raw = sum(value*left[i].get(y % 3**(i+1), Q(0))
                      for y, value in right[j].items())/3**(j+1)
            part = suffix_pairs(R[i], R[j], i, j, f, h)
            terms.append(part)
            formula = sum(value*survive(t)[i-k]
                          for k, row in enumerate(terms) for t, value in row.items())
            check(formula == raw, 'identity', i, j, f, h)
            lower = sum(sum(row.values())*survive(Q(1))[i-k]
                        for k, row in enumerate(terms))
            if min(f+h) >= 0:
                check(lower <= raw, 'lower bound', i, j)
            strict += int(lower < raw)
            nonzero += int(i > 0 and sum(part.values()) != 0)
            wrong_prefix += int(lower != raw)
            wrong_empty += int(bool(sum(terms[0].values())*survive(Q(1))[i]))
            tested += 1
    check(wrong_prefix and wrong_empty, 'controls failed')
    print('signed' if min(f+h)<0 else 'positive', 'identities', tested,
          'nonempty interactions', nonzero, 'record-only mismatches', wrong_prefix,
          'omitted-base mismatches', wrong_empty)
    if f == h == (1, 1, 1):
        check((tested, nonzero, strict) == (78, 55, 44), 'baseline totals')


if __name__ == '__main__':
    R = records()
    print('record counts', *(len(row) for row in R))
    for k, level in enumerate(R):
        check(sum(g*g/3**k for _, g, _ in level) == survive(Q(1))[k],
              'tilted probability', k)
    check(((2, 1), Q(9, 8), Q(5, 8)) in R[2], 'short record')
    check(((2, 3, 1, 1, 1, 1), Q(729, 512), Q(761, 512)) in R[6], 'long record')
    check(residue(Q(5, 8), 9) == residue(Q(761, 512), 9) == 4, 'cell')
    check(survive(Q(3, 2))[1] == Q(15, 16) and survive(Q(1))[1] == Q(3, 4), 'prefix')
    print('shared nonrecord witness (2,1) and (2,3,1,1,1,1), coefficient 15/16 vs 3/4')
    test(R, (1, 1, 1), (1, 1, 1))
    test(R, (-2, 1, 4), (5, -3, 2))
    test(R, (1, -1, 0), (0, 3, -3))
    print('records PASS')
