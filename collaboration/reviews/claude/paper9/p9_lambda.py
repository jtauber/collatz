"""Paper 9 review, section 7.5: independent check of the excess bounds.

Lambda <= sum_{j>=m} p_j, where p_j is the fair probability that every
nonempty prefix of a j-step shortcut parity word has gain 3^k/2^j > 1.
Exact rational sum for m <= j <= 1024, then the tail bound
sum_{j>1024} (29/30)^j = 30 (29/30)^1025.  Also checks the Markov
constant (27/20)/(17/10)^(63/100) <= 29/30 and that survival forces
k > 63 j / 100.  Pure Python integers and fractions.
"""
from fractions import Fraction
from decimal import Decimal, getcontext
import math

JMAX = 1024
getcontext().prec = 60

# a[k] = number of surviving words of the current length j with k odd steps
a = {0: 1}
p = {}
for j in range(1, JMAX + 1):
    b = {}
    for k, c in a.items():
        for kk in (k, k + 1):           # even step keeps k, odd step adds one
            if 3 ** kk > 2 ** j:
                b[kk] = b.get(kk, 0) + c
    a = b
    p[j] = Fraction(sum(a.values()), 2 ** j)
    # survival forces k > 63 j / 100
    assert all(100 * k > 63 * j for k in a), j

# Markov constant: ((27/20)/(17/10)^(63/100))^100 <= (29/30)^100 in exact integers
lhs = Fraction(27, 20) ** 100 / Fraction(17, 10) ** 63
rhs = Fraction(29, 30) ** 100
assert lhs <= rhs
print("Markov constant: (27/20)/(17/10)^0.63 = %.9f <= 29/30 = %.9f"
      % (27 / 20 / 1.7 ** 0.63, 29 / 30))
# p_j <= (29/30)^j at every computed j (sanity check of the Markov bound)
assert all(p[j] <= Fraction(29, 30) ** j for j in range(1, JMAX + 1))
print("p_j <= (29/30)^j for 1 <= j <= %d: True" % JMAX)

tail = 30 * Fraction(29, 30) ** (JMAX + 1)
for m, claim in ((38, Fraction(122351, 10 ** 6)), (71, Fraction(21859, 10 ** 6))):
    s = sum(p[j] for j in range(m, JMAX + 1))
    up = s + tail
    print("m = %d: sum_{m<=j<=1024} p_j = %s, tail < %.3e, bound = %s < %s: %s"
          % (m, Decimal(s.numerator) / Decimal(s.denominator),
             float(tail), Decimal(up.numerator) / Decimal(up.denominator),
             claim, up < claim))
    assert up < claim
print("PASS")
