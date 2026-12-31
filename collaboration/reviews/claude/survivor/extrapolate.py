"""Extrapolate walk_check.txt to t -> 0 and j -> infinity (heuristic, b = 1)."""
import re

rows = {}
for line in open("walk_check.txt"):
    if line.startswith("#"):
        continue
    m = dict(re.findall(r"(\w+/t\^2|\w+)=([-\d.e+]+)", line))
    j, t = int(m["j"]), float(m["t"])
    rows[(j, t)] = (float(m["D1/t^2"]), float(m["SIM/t^2"]))

print("t -> 0 by linear Richardson 2 f(0.01) - f(0.02):")
lim = {}
for j in (50, 100, 200, 400):
    a = [2 * rows[(j, 0.01)][k] - rows[(j, 0.02)][k] for k in (0, 1)]
    lim[j] = a
    print(f"  j={j:4d}  optimal {a[0]:.5f}  simultaneous {a[1]:.5f}")


def fit3(js, vals):
    # exact fit a + b j^-1/2 + c j^-1 through three points
    A = [[1.0, j ** -0.5, 1.0 / j] for j in js]
    M = [row + [v] for row, v in zip(A, vals)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(3):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][3] / M[i][i] for i in range(3)]


for js in ((50, 100, 200), (100, 200, 400)):
    for k, name, target in ((0, "optimal", 0.1400452), (1, "simultaneous", 0.1750764)):
        a, b, c = fit3(js, [lim[j][k] for j in js])
        print(f"fit a + b/sqrt(j) + c/j on j={js}: {name:12s} a = {a:.5f}"
              f" (note: {target}), b = {b:.3f}, c = {c:.3f}")
