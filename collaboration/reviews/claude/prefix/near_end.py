"""Both ends of the range in (1) of prefix.md, and a comparison with prefix.txt.

For selected ties print R_j = TV_j n(n-j)/j and L*TV_{n-L} for L = n-j small,
and R_j for small j.  Then compare every line of the author's prefix.txt with
the values computed here by tv_exact.analyse (independent code).
"""
from pathlib import Path
from tv_exact import analyse

for n in (503, 1002, 2002, 3004, 3007):
    k, _, res = analyse(n)
    print("n=%d k=%d" % (n, k))
    print("  L=n-j : " + " ".join("%d" % L for L in (1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50)))
    print("  L*TV  : " + " ".join("%.4f" % float(L * res[n - L][0]) for L in (1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50)))
    print("  R     : " + " ".join("%.4f" % float(res[n - L][0] * n * L / (n - L)) for L in (1, 2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50)))
    print("  j     : " + " ".join("%d" % j for j in (3, 4, 5, 6, 8, 10, 20, 50, n // 4, n // 2, 3 * n // 4)))
    print("  R     : " + " ".join("%.4f" % float(res[j][0] * n * (n - j) / j) for j in (3, 4, 5, 6, 8, 10, 20, 50, n // 4, n // 2, 3 * n // 4)))
    print("  n^2 TV_j / j at j=3,4,5: " + " ".join("%.4f" % float(res[j][0] * n * n / j) for j in (3, 4, 5)))

print()
src = Path(__file__).resolve().parents[3] / "first-drop" / "onebit" / "prefix.txt"
lines = src.read_text().splitlines()[1:]
same = 0
for line in lines:
    if line == "PASS":
        continue
    n, tv3, lo, hi = line.split()
    n = int(n)
    _, _, res = analyse(n)
    v = [float(res[j][0] * n * (n - j) / j) for j in range(3, n)]
    mine = "%d %.10g %.8f %.8f" % (n, float(res[3][0]), min(v), max(v))
    assert mine == line, (mine, line)
    same += 1
print("prefix.txt: all %d data lines reproduced digit for digit by independent code" % same)
print("PASS")
