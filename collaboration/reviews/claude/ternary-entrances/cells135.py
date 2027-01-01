"""§6: clock cells (k, s) at which landings at 1 from (Y/2, Y], Y = 2^23, with proper intermediate
odd vertices in (1, 3Y/8] and at most 240 odd steps, cover all 135 classes mod 135 in both the
v = 4 and v = 6 samples.  Claude's independent forward count."""
from collections import defaultdict
Y = 2 ** 23
cap = 3 * Y // 8
cells = defaultdict(lambda: (set(), set()))
n4 = n6 = 0
for x in range(Y // 2 + 1, Y + 1, 2):
    y = 3 * x + 1
    v = (y & -y).bit_length() - 1
    if v not in (4, 6):
        continue
    z, s, k = y >> v, v, 1
    while z != 1 and 1 < z <= cap and k < 240:
        y = 3 * z + 1
        e = (y & -y).bit_length() - 1
        z, s, k = y >> e, s + e, k + 1
    if z == 1:
        cells[k, s][0 if v == 4 else 1].add(x % 135)
        if v == 4:
            n4 += 1
        else:
            n6 += 1
full = sorted(c for c, (a, b) in cells.items() if len(a) == 135 and len(b) == 135)
print("landings with v = 4, 6:", n4, n6)
print("cells covering all 135 classes in both samples:", len(full), full)
