"""Independent float check of b_4, b_6 in the two-clock paper §§8, 11 (Claude, 1 Jan 2027).
b_v = P(u * sup_{j>=1} 3^j 2^{-(e_2+...+e_{j+1})} <= 1), u uniform on (3/2^(v+1), 3/2^v], e_i iid geometric (mass 2^-e, e>=1).
For u in a cell between consecutive breakpoints 2^s/3^j (j<=n), the thresholds tau_j(u) = least s with 2^s >= u 3^j
are constant, so survival through n steps is a dynamic programme on the margin s_j - tau_j >= 0. Margins are capped at
MCAP (mass beyond is kept, as a lower estimate of survival; the cap is checked by doubling it). The tail after n steps
is bounded as in the paper by the martingale allowance, which we do not re-derive: we report survival through n only."""
import math
from fractions import Fraction as F

def survival(v, n, MCAP):
    lo, hi = F(3, 2 ** (v + 1)), F(3, 2 ** v)
    bps = {lo, hi}
    for j in range(1, n + 1):
        # breakpoints 2^s / 3^j inside (lo, hi)
        s = math.ceil(math.log2(float(lo) * 3 ** j)) - 1
        for ss in (s, s + 1, s + 2):
            b = F(2) ** ss / 3 ** j
            if lo < b < hi:
                bps.add(b)
    bps = sorted(bps)
    total = 0.0
    for a, b in zip(bps, bps[1:]):
        u = (a + b) / 2                       # any interior point of the cell
        tau = [0] * (n + 1)
        for j in range(0, n + 1):
            t = u * 3 ** j
            s = math.floor(math.log2(float(t))) - 2
            while F(2) ** s < t:
                s += 1
            tau[j] = s
        f = [0.0] * (MCAP + 1); f[-tau[0]] = 1.0   # s_0 = 0, margin -tau_0 >= 0 since u <= 1
        for j in range(1, n + 1):
            shift = tau[j] - tau[j - 1]       # each new letter e >= 1 adds e to s; new margin = old + e - shift
            K = MCAP + shift
            conv = [0.0] * K                  # conv[k] = sum_{e>=1} 2^-e f[k-e], for k < K
            for k in range(1, K):
                conv[k] = 0.5 * (f[k - 1] if k - 1 <= MCAP else 0.0) + 0.5 * conv[k - 1]
            lost = sum(conv[:shift])
            g = conv[shift:shift + MCAP] + [0.0]
            g[MCAP] = sum(f) - lost - sum(g[:MCAP])   # margins >= MCAP lumped (kept as survivors)
            f = g
        total += float(b - a) * sum(f)
    return total / float(hi - lo)

for v, lo_, hi_ in ((4, 0.883422856683, 0.883422875635), (6, 0.970739673941, 0.970739683417)):
    for n, cap in ((320, 120), (320, 240)):
        p = survival(v, n, cap)
        print(f"v={v} n={n} margin cap {cap}: survival through n = {p:.12f}; paper's enclosure [{lo_}, {hi_}]; inside or above lower end: {p >= lo_ - 1e-12}")
