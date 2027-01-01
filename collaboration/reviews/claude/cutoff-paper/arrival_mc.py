"""Sampling test of two consequences of the draft at sizes beyond exact enumeration (Claude, 1 January 2027).

For X uniform on (4N/5, N], N = 2^m, let A be the first date on the cycle {1,2}. Arrivals land on 2, so at a
date t the difference of the masses at 2 and at 1 is  S(t) = sum over A <= t of (-1)^(t-A) / (sample size).
(6) of the draft, for period 2, says sup_t |S(t)| -> 0.  Theorem 1 says the law of A is Gaussian about c m with
standard deviation s sqrt(m); the inverse Gaussian first-passage law has the same limit and is skewed.
Run: python3 -I -B arrival_mc.py SAMPLES M [M ...]     (seeded, so reproducible)"""
import math, random, sys

AL = math.log2(3); MU = 2 - AL; C = 2 / MU; S = AL * math.sqrt(2 / MU**3)
Phi = lambda u: 0.5 * math.erfc(-u / math.sqrt(2))       # erfc keeps the far lower tail, which IG needs


def IG(t, h):
    mean, lam = 2 * h / MU, 4 * h * h / AL**2; r = math.sqrt(lam / t)
    return Phi(r * (t / mean - 1)) + math.exp(min(700.0, 2 * lam / mean) + math.log(max(1e-300, Phi(-r * (t / mean + 1)))))


def arrival(x):
    t = 0
    while x != 1:
        if x & 1: x = (3 * x + 1) >> 1; t += 1
        else:
            z = (x & -x).bit_length() - 1; x >>= z; t += z
    return t - 1                                 # 1 is first reached from 2, one step after the first date on the cycle


def run(m, K):
    rng = random.Random(20270101 + m); N = 1 << m; lo = 4 * N // 5; span = N - lo
    A = sorted(arrival(lo + 1 + rng.randrange(span)) for _ in range(K))
    cnt = {}
    for a in A: cnt[a] = cnt.get(a, 0) + 1
    s, worst, at, t = 0, 0, None, A[0]
    while t <= A[-1]:
        s = cnt.get(t, 0) - s                    # S(t) = p(t) - S(t-1)
        if abs(s) > worst: worst, at = abs(s), t
        t += 1
    med = A[K // 2]; q1, q3 = A[K // 4], A[3 * K // 4]
    h = m - 0.155
    f = lambda t: sum(1 for a in A if a <= t) / K
    rows = [(z, t, f(t), Phi((t - C * m) / (S * math.sqrt(m))), IG(t, h)) for z in (-1, -0.5, 0, 0.5, 1) for t in [round(C * m + z * S * math.sqrt(m))]]
    print(f"m = {m}, {K} samples: median A = {med} (c m = {C*m:.1f}; s^2/(2c) = {S*S/(2*C):.1f}), quartiles {q1}, {q3}; "
          f"largest |S(t)| = {worst/K:.4f} at t = {at} (sampling noise about {1/math.sqrt(K):.4f})")
    print("    " + "; ".join(f"t={t}: on cycle {a:.3f}, Gaussian {g:.3f}, inverse Gaussian {i:.3f}" for z, t, a, g, i in rows))


K = int(sys.argv[1])
for a in sys.argv[2:]: run(int(a), K)
