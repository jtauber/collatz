"""Finite test of Theorems A and B of CutoffBound/circle.md (body c06ca6dbd724), written without circle.py.
Every start 1..2^m is iterated; at chosen dates t the exact distance D_N(t) between the histograms at t and
t+1 and the band score of Theorem B are compared with the predictions when no orbit escapes:
    D_N(t) ~ (1 - G_m(t))/4        score ~ 1 - G_m(t).
The columns headed 'shifted' centre the clock at c (m - 1/ln 2) instead of c m, a change inside the theorem's o(1).
Run: python3 -I -B circle_check.py [--window=W] M [M ...]   (--window: the 2W consecutive dates about c m)"""
import math, sys

AL = math.log2(3); MU = 2 - AL; C = 2 / MU; S = AL * math.sqrt(2 / MU**3)
Phi = lambda u: 0.5 * (1 + math.erf(u / math.sqrt(2)))


def band(y, t, m):                       # g([2^t y / N]_3), N = 2^m
    z = (math.log2(y) + t - m) % AL      # in [0, alpha); the phase is 2^(z - alpha) in (1/3, 1]
    v = 2.0 ** (z - AL) if z > 0 else 1.0
    return 1.0 if v > 7 / 12 else (5 / 26 if v <= 7 / 18 else 0.0)


def run(m):
    N = 2**m
    dates = sorted({0, m, 2 * m, 3 * m, 4 * m, int(C * m), 5 * m, 6 * m, 7 * m})
    if WINDOW:                               # consecutive dates about the centre, to average out the phase of t
        dates = list(range(int(C * m) - WINDOW, int(C * m) + WINDOW))
    hist = dict.fromkeys(range(1, N + 1), 1)
    print(f"m = {m}: c m = {C*m:.1f}, s sqrt(m) = {S*math.sqrt(m):.1f}")
    print("     t      D_N(t)  (1-G)/4  shifted    score     1-G  shifted   distinct values")
    for t in range(dates[-1] + 1):
        nxt = {}
        for x, c in hist.items():
            y = (3 * x + 1) >> 1 if x & 1 else x >> 1
            nxt[y] = nxt.get(y, 0) + c
        if t in dates:
            d = sum(abs(c - nxt.get(x, 0)) for x, c in hist.items()) + sum(c for y, c in nxt.items() if y not in hist)
            sc = sum(c * band(x, t, m) for x, c in hist.items()) - sum(c * band(y, t, m) for y, c in nxt.items())
            G = Phi((t - C * m) / (S * math.sqrt(m)))
            G2 = Phi((t - C * (m - 1 / math.log(2))) / (S * math.sqrt(m)))   # centre at c E[log2 X]: uniform X has E log2(X/N) = -1/ln 2
            print(f"  {t:4d}   {d/(2*N):.5f}  {(1-G)/4:.5f}  {(1-G2)/4:.5f}   {26/5*sc/N:.5f}  {1-G:.5f}  {1-G2:.5f}   {len(hist)}")
        hist = nxt


WINDOW = 0
args = sys.argv[1:]
if args and args[0].startswith('--window='):
    WINDOW = int(args.pop(0).split('=')[1])
for a in args:
    run(int(a))
