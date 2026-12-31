"""Numerical checks of the one-sided survival lemmas (1) of ShortClock.md and HalfClock.md,
their stopped-moment steps, and the binomial atom bounds (7/6 and C = 0.9).

Exact-law dynamic programming in float64 (no sampling). Run:
  uv run --offline --with numpy --with mpmath python -B lemma_dp.py
"""
import math
import sys
import time

import numpy as np
from mpmath import mp, mpf, loggamma, log as mlog, exp as mexp, sqrt as msqrt, floor as mfloor

p = math.log(2) / math.log(3)
FAILS = []


def walk(a, sign, L, barrier):
    """Return arrays surv[l] = P(tau > l) and mom[l] = E[Y_l 1_{tau>l}] for l = 0..L.

    Bits are Bernoulli(p). W_i = sign*(k - p i). Survival at step i requires
    a + W_i + barrier(i) >= 0 (tau is the first i >= 1 where this is negative).
    """
    v = np.zeros(L + 2)
    v[0] = 1.0
    surv = np.empty(L + 1)
    mom = np.empty(L + 1)
    surv[0] = 1.0
    mom[0] = a + barrier(0)
    q = 1 - p
    for i in range(1, L + 1):
        new = np.empty(i + 1)
        new[0] = v[0] * q
        new[1:i] = v[1:i] * q + v[0:i - 1] * p
        new[i] = v[i - 1] * p
        k = np.arange(i + 1)
        y = a + sign * (k - p * i) + barrier(i)
        new[y < 0] = 0.0
        v = new
        surv[i] = new.sum()
        mom[i] = (new * y).sum()
    return surv, mom


def short_clock():
    print("ShortClock (1): P(tau>l) <= 6(a+30)/sqrt(1+l), barrier 2 log(1+i)")
    L = 50000
    for a in (0.0, 2.0, 10.0, 50.0):
        for sign in (1, -1):
            t0 = time.time()
            surv, mom = walk(a, sign, L, lambda i: 2 * math.log(1 + i))
            D = 6 * (a + 30)
            ls = np.arange(L + 1)
            ratio = surv * np.sqrt(1 + ls) / D
            mratio = mom / (1.2 * (a + 30))
            # the stopped-moment chain a+1+2 E log(1+tau^l) is not computed; we check its final bound
            worst = ratio.max()
            ok = worst <= 1 and mratio.max() <= 1
            if not ok:
                FAILS.append(("short", a, sign))
            print(f"  a={a:5.1f} sign={sign:+d}: max_l P*sqrt(1+l)/D = {worst:.4f} (at l={ratio.argmax()}), "
                  f"P(tau>{L}) = {surv[L]:.3e}, max E[Y_l 1]/(1.2(a+30)) = {mratio.max():.4f}, "
                  f"sqrt(1+L)/D = {math.sqrt(1+L)/D:.2f}  [{time.time()-t0:.1f}s]")


def half_clock():
    print("HalfClock (1): P(tau>l) <= 4C A/sqrt(1+l), C=0.9, A=a+max(sigma,1/2), flat barrier")
    L = 20000
    C = 0.9
    for a in (0.0, 0.3, 0.64, 1.0, 1.14, 3.0, 10.0, 30.0):
        for sign in (1, -1):
            t0 = time.time()
            surv, mom = walk(a, sign, L, lambda i: 0.0)
            sigma = p if sign == 1 else 1 - p
            A = a + max(sigma, 0.5)
            ls = np.arange(L + 1)
            ratio = surv * np.sqrt(1 + ls) / (4 * C * A)
            # E[(Y_l+U)1] = E[Y_l 1] + P/2 <= A
            mr = (mom + 0.5 * surv) / A
            # equality E[(Y_l+U)1] = A holds while no exit is possible; allow float rounding
            ok = ratio.max() <= 1 and mr.max() <= 1 + 1e-12
            if not ok:
                FAILS.append(("half", a, sign))
            print(f"  a={a:5.2f} sign={sign:+d}: max_l P*sqrt(1+l)/(4CA) = {ratio.max():.4f} (at l={ratio.argmax()}), "
                  f"max E[(Y_l+U)1]/A = {mr.max():.13f}  [{time.time()-t0:.1f}s]")


def atoms():
    print("Binomial atoms: max_k P(Bin(l,p)=k) * sqrt(1+l), l = 1..100000 (mpmath, 30 digits)")
    mp.dps = 30
    P = mlog(2) / mlog(3)
    lp, lq = mlog(P), mlog(1 - P)
    worst, worst_l = mpf(0), 0
    mode_ok = True
    for l in range(1, 100001):
        k0 = int(mfloor((l + 1) * P))
        best = None
        for k in (k0 - 1, k0, k0 + 1):
            if 0 <= k <= l:
                v = loggamma(l + 1) - loggamma(k + 1) - loggamma(l - k + 1) + k * lp + (l - k) * lq
                if best is None or v > best[0]:
                    best = (v, k)
        if best[1] != k0:
            mode_ok = False
        val = mexp(best[0]) * msqrt(1 + l)
        if val > worst:
            worst, worst_l = val, l
    ok = worst < mpf("0.9") and worst < mpf(7) / 6
    if not ok:
        FAILS.append("atoms")
    print(f"  max atom*sqrt(1+l) = {mp.nstr(worst, 8)} at l = {worst_l}; mode is floor((l+1)p) throughout: {mode_ok}")
    print(f"  limit 1/sqrt(2 pi p(1-p)) = {mp.nstr(1/msqrt(2*mp.pi*P*(1-P)), 8)}; bounds used: 0.9 (HalfClock), 7/6 (ShortClock)")


if __name__ == "__main__":
    T = time.time()
    atoms()
    half_clock()
    short_clock()
    print("FAILS:", FAILS if FAILS else "none", f"  total {time.time()-T:.1f}s")
    sys.exit(1 if FAILS else 0)
