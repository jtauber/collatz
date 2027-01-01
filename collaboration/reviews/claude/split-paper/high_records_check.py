"""Independent checks for the proposed Part IV section 11 of Paper 14 (split-paper/high-records.patch, body e8b3fdb52cc4).

A word e_1..e_l of positive letters covers the 3-adic unit x at depth l when
    x = sum_{j=1..l} 3^(j-1) 2^(-(e_1+...+e_j))  (mod 3^l).
C_l(x) is the least total of such a word. Peeling the first letter gives
    C_l(x) = min over e with 2^e x = 1 (mod 3) of  e + C_{l-1}((2^e x - 1) / 3 mod 3^(l-1)),
which is how the costs are computed here, separately from the authors' program. Checked:
  1. the increase C_{l+1} - C_l on adding one trit lies in {1, 2, 3, 4};
  2. |X_{l+1} - X_l| <= 3 for X_l = C_l - a l - (3 / (2 q)) log2(l + 1);
  3. the mean increase equals 2 - E[J_l] / 3, and E[J_l] is compared with 6 - 3 a;
  4. the step S_{l+1}(z) - S_l(z) = E[(X_{l+1} - X_l) 1{X_l >= z}] up to 3 U(|X_l - z| <= 3);
  5. the histograms against the archived SplitConverse/counts.txt, and from that file the two fractions quoted at (16, 31).
Run: python3 -I -B high_records_check.py
"""
import math
from collections import Counter
from fractions import Fraction
from pathlib import Path

DEPTH = 13
lo, hi = 1.5, 1.7
for _ in range(200):
    a = (lo + hi) / 2
    if a * math.log(a) - (a - 1) * math.log(a - 1) < math.log(3): lo = a
    else: hi = a
q = math.log2(a / (a - 1))
star = lambda l: a * l + 3 / (2 * q) * math.log2(l + 1)
print(f"a = {a:.6f}, q = {q:.6f}, alpha = 2a - 2 log2(3) = {2 * a - 2 * math.log2(3):.6f}, 6 - 3a = {6 - 3 * a:.6f}")

prev = None                      # C_{l-1} as a bytearray over residues mod 3^(l-1); 0 marks a nonunit
hists = {}
print(" l  increases seen   max|dX|   E[increase]  2 - E[J]/3   E[J_l]   range of J_l")
for l in range(1, DEPTH + 1):
    mod = 3 ** l
    cur = bytearray(mod)
    for x in range(mod):
        if x % 3 == 0:
            continue
        if l == 1:
            cur[x] = 1 if x == 2 else 2
            continue
        e = 1 if x % 3 == 2 else 2
        p = pow(2, e, mod) * x % mod
        best = 255
        while e + (l - 1) <= best:            # C_{l-1} >= l - 1, so a longer first letter cannot win
            c = prev[(p - 1) // 3 % (mod // 3)]
            if c and e + c < best:
                best = e + c
            e += 2
            p = p * 4 % mod
        cur[x] = best
    hists[l] = Counter(c for c in cur if c)
    if prev is not None:
        pm = mod // 3
        inc = Counter(); worst = 0.0; js = Counter(); tot = 0
        shift = star(l) - star(l - 1)
        for y in range(pm):
            if prev[y] == 0:
                continue
            s = 0
            for k in range(3):
                d = cur[y + k * pm] - prev[y]
                inc[d] += 1; s += d
                worst = max(worst, abs(d - shift))
            js[6 - s] += 1; tot += s
        units = 2 * pm // 3
        mean_inc = tot / (3 * units); mean_j = sum(j * n for j, n in js.items()) / units
        print(f"{l - 1:2d}  {sorted(inc)!s:15s} {worst:7.3f}   {mean_inc:9.5f}   {2 - mean_j / 3:9.5f}  {mean_j:8.5f}   {min(js)}..{max(js)}")
        if l == DEPTH:                         # item 4 at the last pair of depths
            print(f"step of S from depth {l - 1} to {l}:   z   S_l(z) - S_(l-1)(z)   E[dX 1(X>=z)]   difference   3 U(|X - z| <= 3)")
            sp, sc = star(l - 1), star(l)
            for z in (0.0, 1.0, 2.0, 3.0):
                lhs = rhs = band = 0.0
                for y in range(pm):
                    if prev[y] == 0:
                        continue
                    xp = prev[y] - sp
                    band += abs(xp - z) <= 3
                    for k in range(3):
                        xc = cur[y + k * pm] - sc
                        lhs += (max(xc - z, 0.0) - max(xp - z, 0.0)) / 3
                        rhs += (xc - xp) / 3 if xp >= z else 0.0
                print(f"{'':38s}{z:3.0f}   {lhs / units:12.6f}   {rhs / units:14.6f}   {abs(lhs - rhs) / units:9.6f}   {3 * band / units:9.6f}")
    prev = cur

root = Path(__file__).resolve().parents[3]
arch = {}
for row in (root / "SplitConverse/counts.txt").read_text().splitlines()[1:]:
    n, s, count = map(int, row.split()[:3]); arch.setdefault(n, Counter())[s] = count
same = [l for l in hists if l in arch and hists[l] == arch[l]]
print(f"histograms equal to the archived ones at depths {min(same)}..{max(same)}: {len(same) == len([l for l in hists if l in arch])}; archive reaches depth {max(arch)}")
best = (Fraction(0), None); ratio = (Fraction(0), None); values = 0
for n in sorted(arch):
    t = math.ceil(star(n))
    while True:
        tail = sum(v for c, v in arch[n].items() if c >= t)
        if not tail:
            break
        mean = Fraction(sum((c - t) * v for c, v in arch[n].items() if c >= t), tail)
        nxt = Fraction(sum(v for c, v in arch[n].items() if c >= t + 1), tail)
        values += 1
        if mean > best[0]: best = (mean, (n, t))
        if nxt > ratio[0]: ratio = (nxt, (n, t))
        t += 1
print(f"nonempty integer tails through depth {max(arch)}: {values}; largest conditional mean excess {best[0]} = {float(best[0]):.6f} at {best[1]}; "
      f"largest successive ratio {ratio[0]} = {float(ratio[0]):.6f} at {ratio[1]}")
