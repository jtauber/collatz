"""Minimum of f_r and G_r on ternary units by depth r (Claude, 1 Jan 2027).
f_r(y) = sum_e (3/2^e) [2^e y = 1 mod 3] f_{r-1}((2^e y - 1)/3), exponents e <= 64 (tail below 3*2^-64 relative).
T(g)(y) = same with weights 9/4^e. G_r = f_r^2 - T(f_{r-1}^2). Floats; an illustration of the uniform floor in SplitSharp Theorem 1.
"""
import sys, math
R = int(sys.argv[1]) if len(sys.argv) > 1 else 11
E = 64
f_prev = [1.0]; sq_prev = [1.0]
for r in range(1, R + 1):
    N = 3**r; Np = 3**(r - 1)
    pw = [pow(2, e, N) for e in range(E + 1)]
    wl = [3.0 / 2.0**e for e in range(E + 1)]; wt = [9.0 / 4.0**e for e in range(E + 1)]
    f = [0.0] * N; G = [0.0] * N
    for y in range(N):
        if y % 3 == 0: continue
        s = 0.0; tq = 0.0
        e0 = 1 if y % 3 == 2 else 2      # 2^e y = 1 mod 3 iff e odd (y=2) or e even (y=1)
        for e in range(e0, E + 1, 2):
            v = pw[e] * y % N
            x = ((v - 1) // 3) % Np
            s += wl[e] * f_prev[x]; tq += wt[e] * sq_prev[x]
        f[y] = s; G[y] = s * s - tq
    units = [y for y in range(N) if y % 3]
    mf = min(f[y] for y in units); mG = min(G[y] for y in units)
    yf = min(units, key=lambda y: f[y])
    print("r=%2d  min f_r on units %.6f (at y=%d)  min G_r on units %.6f  mean f on units %.3f" % (r, mf, yf, mG, sum(f) / len(units)), flush=True)
    f_prev = f; sq_prev = [x * x for x in f]
