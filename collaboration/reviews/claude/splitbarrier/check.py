"""Independent checks for the second review of SplitBarrier/barrier.md (Claude, 1 January 2027).

Written from the note's statements, without reading barrier.py. Run: python3 -I check.py
1. Constants and the critical tilt.
2. Theorem 1's three estimates for the full geometric law P_q, by an exact dynamic programme on the
   integer sums (doubles): the first-crossing law, the mass of the cover, and the surviving weight.
   These are data, not a test: trend.py carries them to n = 51200, where they level off.
3. The late density t_n on every residue modulo 3^n for n <= 13: the log mean on the units and two
   fractional moments, against alpha n + gamma log2(n+1). Data again: the depths are far too small
   to see the logarithm, and the review says so.
4. The elementary inequalities used in section 3, and the count m_L in (8).
The last line reports the exact tests only: the constants and the tilt, the flat cover bound 2^-qb,
unit total mass and support on the units, and the three elementary suprema.
"""
from math import log2, sqrt, log

K = log2(3)
lo, hi = K, 2.0
for _ in range(200):
    mid = (lo + hi) / 2
    if mid * log2(mid) - (mid - 1) * log2(mid - 1) < K: lo = mid
    else: hi = mid
a = (lo + hi) / 2
q = log2(a / (a - 1)); alpha = 2 * (a - K); gamma = 3 / q
d = lambda v: v * a - K - log2(2 ** v - 1)
print(f"1. a = {a:.10f}, q = {q:.10f}, alpha = {alpha:.10f}, gamma = 3/q = {gamma:.6f}")
print(f"   d_q = {d(q):.2e}, d_2 - alpha = {d(2) - alpha:.2e}, E_q[e] - a = {2 ** q / (2 ** q - 1) - a:.2e}, 1/2 < q/2 = {q / 2:.4f}")
ok = abs(d(q)) < 1e-12 and abs(d(2) - alpha) < 1e-12 and 0.5 < q / 2 < 1
# the tilt on a few words: 3^-k = P_q(w) 2^(q X_k)
for w in [(1,), (2, 1, 1), (1, 1, 1, 1, 5), (3, 2, 1, 4, 1, 1, 2)]:
    k, s = len(w), sum(w)
    ok &= abs((2 ** q - 1) ** k * 2 ** (-q * s) * 2 ** (q * (s - a * k)) * 3 ** k - 1) < 1e-12

print("2. Theorem 1 under P_q, v = 2 (the proof bounds each column uniformly in n and b; see trend.py for large n):")
print("   n     b   max_k P(sigma=k)(k+1)^1.5/(1+b)   cover/((1+b)2^-qb)   good/((1+b)(n+1)^-3v/2q 2^(v-q)b)   flat: P(sigma>n)sqrt(n+1)/(1+b)")
rho, p1, v = 2 ** -q, (2 ** q - 1) * 2 ** -q, 2.0
worst = [0, 0, 0, 0]
for n in (25, 50, 100, 200, 400):
    for b in (0, 1, 3, 6, 10):
        top = int(a * n + 14 * sqrt(n) + 60)
        res = []
        for curved in (True, False):
            alive = [0.0] * (top + 2); alive[0] = 1.0
            c1 = 0.0; cover = 0.0
            for k in range(1, n + 1):
                new = [0.0] * (top + 2)
                for S in range(k, top + 1):
                    new[S] = rho * new[S - 1] + p1 * alive[S - 1]
                u = (3 / (2 * q)) * log2((n + 1) / (n - k + 1)) - b if curved else -b
                cross = 0.0
                for S in range(k, top + 1):
                    x = S - a * k
                    if x > u: break
                    cross += new[S]; cover += new[S] * 2 ** (q * x); new[S] = 0.0
                c1 = max(c1, cross * (k + 1) ** 1.5 / (1 + b))
                alive = new
            if curved:
                good = sum(alive[S] * 2 ** (-(v - q) * (S - a * n)) for S in range(n, top + 1))
                res += [c1, cover / ((1 + b) * 2 ** (-q * b)), good / ((1 + b) * (n + 1) ** (-3 * v / (2 * q)) * 2 ** ((v - q) * b))]
            else:
                res += [sum(alive) * sqrt(n + 1) / (1 + b)]
                ok &= cover <= 2 ** (-q * b) * (1 + 1e-9)
        worst = [max(x, y) for x, y in zip(worst, res)]
        if b in (0, 3, 10): print(f"   {n:4d} {b:3d}   {res[0]:10.4f}   {res[1]:24.4f}   {res[2]:22.4f}   {res[3]:28.4f}")
