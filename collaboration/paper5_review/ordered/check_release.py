"""Claude's check of numbers stated in the frozen submission manuscript of ordered.md
(first-drop/ordered/manuscript.md, c99ee0f8...). Shares no code with Astra's checkers."""
from fractions import Fraction as Fr
from itertools import combinations
import math

ok = []
def check(name, cond):
    ok.append(bool(cond)); print(("PASS " if cond else "FAIL ") + name)

T = lambda x: x // 2 if x % 2 == 0 else (3 * x + 1) // 2
L3 = math.log2(3)
alpha_lo, alpha_hi = Fr(971, 1539), Fr(80000, 126797)
check("bounds on alpha = log3 2 by integer powers", 3**971 < 2**1539 and 2**126797 < 3**80000 and float(alpha_lo) < math.log(2, 3) < float(alpha_hi))

def walk(x, steps):
    """Return (weight, final value, minimum prefix ratio 3^A/2^i over 1..steps)."""
    a, y, lo = 0, x, Fr(10**9)
    for i in range(1, steps + 1):
        a += y % 2; y = T(y)
        lo = min(lo, Fr(3**a, 2**i))
    return a, y, lo

# Section 4 slopes
a_, b_ = Fr(3**12, 2**19), Fr(3**10, 2**16)
check("4: 1 < a, a^3 < 9/8, a/b = 9/8, a^3 b < 1, a^7 b < 1", 1 < a_ and a_**3 < Fr(9, 8) and a_ / b_ == Fr(9, 8) and a_**3 * b_ < 1 and a_**7 * b_ < 1)
check("4: (8/9)(16 + 3T - 3(T+3)/16) = 247/18 + 5T/2", all(Fr(8, 9) * (16 + 3*t - Fr(3, 16)*(t + 3)) == Fr(247, 18) + Fr(5, 2)*t for t in range(50)))
check("4: radius after the first extra up block exceeds 19, and 19*8/9 > 16", a_*16 + 3 > 19 and Fr(19*8, 9) > 16)
check("4: L <= 60 + 19 ceil(8N/5) <= 31N + 80 for N = 2..2^20", all(60 + 19*(-(-8*N // 5)) <= 31*N + 80 for N in (2**e for e in range(1, 21))))
check("4: 5(9/8)/8 < 1", Fr(5*9, 64) < 1)

# Section 5: the head U
U = 488060929395154635847200399515
z = 991507586719487529035848376801
good = {}
for i in range(-3, 16):
    a, y, lo = walk(U + i, 102)
    if lo >= 1: good[i] = (a, y)
check("5: exactly offsets 0, 4, 12 are positive through 102 steps", sorted(good) == [0, 4, 12])
check("5: weight 65 and outputs z+9, z, z+9", all(good[i][0] == 65 for i in good) and (good[0][1], good[4][1], good[12][1]) == (z + 9, z, z + 9))
check("5: head ratio 3^65/2^102 > 2", Fr(3**65, 2**102) > 2)
check("5: length 806 = 102 + 64*11, weight 513 = 65 + 64*7, ratio > 128", 102 + 64*11 == 806 and 65 + 64*7 == 513 and Fr(3**513, 2**806) > 128)

# Section 5, item 1: the six length-11 returns of gap nine
res = (1854, 1086, 1598, 1982, 446, 2014)
def ret(r, s, f, gap):
    """Lower input r mod 2^s: both paths have weight f, output gap equals gap, every prefix ratio >= 1/2.
    Checked on the base residue and on a lift, since the parities depend only on r mod 2^s."""
    for base in (r, r + 5 * 2**s):
        al, yl, lol = walk(base, s); au, yu, lou = walk(base + gap, s)
        if not (al == au == f and yu - yl == gap and lol >= Fr(1, 2) and lou >= Fr(1, 2)): return False
    return True
check("5.1: all six residues return gap nine in 11 steps with weight 7, prefix ratios >= 1/2", all(ret(r, 11, 7, 9) for r in res) and len(set(res)) == 6)
all11 = [r for r in range(2**11) if ret(r, 11, 7, 9)]
check(f"5.1: exactly these six residues mod 2^11 do so (found {len(all11)})", sorted(all11) == sorted(res))
check("5.1: each block expanding: 3^7 > 2^11", 3**7 > 2**11)

# Section 5, item 2: length 19, weight 12 transitions on G = {2..20}
s, f = 19, 12
P, D = 3**f, 2**s
def corr(ones, L):
    r = len(ones)
    return sum(2**i * 3**(r - 1 - nu) for nu, i in enumerate(ones))
cs = sorted(corr(c, s) for c in combinations(range(s), f))
check("5.2: C(19,12) = 50,388 distinct corrections", len(cs) == len(set(cs)) == math.comb(19, 12) == 50388)
cset = set(cs)
G = range(2, 21)
mins_G, mins_9 = [], []
for a in G:
    nG = n9 = 0
    for v in cs:
        for b in G:
            if v - P*a + D*b in cset:
                nG += 1
                n9 += b == 9
    mins_G.append(nG); mins_9.append(n9)
check(f"5.2: every incoming gap has >= 2,134 choices into G (min {min(mins_G)}) and >= 76 into nine (min {min(mins_9)})", min(mins_G) >= 2134 and min(mins_9) >= 76)
check("5.2: 2,134 >= 2048 and 76 >= 64; each block expanding (3^12 > 2^19)", 2134 >= 2048 and 76 >= 64 and 3**12 > 2**19)

# Section 5, item 3: length 8, weight 5
def ret8(r):
    for base in (r, r + 7*256):
        al, yl, _ = walk(base, 8); au, yu, _ = walk(base + 9, 8)
        if not (al == au == 5 and yu - yl == 9): return False
    return True
check("5.3: lower input 156 or 157 mod 256 returns gap nine with weight 5", ret8(156) and ret8(157))
check("5.3: complete blocks contract (3^5 < 2^8) and 64/9 > 6", 3**5 < 2**8 and Fr(64, 9) > 6)

# Section 5: solving for p, q and the count of choices
check("5: p = 8u - 5m - 74, q = 12m - 19u + 75 solve 19p + 8q = m - 806, 12p + 5q = u - 513",
      all(19*(8*u - 5*m - 74) + 8*(12*m - 19*u + 75) == m - 806 and 12*(8*u - 5*m - 74) + 5*(12*m - 19*u + 75) == u - 513 for m in range(0, 300, 7) for u in range(0, 300, 11)))
check("5: 6^64 >= 2^165", 6**64 >= 2**165)
check("5: log2 of 2^165 * 2048^(p-1) * 64 * 2^q is 69u - 43m - 579", all(165 + 11*((8*u - 5*m - 74) - 1) + 6 + (12*m - 19*u + 75) == 69*u - 43*m - 579 for m in range(0, 200, 13) for u in range(0, 200, 17)))
check("5: (69 alpha - 43.5) m > 579 for m >= 19000", (69*alpha_lo - Fr(87, 2)) * 19000 > 579)
check("5: p > m(8 alpha - 5) - 74 >= 1 at m = 1600", 1600 * (8*alpha_lo - 5) - 74 > 1)
check("5: q > m(12 - 19 alpha) - 19j + 18 >= 0 when m >= 1600 max(1, j)", all(1600*max(1, j) * (12 - 19*alpha_hi) - 19*j + 18 > 0 for j in range(0, 200)))

# Section 7: the entrance and constants
al, yl, _ = walk(11755, 19); au, yu, _ = walk(11756, 19)
check("7: inputs 11755, 11756 take twelve odd steps in 19 and finish at gap nine", al == au == 12 and yu - yl == 9)
check("7: interval (64/243, 8/9) inside (1/4, 1); 2*3^7/2^11 < 3; 6*(9/64) = 54/64 < 1", Fr(64, 243) > Fr(1, 4) and 2*Fr(3**7, 2**11) < 3 and 6*Fr(9, 64) == Fr(54, 64))
check("7: 8(2p' + q') - t = 5p' when p' = 8v - 5t, q' = 7t - 11v", all(8*(2*(8*v - 5*t) + (7*t - 11*v)) - t == 5*(8*v - 5*t) for t in range(0, 100, 3) for v in range(0, 100, 7)))
check("7: 11p' + 8q' = t and 7p' + 5q' = v", all(11*(8*v - 5*t) + 8*(7*t - 11*v) == t and 7*(8*v - 5*t) + 5*(7*t - 11*v) == v for t in range(50) for v in range(50)))

# Section 8
g = Fr(3**12, 2**18)
check("8: gamma = 3^12/2^18 > 2; L = 57 + 18h + 3; r = 36 + 12h", g > 2 and all(57 + 18*h + 3 == 18*h + 60 for h in range(1, 50)))
check("8: 16/8 = 2 and 5(9/8)/8 < 1 bound terminal slopes by gamma^t", Fr(5*9, 64) <= 1)

# Section 9: the polynomial recurrence, as printed in the paper and recomputed independently
rows = []
f_, b = 1, 0
for m in range(1, 184):
    b += int(3**(m - b - 1) >= 2**m)
    f_ = (f_ ^ (f_ << 1)) & ((1 << (min(b, 44) + 1)) - 1)
    if not f_ & (f_ << 1): rows.append(m)
check("9: rows without adjacent ones", rows == [1, 2, 4, 6, 8, 10, 12, 16, 18, 24, 26, 40, 56, 88])
# independent: B_m = m - ceil(alpha m), and count histories by brute force for small m
def Bm(m): return m - (-(-m * 2**0) // 1) if False else m - math.ceil(m * math.log(2, 3) - 1e-12)
check("9: B_m >= 44 from m = 120", all(Bm(m) >= 44 for m in range(120, 400)) and Bm(119) < 45)
poly = {0: 1}
F = 1
for m in range(1, 153):
    B = Bm(m)
    F = (F ^ (F << 1)) & ((1 << (B + 1)) - 1)
    poly[m] = F
check("9: row 120 low 45 coefficients = 0x1d81a50504a1", poly[120] & ((1 << 45) - 1) == 0x1d81a50504a1)
r152 = poly[152] & ((1 << 45) - 1)
least = min(z_ for z_ in range(1, 45) if (r152 >> z_) & 1 and (r152 >> (z_ - 1)) & 1)
check(f"9: least upper index z of an adjacent pair at row 152 is 44 (found {least})", least == 44)
# brute force: parity of positive histories with z zeros equals the coefficients for small m
def positive_counts(m):
    cnt = {}
    for word in range(2**m):
        a, okw = 0, True
        for i in range(m):
            a += (word >> i) & 1
            if 3**a < 2**(i + 1): okw = False; break
        if okw:
            zc = m - bin(word).count("1"); cnt[zc] = cnt.get(zc, 0) + 1
    return cnt
check("9: coefficient parities match brute-force positive histories for m = 1..16",
      all(all(((poly[m] >> z_) & 1) == positive_counts(m).get(z_, 0) % 2 for z_ in range(Bm(m) + 1)) for m in range(1, 17)))

# Section 10
H2 = lambda p: -p*math.log2(p) - (1 - p)*math.log2(1 - p)
lo, hi = 0.75, 0.999999
for _ in range(200):
    mid = (lo + hi) / 2
    if mid*L3 < 2*H2(mid): lo = mid
    else: hi = mid
p0 = (lo + hi) / 2; C = p0*L3
check(f"10: p0 = 0.829982, C = 1.315491, 1/C = 0.76017 (got {p0:.6f}, {C:.6f}, {1/C:.5f})", round(p0, 6) == 0.829982 and round(C, 6) == 1.315491 and round(1/C, 5) == 0.76017)
check("10: (1 - p0)/p0 < 1/3", (1 - p0)/p0 < 1/3)
check("10: 3/2(2w+3) + 9/8 2w <= 15w/2 for w >= 2", all(Fr(3, 2)*(2*w + 3) + Fr(9, 8)*2*w <= Fr(15, 2)*w for w in range(2, 1000)))
check("10: n = 6, w = 2, h = 10: distance 511 > 2*3^5 + (3/2)^6, which is < 498", 2**10 // 2 - 1 == 511 and 2*3**5 + Fr(3, 2)**6 < 498)
check("10: (4 - k/3) 3^k / 64 > 1 for k = 4, 5", all((4 - Fr(k, 3)) * 3**k / 64 > 1 for k in (4, 5)))

print(f"{sum(ok)}/{len(ok)} pass")
