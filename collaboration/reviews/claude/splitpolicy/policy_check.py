"""Independent checks for SplitPolicy/policy.md (body aced8e04d400), written without policy.py.

1. Constants a_*, q_*, alpha and the three generous constants used by policy.py.
2. a_W two ways: the gap chain of §1, and the physical window clock (one step = a doubling, reward 0, or
   an odd inverse step y -> (2y-1)/3, reward 1, then a uniform new top trit). The physical optimum gamma_W is
   enclosed exactly (rational residuals of a rounded bias); the clock identity says a_W = 1/gamma_W.
3. lambda_r(2) by my own iteration, against the note's table and Gemini's closed form for r = 1.
4. The identities (2), (3), (4) and the entropy reversal of §3, evaluated numerically for the Gibbs rule and
   for the optimal deterministic rule.
5. The comparison (1) and the stronger (5) at several weights v.
Run: python3 -I -B policy_check.py"""
import math, sys
from fractions import Fraction as F

K = math.log2(3)
Hg = lambda a: a * math.log2(a) - (a - 1) * math.log2(a - 1)      # entropy of the geometric law of mean a
lo, hi = 1.5, 2.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if Hg(mid) < K else (lo, mid)
a_s = lo; q_s = math.log2(a_s / (a_s - 1)); alpha = 2 * (a_s - K)
ok = 1.641794 < a_s < 1.641795 and 0.113663 < alpha < 0.113664 and 2 - q_s < 0.645 and 1 < q_s < 2
print(f"a_* = {a_s:.9f}  q_* = {q_s:.9f}  alpha = {alpha:.9f}  2 - q_* = {2 - q_s:.6f}  constants in policy.py: {ok}")
TABLE = {1: (2333, 2334, 1281, 1282), 2: (2111, 2112, 896, 897), 3: (1991, 1992, 691, 692), 4: (1933, 1934, 583, 584)}


