from fractions import Fraction as F
def S(x):
    y = 3 * x + 1; s = 0
    while y % 2 == 0: y //= 2; s += 1
    return y, s
Y = 109
exits = {}
for x in range(1, Y + 1, 2):
    z, k, s, path, seen = x, 0, 0, [x], set()
    while z <= Y:
        if z in seen: z = None; break
        seen.add(z); z, d = S(z); k += 1; s += d; path.append(z)
    if z is None: continue
    exits.setdefault(z, []).append((F(3**k, 2**s * z), x, path))
ws = sorted(exits[161], reverse=True)
print("starts exiting at 161:", len(ws), [x for _, x, _ in ws])
for w, x, p in ws: print(x, w, float(w), p)
print("e_109(161) == 3^6/(2^7*161):", ws[0][0] == F(3**6, 2**7 * 161))
print("gains into 41: from 27", F(41, 27), "approx 3/2; from 109", F(41, 109), "approx 3/8; as 3^k/2^s:", F(3, 2), F(3, 8))
