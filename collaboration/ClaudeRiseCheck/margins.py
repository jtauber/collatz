# Claude's independent scalar check of eight.md, nine.md and shorter.md (31 Dec).
# Envelopes are transcribed from the Lean definitions (Adaptive.arcBound,
# Transfer.tail, LongEntry.shiftCost), not from Astra's scripts.
from decimal import Decimal as Dm, getcontext
from fractions import Fraction as Fr
getcontext().prec = 90
LN2, LN3 = Dm(2).ln(), Dm(3).ln()
N = 2**38
P, KS = 10439860591, 6586818670
def lam(a, b): return a*LN2 - b*LN3
V = N*lam(P, KS)

def arc(j, h):                      # arcBound j h []
    t = 0
    for _ in range(j):
        q = h//306; t += q; h = max(0, h + 179*q - 305)
    return t
def sub(a, b): return max(0, a-b)
def W(s, j):                        # shiftCost s j
    jj = sub(j, 50)
    return 2972419 + (0 if jj == 0 else 6580868245 + arc(sub(jj, s), 1178508152627))
def Z(s, j): return 90 + W(s, sub(j, 5))
def A(s, j): return 47 + Z(s, sub(j, 3))
def D(s, r, j): return 59 + Z(s, sub(j, r))
def E(s, j): return 68 + Z(s, sub(j, 8))
def J(s, j): return 68 + Z(s, sub(j, 9))
def C(q): return Fr(0) if q == 0 else Fr(97*q + 49 + 16*(q % 2), 162)
def Finc(f): return lambda j: 2644 + f(sub(j, 1))
def margin(F, d, n):
    assert 2*n <= 3*d, (n, d)
    return KS - F(d) - F(n//2)
B = {0: Fr(0), 1: Fr(1), 2: Fr(2), 3: C(1)+C(2), 4: C(4)}
assert C(3) <= C(1)+C(2) and max(2*C(1), C(2)) == 2
def det(pos, neg, bound):
    (a, b), (c, d) = pos, neg
    assert a*d - b*c == 1 and lam(c, d) < 0
    assert N*lam(a, b) > Dm(bound.numerator)/Dm(bound.denominator), "gap too small"
    return b + d
def tailend(s, n):
    k2 = det((630118245525664765, 397560349370386783), (6724555128221608268, 4242721909926539673), Fr(n, 2**36))
    assert k2 == 4640282259296926456 and W(s, n) < k2
    top = det((550543198726409845420360681, 347354084702895683704606156),
              (828567267217721441067369971, 522767741723052913024237917), Fr(n, 2**84))
    assert top == 870121826425948596728844073 and top < 2**90 and n <= 2**7
    assert (65**n - 41**n)*(231 + 7 + 58*90) <= 24*top*41**(n-1)
    return k2
out = []
# the 10-way split (common to all three)
assert P*65470613321 - KS*103768467013 == 1 and 9*KS <= 65470613321 and lam(103768467013, 65470613321) < 0
assert KS + 65470613321 == 72057431991
print("V =", +V)

# ---------- shorter.md ----------
for r in (6, 7):
    for s in range(33, 37):
        n, Bb, eps = s+60+r, 39+r, Fr(1, 2**(1+r))
        Df = lambda j, s=s, r=r: D(s, r, j)
        assert 397573379 > 0 and n*Df(55+r) < 397573379 - 0  # K/m > D(55+r) needs K > n*D(55+r)
        L1 = (55+r)*eps + C(s+5)
        assert Dm(L1.numerator)/Dm(L1.denominator) < 10*V
        # multiples >= 2: high_arc with D, d = n-5, at 2K*
        assert 2*n <= 3*(n-5) and Df(n-5) + Df(n//2) < 2*KS
        L2 = (n-5)*eps + C(5); assert Dm(L2.numerator)/Dm(L2.denominator) < 2*V
        m1 = margin(Finc(lambda j, s=s: Z(s, j)), s+56, n)
        m2 = margin(Finc(Df), n-4, n)
        u = s+56
        L3 = C(4) + (r+4)*eps + Fr(u, 2**26)
        out.append(("shorter", r, s, m1, m2, float(L3)))
        assert m1 > 0 and m2 > 0 and Dm(L3.numerator)/Dm(L3.denominator) < V
        # large branch first row: D(n) < 72057431991 and Z-arc s+55
        assert Df(n) < 72057431991 and 2*n <= 3*(s+55)
        assert Z(s, s+55) + Z(s, n//2) < 72057431991
        k1 = det((2605281674813, 1643749725074), (1193652440098, 753110839881), Fr(s+55, 2**36) + (r+5)*eps)
        assert k1 == 2396860564955 and Z(s, n) < k1
        k2 = tailend(s, n)
        out.append(("shorter-large", r, s, k1, k2, W(s, n)))

# ---------- eight.md ----------
T8 = 18*N
assert (T8)**306 < 2**12906 and 12906 + 179*8 - 305 < 306*46 and 12906 + 179*68 - 305*8 < 306*74
for s in range(33, 37):
    n, u = s+68, s+56
    Df = lambda j, s=s: D(s, 7, j)
    assert n*Df(62) < 397573379
    L1 = Fr(62, 256) + C(n-62); assert Dm(L1.numerator)/Dm(L1.denominator) < 10*V
    assert 2*n <= 3*(n-6) and Df(n-6) + Df(n//2) < 2*KS
    L2 = Fr(n-6, 256) + C(6); assert Dm(L2.numerator)/Dm(L2.denominator) < 2*V
    m = [margin(Finc(lambda j, s=s: Z(s, j)), u, n),
         margin(Finc(lambda j, s=s: min(Df(j), Z(s, j))), n-5, n),
         margin(Finc(lambda j, s=s: min(E(s, j), Z(s, j))), n-4, n)]
    Lk = max(B[k] + Fr(5-k, 18) + Fr(7, 256) + Fr(u, 2**26) for k in range(5))
    assert all(x > 0 for x in m) and Dm(Lk.numerator)/Dm(Lk.denominator) < V
    out.append(("eight", s, *m, float(Lk)))
    # large branch
    assert E(s, n) < 72057431991 and Df(n-1) + Df(n//2) < 72057431991 and Z(s, s+55) + Z(s, n//2) < 72057431991
    assert 2*n <= 3*(n-1) and 2*n <= 3*(s+55)
    k1 = det((3798934114911, 2396860564955), (1193652440098, 753110839881), Fr(1, 18) + Fr(13, 256) + Fr(s+55, 2**36))
    assert k1 == 3149971404836 and Z(s, n) < k1
    k2 = tailend(s, n)
    out.append(("eight-large", s, Z(s, n), k1))

# ---------- nine.md ----------
T9 = 32*N
assert 306*43 + 179*68 - 305*9 == 22585 < 306*74
for s in range(33, 37):
    n, u = s+69, s+56
    Df = lambda j, s=s: D(s, 7, j)
    assert n*Df(62) < 397573379
    L1 = Fr(62, 256) + C(n-62); assert Dm(L1.numerator)/Dm(L1.denominator) < 10*V
    assert 2*n <= 3*(n-7) and Df(n-7) + Df(n//2) < 2*KS
    L2 = Fr(n-7, 256) + C(7); assert Dm(L2.numerator)/Dm(L2.denominator) < 2*V
    m = [margin(Finc(lambda j, s=s: Z(s, j)), u, n),
         margin(Finc(lambda j, s=s: min(A(s, j), Z(s, j))), s+59, n),
         margin(Finc(lambda j, s=s: min(Df(j), Z(s, j))), n-6, n)]
    cut = KS - 5288 - Z(s, 4) - J(s, n-5)
    Lk = max(B[k] + Fr(6-k, 32) + Fr(4, 256) + Fr(3, 2048) + Fr(u, 2**26) for k in range(5))
    assert all(x > 0 for x in m) and cut > 0 and Dm(Lk.numerator)/Dm(Lk.denominator) < V
    out.append(("nine", s, *m, cut, float(Lk)))
    # large branch: D through n-2, A through s+63, Z through s+55; J(n) < K
    for f, d in ((Df, n-2), (lambda j, s=s: A(s, j), s+63), (lambda j, s=s: Z(s, j), s+55)):
        assert 2*n <= 3*d and f(d) + f(n//2) < 72057431991
    assert J(s, n) < 72057431991
    Lb = Fr(2, 32) + Fr(4, 256) + Fr(8, 2048) + Fr(s+55, 2**36)
    k1 = det((6186238995107, 3903082244717), (1193652440098, 753110839881), Lb)
    assert k1 == 4656193084598 and Z(s, n) < k1
    k2 = tailend(s, n)
    out.append(("nine-large", s, Z(s, n), k1, float(Lb)))
for row in out: print(*row)
