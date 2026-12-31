"""Recompute every number stated in the Searches lessons 1-8 (site/pages/learn/)."""
import math
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec = 60
ok = []
def check(name, cond):
    ok.append((name, bool(cond)))
    if not cond: print("FAIL", name)
T = lambda n: (3*n+1)//2 if n % 2 else n//2
def parities(x, k):
    out = []
    for _ in range(k): out.append(x % 2); x = T(x)
    return out

# Lesson 1: two-adic
check("1: 5*13 = 65 = 4*16+1", 5*13 == 65 == 4*16+1)
y = 1; seq = [1]
for _ in range(3): y = y*(2-3*y); seq.append(y)
check("1: Newton 1, -1, -5, -85", seq == [1, -1, -5, -85])
check("1: 3*(-85) = 1 mod 256", (3*-85) % 256 == 1)
check("1: 1/3 mod 2^16 = 43691", pow(3, -1, 2**16) == 43691)
check("1: 1/3 digits ...1010101011", format(43691, "016b") == "1010101010101011")
check("1: 3*43 = 129 = 2*64+1", 3*43 == 129 == 2*64+1)
check("1: 21 has parities 100000", parities(21, 6) == [1,0,0,0,0,0])
check("1: 21 smallest such", all(parities(x, 6) != [1,0,0,0,0,0] for x in range(1, 21)))
check("1: 1 -> 2 -> 1 is 10 repeated", parities(1, 6) == [1,0,1,0,1,0])
check("1: (9n+5)/8 = n gives -5", F(9*-5+5, 8) == -5)
check("1: -5 loop", (3*-5+1)//2 == -7 and (3*-7+1)//2 == -10 and -10//2 == -5)

# Lesson 2: telescoping
check("2: 7 parities", parities(7, 12) == [1,1,1,0,1,0,0,1,0,0,0,1])
check("2: 1/27, 1/81 mod 256 = 19, 177", pow(27, -1, 256) == 19 and pow(81, -1, 256) == 177)
check("2: 19*(-8)+177*(-96) = -17144", 19*-8 + 177*-96 == -17144)
check("2: -17144 + 67*256 = 8", -17144 + 67*256 == 8)
check("2: 1/9, 1/27 mod 128 = 57, 19", pow(9, -1, 128) == 57 and pow(27, -1, 128) == 19)
check("2: 57*(-4)+19*(-48) = -1140 = 12 mod 128", 57*-4 + 19*-48 == -1140 and -1140 % 128 == 12)
check("2: 11 parities 1101001", parities(11, 7) == [1,1,0,1,0,0,1])
x = 11; chain = [x]
for _ in range(6): x = T(x); chain.append(x)
check("2: 11 -> 17 -> 26 -> 13 -> 20 -> 10 -> 5", chain == [11,17,26,13,20,10,5])

# Lesson 3: meet in the middle (search counts from rise7s.c, rerun today)
check("3: 2^45 odd starts ~ 35 trillion", round(2**45/1e12) == 35)
check("3: 8145060*68543140 ~ 5.6e14", round(8145060*68543140/1e14, 1) == 5.6)
check("3: ~a week at 1e9/s", 6 <= 8145060*68543140/1e9/86400 < 7)
check("3: 2900 + 336 - 51 = 3185", 2900 + 336 - 51 == 3185)
check("3: 68.5e6/2^27 ~ 0.5", round(68.5e6/2**27, 1) == 0.5)
check("3: ~26 comparisons", round(math.log2(68543140)) == 26)
check("3: join 40 + 31 = 71", sorted(a+b for a in (3,17,40) for b in (90,5,64,31) if 70 <= a+b <= 79) == [71])

# Lesson 4: heights and envelopes
check("4: 3^306 < 2^485", 3**306 < 2**485)
check("4: log2(3/2) = 0.5849625...", str(D(1.5).ln()/D(2).ln())[:9] == "0.5849625")
check("4: 306*log2 1.5 = 178.9985...", str(306*D(1.5).ln()/D(2).ln())[:8] == "178.9985")
cf = []; z = D(1.5).ln()/D(2).ln()
for _ in range(12): q = int(z); cf.append(q); z = 1/(z-q)
h, k = [0, 1], [1, 0]
for q in cf: h.append(q*h[-1]+h[-2]); k.append(q*k[-1]+k[-2])
check("4: 179/306 a convergent of log2 1.5", (179, 306) in zip(h, k))
ex = lambda B, P, r: 306*B + 179*P - 305*r
check("4: Z exit 37229, 103 below 306*122", ex(74, 90, 5) == 37229 and 306*122 - 37229 == 103)
check("4: D exit 22502, 142 below 306*74", ex(46, 59, 7) == 22502 and 306*74 - 22502 == 142)
check("4: A exit 22492, 152 below", ex(49, 47, 3) == 22492 and 306*74 - 22492 == 152)
check("4: price 60 exits 37 too high", ex(46, 60, 7) - 306*74 == 37)
check("4: six climbs 22501, 143 below", ex(45, 59, 6) == 22501 and 306*74 - 22501 == 143)
check("4: nine climbs 22585, 59 below", ex(43, 68, 9) == 22585 and 306*74 - 22585 == 59)
check("4: best price 59", (306*74 - 306*46 + 305*7)//179 == 59 and 306*46 == 14076 and 305*7 == 2135 and 22644 - 14076 + 2135 == 10703)

# Lesson 5: cost
C = lambda q: F(97*q + 49 + 16*(q % 2), 162)
check("5: C(1..4) = 1, 1.5, 2.198, 2.698", C(1) == 1 and C(2) == F(3, 2) and round(float(C(3)), 3) == 2.198 and round(float(C(4)), 3) == 2.698)
check("5: 97/162 ~ 0.6", round(97/162, 1) == 0.6)
check("5: 2^-26 ~ 0.000000015", round(2**-26, 9) == 1.5e-8)
N_, K_ = 10439860591, 6586818670
V = 2**38*(N_*D(2).ln() - K_*D(3).ln())
check("5: scaled gap 2.78262...", str(V)[:7] == "2.78262")
check("5: N/K agrees with log2 3 to ~20 places", 19 < -math.log10(abs(float(D(N_)/D(K_) - D(3).ln()/D(2).ln()))) < 21)
bill = C(4) + F(2, 32) + F(4, 256) + F(3, 2048) + F(92, 2**26)
check("5: bill rows", round(float(C(4)), 5) == 2.69753 and F(2, 32) == F(625, 10000) and 4/256 == 0.015625 and round(3/2048, 5) == 0.00146 and round(92/2**26, 7) == 1.4e-6)
check("5: bill < 2.777123 < V", bill < F(2777123, 10**6) and float(bill) < float(V))
layers = (C(4) - F(4, 32)) + 6*(F(1, 32) - F(1, 256)) + 10*(F(1, 256) - F(1, 2048)) + 13*(F(1, 2048) - F(1, 2**26)) + 105*F(1, 2**26)
check("5: layered charge equals the bill", layers == bill)
check("5: margin ~0.0055, under 1/5 of 1/32", round(float(V) - float(bill), 4) == 0.0055 and (float(V) - float(bill)) < (1/32)/5)
check("5: ten steps 0.983", round(1 - (2/3)**10, 3) == 0.983)
check("5: C(10) = 1019/162 ~ 6.29, 0.63 per climb", C(10) == F(1019, 162) and round(1019/162, 2) == 6.29 and round(1019/1620, 2) == 0.63)

# Lesson 6: small gap
lam = lambda a, b: a*D(2).ln() - b*D(3).ln()
check("6: 8*12 - 5*19 = 1", 8*12 - 5*19 == 1)
check("6: lambda(8,5) ~ 0.0521, lambda(19,12) ~ -0.0136", round(float(lam(8, 5)), 4) == 0.0521 and round(float(lam(19, 12)), 4) == -0.0136)
check("6: (27,17) = (8,5)+(19,12), lambda ~ 0.0386", 27*12 - 17*19 == 1 and 8*17 - 5*27 == 1 and round(float(lam(27, 17)), 4) == 0.0386)
check("6: smallest K with 0 < Lambda < lambda(8,5) is 17", [K for K in range(1, 18) if 0 < lam(math.ceil(K*math.log2(3)), K) < lam(8, 5)] == [17])
check("6: ln(4/3) ~ 0.288", round(float(lam(2, 1)), 3) == 0.288)
z = D(3).ln()/D(2).ln(); cf = []
for _ in range(25): q = int(z); cf.append(q); z = 1/(z-q)
h, k = [0, 1], [1, 0]
for q in cf: h.append(q*h[-1]+h[-2]); k.append(q*k[-1]+k[-2])
dens = k[2:]
check("6: denominators 1,1,2,5,12,41,53,306,665,15601", dens[:10] == [1,1,2,5,12,41,53,306,665,15601])
check("6: later 397573379, 6189245291, 6586818670, 65470613321, 137528045312", all(v in dens for v in (397573379, 6189245291, 6586818670, 65470613321, 137528045312)))
check("6: neighbour of (P,K*) and determinant 1", (103768467013, 65470613321) in zip(h, k) and N_*65470613321 - K_*103768467013 == 1)
check("6: B + D = 72057431991", K_ + 65470613321 == 72057431991)
check("6: almost ten-fold", 9 < 65470613321/6586818670 < 10)

# Lesson 7: high arcs
def endpoint(ks):
    m, K = len(ks), sum(ks); S = [F(0)]
    for x in ks: S.append(S[-1] + x - F(K, m))
    t = max(range(m), key=lambda i: S[i])
    return t, [str(v) for v in S], [sum(ks[(t-j+i) % m] for i in range(j)) for j in range(1, m+1)]
check("7: example 1,4,1,1,3", endpoint([1,4,1,1,3]) == (2, ['0','-1','1','0','-1','0'], [4,5,8,9,10]))
check("7: exercise 3,1,1,2,1,4", endpoint([3,1,1,2,1,4]) == (1, ['0','1','0','-1','-1','-2','0'], [3,7,8,10,11,12]))
D62 = 59 + 90 + 2972419
check("7: D(62) = 2972568", D62 == 2972568)
check("7: K/105 > 3.78 million > D(62)", 397573379/105 > 3.78e6 > D62 and 105*D62 < 397573379)
check("7: 62/256 + C(43) < 10 V", float(F(62, 256) + C(43)) < float(10*V))

# Lesson 8: backwards
check("8: 2*13+1 = 27", 2*13 + 1 == 27)
r = [(-pow(2, -l, 27)) % 27 for l in range(19)]
check("8: remainders 26,13,20,10,5,16,8,4,2,1,14 period 18", r[:11] == [26,13,20,10,5,16,8,4,2,1,14] and r[18] == r[0] and len(set(r[:18])) == 18)
check("8: l = 9 is the first with remainder 1", r.index(1) == 9)
check("8: 151 -> 227 -> 341 -> 512 -> 1 after 9 halvings", T(151) == 227 and T(227) == 341 and T(341) == 512 and 512 == 2**9)
check("8: 3^2645 between 2^4192 and 2^4193 (4,193 digits)", 2**4192 < 3**2645 < 2**4193 and (3**2645).bit_length() == 4193)
check("8: 2^(4095+64) < 3^2645", 2**(4095+64) < 3**2645)
check("8: ~2.55 million strides", round(N_/4096/1e6, 2) == 2.55)
check("8: probability ~2^-32, expected ~0.0005", round(4160 - 2645*math.log2(3)) == -32 and round(N_/4096*2**(4160 - 2645*math.log2(3)), 4) == 0.0005)
for d, t in ((3070318014, 94113436663961), (8448114174, 84925476297089)):
    v, w = 0, (pow(2, d, 3**60)*t + 1) % 3**60
    while w % 3 == 0: w //= 3; v += 1
    check(f"8: landing l={d} has 3-adic valuation exactly 50", v == 50 and t < 2**48 and d < N_)
check("8: 15 fingerprint", parities(15, 4) == [1,1,1,1] and 2**4*5 + 1 == 81)
check("8: l=2 needs remainder 20", r[2] == 20 and (2**2*1 + 1) % 27 != 0)
print(f"{sum(c for _, c in ok)}/{len(ok)} checks pass")