print("   largest over all 25 pairs:", " ".join(f"{x:.4f}" for x in worst))

print("3. The late density t_n (v = 2) on residues modulo 3^n, letters up to 64:")
print("   n   mean_U[-log2 t_n] - alpha n - gamma log2(n+1)   same without the log term   int t_n^s dm * 2^(s B_n): s = 0.6, s = 0.3   max t_n")
mass = {0: 1.0}; s = 0.6; rows = []
for n in range(1, 14):
    M = 3 ** n; inv2 = (M + 1) // 2
    pw = [pow(inv2, e, M) for e in range(0, 65)]
    wt = [0.0] + [3 * 4.0 ** -e for e in range(1, 65)]
    new = {}
    for y, my in mass.items():
        base = (3 * y + 1) % M
        for e in range(1, 65):
            c = base * pw[e] % M
            new[c] = new.get(c, 0.0) + my * wt[e]
    mass = new
    tot = sum(mass.values())
    units = 2 * 3 ** (n - 1)
    assert len(mass) == units, (n, len(mass), units)
    lm = sum(-log2(M * x) for x in mass.values()) / units
    mom = sum((M * x) ** s for x in mass.values()) / M
    mom3 = sum((M * x) ** 0.3 for x in mass.values()) / M
    ok &= abs(tot - 1) < 1e-9 and all(c % 3 for c in mass)
    B = alpha * n + gamma * log2(n + 1)
    rows.append((n, lm - B, lm - alpha * n, mom * 2 ** (s * B), M * max(mass.values()), mom3 * 2 ** (0.3 * B)))
    if n in (1, 2, 3, 4, 6, 8, 10, 12, 13):
        print(f"   {n:2d}   {lm - B:12.4f}   {lm - alpha * n:38.4f}   {mom * 2 ** (s * B):18.4f} {mom3 * 2 ** (0.3 * B):10.4f}   {M * max(mass.values()):16.4f}   (total mass {tot:.12f})")
print("   the log mean exceeds alpha n by a growing amount: differences", " ".join(f"{r[2]:.2f}" for r in rows))

print("4. Elementary inequalities:")
phi = lambda x: log2(1 + x) + x * log2(1 + 1 / x)
xs = [10 ** (i / 50) for i in range(-400, 401)]
m1 = max(phi(x) / sqrt(x) for x in xs); m2 = max(phi(x) - max(log2(x), 0) for x in xs); m3 = max(log2(1 + x) / sqrt(x) for x in xs)
print(f"   sup phi(1,x)/sqrt(x) = {m1:.4f}; sup [phi(1,x) - (log2 x)_+] = {m2:.4f}; sup log2(1+x)/sqrt(x) = {m3:.4f}")
ok &= m1 < 2.1 and m2 <= 2.0000001 and m3 < 1.2
for L in (20, 100, 1000, 10 ** 4, 10 ** 6):
    m = 0
    lo_, hi_ = 0, int(L / alpha) + 2
    while lo_ < hi_:
        mid = (lo_ + hi_ + 1) // 2
        if alpha * mid + gamma * log2(mid + 1) <= L: lo_ = mid
        else: hi_ = mid - 1
    m = lo_
    J = None
    if L <= 10 ** 4:
        J = sum(L - alpha * l - gamma * log2(l + 1) for l in range(1, m + 1))
    print(f"   L = {L}: m_L = {m}, m_L - (L - gamma log2 L)/alpha = {m - (L - gamma * log2(L)) / alpha:.3f}"
          + (f"; [sum (L - B_l)_+ - L^2/(2 alpha) + (gamma/alpha) L log2 L]/L = {(J - L * L / (2 * alpha) + gamma / alpha * L * log2(L)) / L:.3f}" if J is not None else ""))
print("ALL EXACT TESTS PASS" if ok else "SOME EXACT TEST FAILED")
