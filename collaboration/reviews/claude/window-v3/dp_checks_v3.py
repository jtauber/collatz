"""Exact finite checks of Section 6.2 of window-finite.md v3, written from the
manuscript text (not from tight_audit.py).

Part 1: lemma (6.2a) with the non-strict barrier "at or above", for S and -S,
        by exact dynamic programming over the odd count (double precision).
Part 2: the six-bit first-failure partition with real (non-integer) shifts,
        including delta = 2.045 P_1(n), with exact integer word counts.
Run: uv run --offline --with mpmath python -B dp_checks_v3.py
"""
import math
from mpmath import mp, mpf, log, ceil

mp.dps = 50
P = float(mpf(log(2) / log(3)))


def lemma(a, L, sign):
    """Return max over l<=L of P(tau>l) * sqrt(1+l) / (4.5(a+21))."""
    A = 4.5 * (a + 21)
    dist = {0: 1.0}  # count of ones -> probability, surviving so far
    worst = 0.0
    for i in range(1, L + 1):
        new = {}
        for k, pr in dist.items():
            new[k + 1] = new.get(k + 1, 0.0) + pr * P
            new[k] = new.get(k, 0.0) + pr * (1 - P)
        bar = -a - 2 * math.log(1 + i)
        dist = {k: pr for k, pr in new.items() if sign * (k - P * i) >= bar - 1e-12}
        surv = sum(dist.values())
        worst = max(worst, surv * math.sqrt(1 + i) / A)
    return worst


print("Part 1: lemma (6.2a), ratio P(tau>l)sqrt(1+l)/A, l<=1500")
w1 = 0.0
for sign in (1, -1):
    for a in (0, 0.5, 2, 5, 10, 25):
        r = lemma(a, 1500, sign)
        w1 = max(w1, r)
        print(f"  sign={sign:+d} a={a:<4} worst ratio {r:.4f}")
print(f"  worst {w1:.4f} (must be <= 1): {'PASS' if w1 <= 1 else 'FAIL'}")

lam = 1 / (log(2) / log(3))
p = 1 / lam
rho = (1 - p) / p
th = -(p * log(p) + (1 - p) * log(1 - p)) / log(2)
g0 = -p * log(rho) / log(2)


def F(n):
    return mpf(2) ** (th * n) / (1 + mpf(n)) ** mpf(1.5)


def partition(n, delta):
    K = n // 12 + 1
    tested = set(range(2, 2 * K + 1, 2)) | set(range(2 * K + 1, n + 1))
    row = [1]  # row[a] = surviving prefixes of length i with a ones
    dropped = 0
    fsum = mpf(0)
    classes = doubles = 0
    for i in range(1, n + 1):
        row = [row[0]] + [x + y for x, y in zip(row, row[1:])] + [row[-1]]
        if i not in tested:
            continue
        r = min(i, n - i)
        Bs = 6 + 2 * log(1 + r) / log(2)
        fails = []
        for a, cnt in enumerate(row):
            if cnt == 0:
                continue
            D = i - lam * a
            if D >= Bs + delta:  # failed test
                fails.append((a, D, cnt))
        for a, D, cnt in fails:
            assert Bs + delta <= D < Bs + delta + 3, ("window", n, i, a)
            assert i >= 6
            ell = int(ceil(n - D + mpf("0.01")))
            assert 4 * ell >= 3 * n and ell <= n - 5, ("range", n, i, ell)
            # exact width: 3^a 2^(n-i) + (3/2)^n + 2 <= 2^ell, times 2^n
            assert (3 ** a << (n - i) << n) + 3 ** n + (2 << n) <= 1 << (n + ell), "width"
            fsum += F(ell)
            dropped += cnt << (n - i)
            row[a] = 0
            classes += 1
        assert len(fails) <= 2, ("two counts", n, i)
        doubles += len(fails) == 2
    surv = sum(row)
    assert dropped + surv == 1 << n, "partition"
    fail_ratio = fsum / (F(n) * mpf(2) ** (-th * delta))
    surv_ratio = surv / (1100000 * F(n) * (1 + p * delta / 26) * mpf(2) ** (g0 * delta))
    return classes, doubles, fail_ratio, surv_ratio


print("Part 2: six-bit first failures with real shifts")
wf = ws = mpf(0)
tot = dbl = 0
for n in (128, 150, 209, 256, 333, 512, 777):
    P1 = mpf(n) / 16 * mpf(17) / 50
    for delta in (mpf(0), mpf("0.37"), mpf("2.045") * P1 * mpf(17) / 50,
                  mpf("2.045") * P1, mpf(n) / 15):
        c, d, fr, sr = partition(n, delta)
        tot += c
        dbl += d
        wf, ws = max(wf, fr), max(ws, sr)
        print(f"  n={n:<4} delta={mp.nstr(delta,6):<8} classes={c:<4} doubles={d:<3} "
              f"failsum/(F 2^-th*delta)={mp.nstr(fr,5):<9} survivors/(6.2c)={mp.nstr(sr,4)}")
print(f"  {tot} classes, {dbl} double endpoints; worst failure ratio {mp.nstr(wf,6)} "
      f"(must be < 3/16 = 0.1875): {'PASS' if wf < mpf(3)/16 else 'FAIL'}; "
      f"worst survivor ratio {mp.nstr(ws,6)} (must be <= 1): {'PASS' if ws <= 1 else 'FAIL'}")
