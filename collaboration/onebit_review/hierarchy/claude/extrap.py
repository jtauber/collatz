"""Least-squares extrapolation in powers of x^(1/2) for the pins and Q runs."""
import re, sys
def solve(A, b):
    n = len(A[0]); M = [[sum(r[i]*r[j] for r in A) for j in range(n)] + [sum(r[i]*y for r, y in zip(A, b))] for i in range(n)]
    for i in range(n):
        piv = max(range(i, n), key=lambda k: abs(M[k][i])); M[i], M[piv] = M[piv], M[i]
        for k in range(n):
            if k != i:
                f = M[k][i]/M[i][i]; M[k] = [a - f*c for a, c in zip(M[k], M[i])]
    return [M[i][n]/M[i][i] for i in range(n)]
def fit(xs, ys, nterm):
    A = [[x**(-0.5*e) for e in range(nterm)] for x in xs]
    return solve(A, ys)[0]
pins = [l.split() for l in open("" + sys.argv[1] + "") if l.startswith("r=")]
rs = [float(l[1]) for l in pins]; cols = list(zip(*[[float(v) for v in l[2:]] for l in pins]))
for nterm in (3, 4):
    for lo in (2, 3, 4):
        print(f"pins fit {nterm} terms from r={rs[lo]:.0f}:", "  ".join(f"{fit(rs[lo:], c[lo:], nterm):10.1f}" for c in cols))
Q = [re.findall(r"[-\d.e+]+", l) for l in open("" + sys.argv[2] + "") if l.startswith("l=")]
ls = [float(x[0]) for x in Q]; eh = [float(x[1]) for x in Q]; ef = [float(x[2]) for x in Q]
for nterm in (3, 4, 5):
    for lo in (5, 9):
        print(f"Q fit {nterm} terms from l={ls[lo]:.0f}:  H-route {fit(ls[lo:], eh[lo:], nterm):10.2f}   F-route {fit(ls[lo:], ef[lo:], nterm):10.2f}")
