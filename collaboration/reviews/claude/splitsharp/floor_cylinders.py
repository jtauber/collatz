"""Per-cylinder minima of f_r (Claude, 1 Jan 2027). 48 v2 Lemma 7 (76) gives a floor on ONE fixed unit cylinder mod 3^h0;
SplitSharp spreads it to all units. If (76) holds, the best cylinder's minimum should level off.
Prints, for h = 2, 3, 4, the largest and smallest cylinder minima of f_r over unit cylinders mod 3^h."""
import sys
from array import array
R = int(sys.argv[1]); E = 64
f_prev = array('d', [1.0])
for r in range(1, R + 1):
    N = 3**r; Np = 3**(r - 1)
    pw = [pow(2, e, N) for e in range(E + 1)]; wl = [3.0 / 2.0**e for e in range(E + 1)]
    odd = [(pw[e], wl[e]) for e in range(1, E + 1, 2)]; even = [(pw[e], wl[e]) for e in range(2, E + 1, 2)]
    f = array('d', bytes(8 * N))
    for y in range(N):
        m3 = y % 3
        if m3 == 0: continue
        s = 0.0
        for p, a in (odd if m3 == 2 else even):
            s += a * f_prev[((p * y % N) - 1) // 3 % Np]
        f[y] = s
    if r >= 5:
        out = []
        for h in (2, 3, 4):
            M = 3**h; mins = [1e300] * M
            for y in range(N):
                if y % 3 and f[y] < mins[y % M]: mins[y % M] = f[y]
            u = [mins[c] for c in range(M) if c % 3]
            best = max(range(M), key=lambda c: mins[c] if c % 3 else -1)
            out.append("h=%d best cyl %d: min %.4f, worst %.4f" % (h, best, max(u), min(u)))
        print("r=%2d  " % r + " | ".join(out), flush=True)
    f_prev = f
