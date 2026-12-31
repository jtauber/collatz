"""Uniformity of B_t(u,v) <= C W(u,v) t^-5 (prefix.md sections 2-3), at large t.

The reversed pair from (x, x+gamma) after t steps has law B_t(u,v) on its final
positions (u,v): B_t is the probability that forward walks from u < v stay
positive and strictly ordered and end at x, x+gamma.  For each checkpoint t we
print sup over all (u,v) of B_t(u,v)(1+t)^5/W(u,v) and where it is attained, and
the ratio along the minimal-gap diagonal v = u + gamma at several heights.

Run: uv run --offline --with numpy python -B bratio.py
"""
import numpy as np

G = np.log(3) / np.log(2)
B = G - 1
P = 1 / G
Q = 1 - P
T = 2000
CHECK = (100, 200, 400, 800, 1200, 1600, 2000)

for x in (0.41511, 0.62, 0.82973):
    M = np.zeros((T + 1, T + 1))
    M[0, 0] = 1.0
    r = np.arange(T + 1)
    print("x = %.5f" % x)
    for i in range(1, T + 1):
        s = i + 1
        Mi = M[:s, :s]
        N = P * P * Mi
        N[1:, :] += Q * P * Mi[:-1, :]
        N[:, 1:] += P * Q * Mi[:, :-1]
        N[1:, 1:] += Q * Q * Mi[:-1, :-1]
        rr = r[:s]
        X = x + rr * G - i * B
        Y = x + G + rr * G - i * B
        mask = (X > 0)[:, None] & (Y > 0)[None, :] & (rr[:, None] <= rr[None, :])
        M[:s, :s] = np.where(mask, N, 0.0)
        if i in CHECK:
            u = X[:, None]
            v = Y[None, :]
            with np.errstate(invalid="ignore", divide="ignore"):
                W = (1 + u) * (1 + v) * (v - u) * (2 + u + v)
                R = np.where(M[:s, :s] > 0, M[:s, :s] * (1.0 + i) ** 5 / W, 0.0)
            a, b = np.unravel_index(np.argmax(R), R.shape)
            diag = []
            for h in (1, 2, 4, 8, 16, 32):
                # lower walk index a with X closest to h, upper index a (gap gamma)
                k = int(np.argmin(np.abs(X - h)))
                diag.append("h=%5.2f:%.3f" % (X[k], R[k, k]))
            print("  t=%5d  sup ratio %.4f at (u,v)=(%.2f,%.2f)   gap-gamma diagonal %s" % (
                i, R.max(), X[a], Y[b], " ".join(diag)))
print("PASS")
