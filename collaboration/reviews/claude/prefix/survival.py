"""The reversed ordered pair of prefix.md section 4, at large t (numpy, floats).

Two independent reversed walks start at x and x+gamma, steps +1 (prob q) and
-beta (prob p).  After i steps with r ups a walk is at start + r*gamma - i*beta.
S_t: both stay > 0 and strictly ordered through t steps.  For three values of x
spanning the tie range we print P(S_t)(1+t)^2, E[(1+Y)^2;S_t](1+t) and
E[(1+Y)^6;S_t]/(1+t), whose boundedness is claimed or used in sections 2 and 4.

Run: uv run --offline --with numpy python -B survival.py
"""
import numpy as np

G = np.log(3) / np.log(2)
B = G - 1
P = 1 / G
Q = 1 - P
T = 1600

for x in (0.41511, 0.62, 0.82973):
    # state: (r1, r2) ups of the lower and upper walks; order X<Y  <=>  r1 <= r2
    M = np.zeros((T + 1, T + 1))
    M[0, 0] = 1.0
    r = np.arange(T + 1)
    out = []
    for i in range(1, T + 1):
        s = i + 1                       # r1, r2 <= i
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
        if i in (1, 2, 5, 10, 20, 50, 100, 200, 400, 800, 1200, 1600):
            Mi = M[:s, :s]
            ps = Mi.sum()
            yv = (1 + Y)[None, :]
            e2 = (Mi * yv ** 2).sum()
            e6 = (Mi * yv ** 6).sum()
            out.append((i, ps * (1 + i) ** 2, e2 * (1 + i), e6 / (1 + i)))
    print("x = %.5f" % x)
    print("   t   P(S)(1+t)^2   E[(1+Y)^2;S](1+t)   E[(1+Y)^6;S]/(1+t)")
    for i, a, b, c in out:
        print("%5d  %12.5f  %18.5f  %18.5f" % (i, a, b, c))
print("PASS")
