"""(A4) of the appendix, checked in floating point from the formula alone (Claude, 1 January 2027).
P_d(w) = 2^-w C(w-1, d-1). For lags k/2 <= |q| <= k, p nearest to q/alpha, the smallest value of
P_{d+p}(w+q) / P_d(w) over the half window the appendix keeps (w >= 2d for q > 0, w <= 2d for q < 0),
and a check that the ratio is monotone in the stated direction across the whole window [1.9d, 2.1d]."""
import math
AL = math.log2(3)
lp = lambda d, w: -w * math.log(2) + math.lgamma(w) - math.lgamma(d) - math.lgamma(w - d + 1)
for L in (400, 1600, 10000, 40000, 250000):
    n = L // 20; k = math.isqrt(L); worst = (9.0, None); mono = True
    for kappa in (0.02, 0.1, 0.3):
        d = n - int(kappa * n)
        for qa in range((k + 1) // 2, k + 1):
            for q in (qa, -qa):
                p = round(q / AL)
                ws = range(math.ceil(1.9 * d), math.floor(2.1 * d) + 1)
                r = [lp(d + p, w + q) - lp(d, w) for w in ws]
                mono &= all((b >= a - 1e-9) if q > 0 else (b <= a + 1e-9) for a, b in zip(r, r[1:]))
                half = [x for w, x in zip(ws, r) if (w >= 2 * d if q > 0 else w <= 2 * d)]
                if min(half) < math.log(worst[0]): worst = (math.exp(min(half)), (kappa, q, p))
    print(f"L = {L}: smallest ratio {worst[0]:.4f} at (kappa, q, p) = {worst[1]}; monotone as stated: {mono}")