def model(r):
    M = 3**r; N = 3 * M
    units = [s for s in range(M) if s % 3]
    gaps = {}                                   # window -> [(e, successor)] for e in the first period
    for y in range(N):
        if y % 3:
            g = []
            for e in range(1, 2 * M + 1):
                t = pow(2, e, N) * y % N
                if t % 3 == 1 and ((t - 1) // 3) % 3:
                    g.append((e, ((t - 1) // 3) % M))
            assert sorted(s for _, s in g) == units
            gaps[y] = g
    return M, N, units, gaps


def gap_mean(M, units, gaps):                   # a_W from the gap chain, with the minimizing rule
    f = dict.fromkeys(units, 0.0)
    for _ in range(400):
        B = {y: min(e + f[s] for e, s in g) for y, g in gaps.items()}
        c = {s: sum(B[s + j * M] for j in range(3)) / 3 - f[s] for s in units}
        f = {s: f[s] + (c[s] - c[units[0]]) / 2 for s in units}
    rule = {y: min(g, key=lambda p: p[0] + f[p[1]]) for y, g in gaps.items()}
    return min(c.values()), max(c.values()), rule


def physical(M, N):                             # exact enclosure of the optimal reward per step
    W = [y for y in range(N) if y % 3]
    odd = {}
    for y in W:
        if y % 3 == 2 and ((2 * y - 1) // 3) % 3:
            odd[y] = ((2 * y - 1) // 3) % M
    def T(V, one):
        out = {}
        for y in W:
            best = V[2 * y % N]
            if y in odd:
                s = odd[y]
                best = max(best, one + (V[s] + V[s + M] + V[s + 2 * M]) / 3)
            out[y] = best
        return out
    V = dict.fromkeys(W, 0.0)
    for _ in range(40 * M + 400):
        TV = T(V, 1.0)
        V = {y: (V[y] + TV[y] - TV[1]) / 2 for y in W}
    Q = {y: F(round(V[y] * 10**9), 10**9) for y in W}
    TQ = T(Q, F(1))
    d = [TQ[y] - Q[y] for y in W]
    return min(d), max(d)                       # min <= gamma_W <= max for any bias, by monotonicity


def transfer(M, units, gaps, v):                # rho and a positive eigenvector of G_v
    g = 2.0 ** (-2 * M * v)
    w = {y: [((3 * 2.0**-e) ** v / (1 - g), s) for e, s in gs] for y, gs in gaps.items()}
    h = dict.fromkeys(units, 1.0)
    for _ in range(600):
        L = {y: sum(c * h[s] for c, s in ws) for y, ws in w.items()}
        G = {s: (L[s] * L[s + M] * L[s + 2 * M]) ** (1 / 3) for s in units}
        rat = [G[s] / h[s] for s in units]
        h = {s: (h[s] + G[s] / rat[0]) / 2 for s in units}
        h = {s: x / h[units[0]] for s, x in h.items()}
    return min(rat), max(rat), h


def stationary(M, units, step):                 # step: window -> {successor: probability}
    mu = dict.fromkeys(units, 1 / len(units))
    for _ in range(4000):
        nu = dict.fromkeys(units, 0.0)
        for s in units:
            for j in range(3):
                for t, p in step[s + j * M].items():
                    nu[t] += mu[s] * p / 3
        mu = {s: (mu[s] + nu[s]) / 2 for s in units}
    return mu


def audit_rule(M, units, law):                  # law: window -> [(e, successor, probability)]
    step = {y: {} for y in law}
    for y, l in law.items():
        for e, s, p in l:
            step[y][s] = step[y].get(s, 0.0) + p
    mu = stationary(M, units, step)
    a = Hf = R = HES = 0.0
    for y, l in law.items():
        m = mu[y % M] / 3
        for e, s, p in l:
            if m * p > 1e-15:                   # transient states of a deterministic rule carry no mass
                a += m * p * e
                Hf -= m * p * math.log2(p)
                cond = m * p / mu[s]            # law of E given the successor: the map (Y,E) -> (S',E) is one to one
                HES -= m * p * math.log2(cond)
                R += m * p * (math.log2(cond) - math.log2(2**q_s - 1) + q_s * e)
    return a, Hf, HES, R


for r in (1, 2, 3, 4, 5):
    M, N, units, gaps = model(r)
    c0, c1, rule = gap_mean(M, units, gaps)
    g0, g1 = physical(M, N)
    r0, r1, h = transfer(M, units, gaps, 2.0)
    lam0, lam1 = -math.log2(r1), -math.log2(r0)
    aW, lam = (c0 + c1) / 2, (lam0 + lam1) / 2
    good = c1 - c0 < 1e-9 and lam1 - lam0 < 1e-9 and float(1 / g1) - 1e-7 <= aW <= float(1 / g0) + 1e-7 and float(1 / g0 - 1 / g1) < 1e-6
    if r in TABLE:
        t = TABLE[r]
        good &= t[0] / 1000 < aW < t[1] / 1000 and t[2] / 1000 < lam < t[3] / 1000
    d = aW - a_s
    good &= (2 - q_s) * d < lam - alpha < 2 * d and max(e for e, _ in rule.values()) <= 2 * M
    ok &= good
    print(f"r={r} W={r+1}: a_W = {aW:.7f}; 1/gamma_W in [{float(1/g1):.7f}, {float(1/g0):.7f}]; lambda = {lam:.7f}; "
          f"(1): {(2-q_s)*d:.5f} < {lam-alpha:.5f} < {2*d:.5f}  {'ok' if good else 'MISMATCH'}")
    if r == 1:
        closed = -math.log2(52480 / 753571) / 3
        ok &= abs(lam - closed) < 1e-9 and abs(aW - 7 / 3) < 1e-9
        print(f"   r=1: lambda equals -log2(52480/753571)/3 = {closed:.8f} (SplitChi) and a_2 = 7/3: {abs(lam-closed) < 1e-9 and abs(aW-7/3) < 1e-9}")
    if r <= 3:
        a, Hf, HES, R = audit_rule(M, units, {y: [(e, s, 1.0)] for y, (e, s) in rule.items()})
        good = abs(a - aW) < 1e-7 and Hf == 0 and abs(HES - K) < 1e-7 and abs(R - q_s * d) < 1e-7
        ok &= good
        print(f"   optimal deterministic rule: mean {a:.7f}, H(E|S') = {HES:.7f} (log2 3 = {K:.7f}), R = {R:.7f} = q_* delta_W: {good}")
        for v in (2.0, 1.5, q_s):
            r0, r1, h = transfer(M, units, gaps, v)
            lv = -math.log2((r0 + r1) / 2)
            g = 2.0 ** (-2 * M * v); periods = int(60 / (2 * M * v)) + 2
            law = {}
            for y, gs in gaps.items():
                l = [(e + 2 * M * k, s, (3 * 2.0 ** -(e + 2 * M * k)) ** v * h[s]) for e, s in gs for k in range(periods)]
                tot = sum(p for *_, p in l)
                law[y] = [(e, s, p / tot) for e, s, p in l]
            a, Hf, HES, R = audit_rule(M, units, law)
            e2 = v * (a - K) - Hf - lv                              # (2)-(3): zero at the Gibbs rule
            e3 = HES - (K + Hf)                                     # §3: H(E|S') = log2 3 + H(E|Y)
            e4 = (v - q_s) * (a - a_s) + R - (lv - v * (a_s - K))   # (4)
            lower = (v - q_s) * d + K + q_s * d - Hg(aW)
            good = max(abs(e2), abs(e3), abs(e4)) < 1e-7 and lower - 1e-12 <= lv - v * (a_s - K) < v * d and a >= aW
            ok &= good
            print(f"   v={v:.4f}: lambda_r(v) = {lv:.7f}; Gibbs rule mean {a:.5f}; errors in (2), §3, (4): {e2:.1e} {e3:.1e} {e4:.1e}; "
                  f"(5): {lower:.5f} <= {lv - v*(a_s-K):.5f} < {v*d:.5f}  {'ok' if good else 'MISMATCH'}")
print("ALL OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
