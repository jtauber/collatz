"""As floor_depth.py, compact arrays, to depth R (Claude, 1 Jan 2027). Prints min f_r and min G_r on units,
the minimiser, and the minimiser's value at each coarser depth (f is a martingale: f_k = cell average of f_{k+1})."""
import sys
from array import array
R = int(sys.argv[1]); E = 64
f_prev = array('d', [1.0]); sq_prev = array('d', [1.0])
for r in range(1, R + 1):
    N = 3**r; Np = 3**(r - 1)
    pw = [pow(2, e, N) for e in range(E + 1)]
    wl = [3.0 / 2.0**e for e in range(E + 1)]; wt = [9.0 / 4.0**e for e in range(E + 1)]
    f = array('d', bytes(8 * N)); mf = 1e300; mG = 1e300; arg = -1
    odd = [(pw[e], wl[e], wt[e]) for e in range(1, E + 1, 2)]; even = [(pw[e], wl[e], wt[e]) for e in range(2, E + 1, 2)]
    for y in range(N):
        m3 = y % 3
        if m3 == 0: continue
        s = 0.0; tq = 0.0
        for p, a, b in (odd if m3 == 2 else even):
            x = ((p * y % N) - 1) // 3 % Np
            s += a * f_prev[x]; tq += b * sq_prev[x]
        f[y] = s
        if s < mf: mf = s; arg = y
        g = s * s - tq
        if g < mG: mG = g
    print("r=%2d  min f_r on units %.6f at y=%d  min G_r on units %.6f" % (r, mf, arg, mG), flush=True)
    f_prev = f; sq_prev = array('d', (x * x for x in f))
