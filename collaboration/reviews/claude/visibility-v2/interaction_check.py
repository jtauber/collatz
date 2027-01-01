"""Paper 8 v2, §6.1: the recurrence M_p(j) = lambda_p M_p(j-1) + I_j(p) and the bound I_j(p) = I_j(2) + O(|p-2|).

rho_j(y) = 3^j P(Z = y mod 3^j) is computed on residues from rho_j = sum_e w_e, w_e(y) = 3 2^-e rho_{j-1}(F_e^{-1} y)
on the image of F_e(x) = (3x+1)/2^e. Letters e > 60 are dropped (mass 2^-60).
"""
from math import log

E = 60
mu = log(3) - 4 * log(2) / 3
lam = lambda p: 3 ** (p - 1) / (2 ** p - 1)
P = (1.8, 1.9, 1.99, 2.0, 2.01, 2.1, 2.2)
rho = [1.0]
M = {p: [1.0] for p in P}
I = {p: [None] for p in P}
print("lambda_p - 1 over mu (p - 2):", " ".join(f"{(lam(p) - 1) / (mu * (p - 2)):.4f}" for p in P if p != 2.0))
print(" j    I_j(2)   worst recurrence error   (I_j(p) - I_j(2))/(p - 2) at p = 1.8, 1.9, 1.99, 2.01, 2.1, 2.2")
for j in range(1, 11):
    q, q1 = 3 ** j, 3 ** (j - 1)
    new = [0.0] * q
    sw = {p: 0.0 for p in P}   # integral of sum_e w_e^p
    for y in range(q):
        if y % 3 == 0:
            continue
        tot, pw, t = 0.0, 2 * y % q, 0.5
        parts = []
        for e in range(1, E + 1):          # pw = 2^e y mod 3^j, t = 2^-e
            if pw % 3 == 1:
                w = 3 * t * rho[((pw - 1) // 3) % q1]
                tot += w
                parts.append(w)
            pw, t = 2 * pw % q, t / 2
        new[y] = tot
        for p in P:
            sw[p] += sum(w ** p for w in parts)
    err = 0.0
    for p in P:
        Mp = sum(x ** p for x in new) / q
        err = max(err, abs(sw[p] / q - lam(p) * M[p][-1]) / Mp)
        I[p].append(Mp - lam(p) * M[p][-1])
        M[p].append(Mp)
    rho = new
    print(f"{j:2d}  {I[2.0][j]:.6f}   {err:.1e}   " + "  ".join(f"{(I[p][j] - I[2.0][j]) / (p - 2):+.4f}" for p in P if p != 2.0))
print("mean of rho_10:", f"{sum(rho) / len(rho):.12f}", "| M_2(10) =", f"{M[2.0][10]:.6f}", "= 1 + sum of I_j(2) =", f"{1 + sum(I[2.0][1:]):.6f}")
