"""Independent forward recount of the two-clock paper's §11 table (Claude, 1 Jan 2027).
Row (d, Y, k, s, A, q): odd starts x in (Y/2, Y], x = A mod d, first valuation v in {4, 6},
whose first odd value <= 1 under S x = (3x+d)/2^v2(3x+d) is 1, reached after exactly k odd steps
with total valuation s, and with every proper intermediate odd vertex in (1, 3Y/8].
Reports the count and, per v, the minimum over all residues mod q of the count in that class."""
ROWS = [(1, 2**23, 36, 80, 0, 135), (7, 2**21, 35, 77, 5, 9), (23, 2**21, 29, 67, 1, 9), (5, 2**21, 21, 54, 3, 9)]

def v2(n):
    return (n & -n).bit_length() - 1

for d, Y, K, S_, A, q in ROWS:
    cap = 3 * Y // 8          # proper intermediate vertices must be <= 3Y/8 (3Y/8 is an integer here)
    per = {4: [0] * q, 6: [0] * q}
    least9 = {}
    total = 0
    start = Y // 2 + 1
    start += (start % 2 == 0)
    for x in range(start, Y + 1, 2):
        if d > 1 and x % d != A:
            continue
        n = 3 * x + d
        v = v2(n)
        if v not in (4, 6):
            continue
        z, k, s, ok = n >> v, 1, v, True
        while z > 1:
            if z > cap or k >= K:
                ok = False
                break
            n = 3 * z + d
            e = v2(n)
            z, k, s = n >> e, k + 1, s + e
        if ok and z == 1 and k == K and s == S_:
            total += 1
            per[v][x % q] += 1
            if x % 9 == 0 and v not in least9:
                least9[v] = x
    print(f"d={d} Y=2^{Y.bit_length()-1} k={K} s={S_} A={A} q={q}: starts {total}, "
          f"min for 4 = {min(per[4])}, min for 6 = {min(per[6])}, least start divisible by 9: v4 {least9.get(4)}, v6 {least9.get(6)}")
