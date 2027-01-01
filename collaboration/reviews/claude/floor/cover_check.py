"""Independent check of the finite covers in floor.md section 4.

Written by Claude (review subagent) for the second review of
collaboration/astra-31/floor.md.  Shares no code with floor.py.

Run from the repository root:
    python3 -I -B collaboration/reviews/claude/floor/cover_check.py

For k in {4,5} and first valuation v in {4,6}, enumerate cumulative
valuation vectors 0=u_0<u_1=v<u_2<...<u_{k-1} with u_2..u_{k-1} an
increasing subset of [v+1, 2k+13], keep those with 8*3^i <= 3*2^{u_i}
for 1<=i<k, and compute c(u)=sum_i 3^{k-1-i} 2^{u_i} mod 3^k.  We check
that every unit residue mod 3^k is hit, and record for each residue the
least possible u_{k-1}; the table in the note reports the largest of
these minima.  We also report what happens with a smaller top of range,
so that the margin of the stated range is visible.
"""
from itertools import combinations


def c_of(u, k):
    return sum(3 ** (k - 1 - i) * 2 ** u[i] for i in range(k))


def admissible(u, k):
    # 8*3^i <= 3*2^{u_i} for 1 <= i < k
    return all(8 * 3 ** i <= 3 * 2 ** u[i] for i in range(1, k))


def cover(k, v, top):
    mod = 3 ** k
    units = {r for r in range(mod) if r % 3}
    best = {}
    count = 0
    for rest in combinations(range(v + 1, top + 1), k - 2):
        u = (0, v) + rest
        if not admissible(u, k):
            continue
        count += 1
        r = c_of(u, k) % mod
        assert r % 3 != 0  # c(u) is always a unit mod 3
        last = u[k - 1]
        if r not in best or last < best[r]:
            best[r] = last
    hit = set(best)
    return count, len(hit), hit == units, (max(best.values()) if hit == units else None), len(units)


print("Section 4 covers (range [v+1, 2k+13]):")
for k in (4, 5):
    for v in (4, 6):
        top = 2 * k + 13
        cnt, nhit, full, mx, nunits = cover(k, v, top)
        print(f"k={k} v={v} top={top} vectors={cnt} residues hit={nhit}/{nunits} "
              f"full={full} max over residues of least u_(k-1)={mx}")

print()
print("Least top of range that still gives a full cover:")
for k in (4, 5):
    for v in (4, 6):
        top = v + k - 2
        while True:
            cnt, nhit, full, mx, nunits = cover(k, v, top)
            if full:
                break
            top += 1
        print(f"k={k} v={v} least full top={top} (stated top {2 * k + 13})")

print()
# Consequences used in the text.
# s at depth 4 and 5: H=2^s z/3^k > Y/2 >= 2^18 z gives 2^s > 81*2^18.
s4 = next(s for s in range(100) if 2 ** s > 81 * 2 ** 18)
print("least s with 2^s > 81*2^18:", s4, " depth five gives s+2 =", s4 + 2)
for k, smin in ((4, s4), (5, s4 + 2)):
    print(f"k={k}: last valuation >= s - (2k+13) = {smin - (2 * k + 13)}")
# c(u)/2^s <= (1/16) sum_{i<k} (3/2)^i < 1
from fractions import Fraction as F
for k in (4, 5):
    b = F(1, 16) * sum(F(3, 2) ** i for i in range(k))
    print(f"k={k}: (1/16)*sum (3/2)^i = {b} = {float(b):.6f} < 1: {b < 1}")
# H(1-1/z) > Y/2 when H >= 3Y/5 and z >= 11
print("(3/5)*(1-1/11) =", F(3, 5) * (1 - F(1, 11)), "> 1/2:", F(3, 5) * (1 - F(1, 11)) > F(1, 2))
# switch: H in (Y/2, 3Y/5) times 4/3 lies in [3Y/5, Y]
print("(1/2)*(4/3) =", F(1, 2) * F(4, 3), " (3/5)*(4/3) =", F(3, 5) * F(4, 3))
# intermediate vertices: 3Y/8 + (3/2)^4 < Y for Y >= 2^19*11
print("3Y/8+(3/2)^4 < Y at Y=2^19*11:", F(3, 8) * 2 ** 19 * 11 + F(3, 2) ** 4 < 2 ** 19 * 11)
# reverse: after r<=3 inverse steps from x_{k-1}>=(16z-1)/3, value+1 >= (2/3)^r (16z+2)/3
# need > z+1 for z >= 11
ok = all(F(2, 3) ** r * F(16 * z + 2, 3) > z + 1 for z in range(11, 2000, 2) for r in range(4))
print("(2/3)^r (16z+2)/3 > z+1 for r<=3, odd z in [11,2000):", ok)
