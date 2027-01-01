"""Independent integer certificate for CutoffBound/bound.md (body 9f33c7881dd1), written before reading
product.py or check.py. It bounds sum_{h>=34} C_h on a grid twice as fine as the note's (1024 points per
octave, 8192 initial bins) and then the log product in (1). Every rounding is upward and every comparison
is between integers or Fractions.

    python3 -I -B bound_check.py [D] [BINS] [L]      defaults 1024 8192 330
"""
import sys
from fractions import Fraction as F

D = int(sys.argv[1]) if len(sys.argv) > 1 else 1024      # grid points per octave above K
N0 = int(sys.argv[2]) if len(sys.argv) > 2 else 8192     # initial bins of [0, K]
L = int(sys.argv[3]) if len(sys.argv) > 3 else 330       # steps before the fractional-moment tail
K, J = 7, 38
H = 2**J
QN, QD = 3 * H + 1, H                                    # q' = 3 + 1/H, the largest odd multiplier (times 2)


def up(num, den):
    """Least grid index i >= 1 with K 2^(i//D) (1 + (i%D)/D) >= num/den, or 0 if num/den <= K (killed)."""
    if num <= K * den:
        return 0
    a = 0
    while num > (K * den) << (a + 1):                    # value > K 2^(a+1)
        a += 1
    # value in (K 2^a, K 2^(a+1)]: need r with K 2^a (D + r)/D >= value, r in 1..D
    r = -((-num * D) // ((K * den) << a)) - D
    assert 1 <= r <= D
    return a * D + r


# first step: only an odd departure can survive; z1 = q'(z0 + 1)/2 with z0 = k K / N0 (right endpoints)
v = {}
for k in range(1, N0 + 1):
    i = up(QN * (k * K + N0), 2 * QD * N0)
    if i:
        v[i] = v.get(i, 0) + 1
succ = {}


def odd(i):                                              # grid successor of an odd step from grid index i
    j = succ.get(i)
    if j is None:
        a, r = divmod(i, D)
        # g = K 2^a (D + r)/D;  z' = q'(g + 1)/2 = QN (K 2^a (D + r) + D) / (2 QD D)
        j = succ[i] = up(QN * ((K * (D + r)) << a) + QN * D, 2 * QD * D)
        assert i < j <= i + D                            # the multiplier on live states is below 2
    return j


partial = F(0)                                           # sum of the bounds on C_h, 34 <= h <= L
h = 1
while True:
    if h >= J - 4:
        partial += F(sum(v.values()) * K, N0 << h)
    if h == L:
        break
    w = {}
    for i, c in v.items():
        if i > D:                                        # an even step halves: index i - D, killed at or below K
            w[i - D] = w.get(i - D, 0) + c
        j = odd(i)
        w[j] = w.get(j, 0) + c
    v, h = w, h + 1

# tail: E[(z/K)^(1/3); alive] contracts by rho = (1 + q^(1/3)) / (2 2^(1/3)) per step, q = q'(1 + 1/K)
q = F(QN, QD) * F(K + 1, K)
rho = F(499, 500)
A = F(12599, 10000); assert A**3 < 2                     # A < 2^(1/3)
t = 2 * rho * A - 1; assert t > 0 and t**3 > q           # so 1 + q^(1/3) < 2 rho A < 2 rho 2^(1/3)
# cube root of a grid value in units of K is at most 2^ceil(i/(3D)), since the grid value at 3Dc is K 8^c
tail = rho / (1 - rho) * F(sum(c << (-(-i // (3 * D))) for i, c in v.items()) * K, N0 << L)

cls = [sum(F(1, j) for j in range(16, 32) if j % 3 == s) for s in range(3)]
B = sum(cls) - min(cls)
ends = F((K + 1) * (J - 4 + 3), H)
total = (B * (partial + tail) + ends) / 3
c12 = lambda x: -((-x.numerator * 10**12) // x.denominator)   # ceiling in units of 1e-12
print(f"grid {D} per octave, {N0} bins, {L} steps; live grid points at the end: {len(v)}, largest index {max(v)}")
print("upper bounds in units of 1e-12:")
print(f"  shell B      {c12(B)}")
print(f"  partial      {c12(partial)}")
print(f"  tail         {c12(tail)}")
print(f"  ends         {c12(ends)}")
print(f"  log product  {c12(total)}")
ok = total < F(147, 1000) and F(9, 7) * F(7, 6) == F(3, 2)
print("(1) holds with this certificate:", total < F(147, 1000))
sys.exit(0 if ok else 1)
