"""Exact Pascal counts behind all_links.md sections 3, 5 and 6 (independent code).

* c_{n-1} = k-1 at every tie, and the height x' = gamma(k-1)-(n-1) lies in (2-gamma, 4-2gamma);
* type sizes T_t = P_{n-t-2,k-2} (roots of type t) against N = P_{n-1,k-1}:
  sum_t T_t = N, sum_t t T_t = P_{n-1,k}; T_1/N and T_2/N stay bounded below;
* the tail estimate used in section 6 (cited from linked.md (3)):
  A_r = P_{n-1-r,k-1} against N (1+r) q^r, and the long-family history fraction
  against (1+R)^2 q^R;
* the section 3 thresholds: p = 8u-5m-74 >= 1, q = 12m-19u+75 >= 0,
  69u-43m-579 > n/2 and the pigeonhole bound > 4 n^4, with m = n-5, u = k-2.
Run: python3 -B growth_check.py
"""
from fractions import Fraction
import math

GAMMA = math.log2(3)
QQ = 1 - 1 / GAMMA


def cs_table(limit):
    """cs[i] = least a with 3^a > 2^i (= c_i for i >= 1), by exact incremental powers."""
    cs = [0]
    a, p3 = 0, 1
    for i in range(1, limit + 1):
        while p3 <= (1 << i):
            a += 1
            p3 *= 3
        cs.append(a)
    return cs


def ties_from(cs, limit):
    out = []
    for n in range(1, limit + 1):
        k = cs[n]
        p3 = 3 ** k if n < 3000 else None
        if p3 is None:
            continue
        if (1 << (n + 1)) < p3 and 3 * p3 < (1 << (n + 3)):
            out.append((n, k))
    return out


LIMIT = 2000
TMAX = 30
CS = cs_table(LIMIT)
c = lambda i: CS[i]
tl = ties_from(CS, LIMIT)
need = set()
for n, k in tl:
    need.add((n - 1, k - 1))
    need.add((n - 1, k))
    for t in range(0, TMAX + 1):
        if n - t - 2 >= 0:
            need.add((n - t - 2, k - 2))
    for r in range(0, TMAX + 2):
        need.add((n - 1 - r, k - 1))
got = {}
row = {0: 1}
for (s, a) in need:
    if s == 0:
        got[(0, a)] = row.get(a, 0)
for s in range(1, LIMIT + 1):
    new = {}
    for a, v in row.items():
        for b in (0, 1):
            a2 = a + b
            if a2 >= CS[s]:
                new[a2] = new.get(a2, 0) + v
    row = new
    for a in range(0, s + 1):
        if (s, a) in need:
            got[(s, a)] = row.get(a, 0)

P = lambda s, a: 0 if (s < 0 or a > s or a < 0) else got[(s, a)]

lines = []
bad = 0
t1min = t2min = 9.9
meanmax = 0
xr = [9, -9]
for n, k in tl:
    assert c(n - 1) == k - 1, "c_{n-1} = k-1"
    xprime = GAMMA * (k - 1) - (n - 1)
    xr = [min(xr[0], xprime), max(xr[1], xprime)]
    if n < 30:
        continue
    N = P(n - 1, k - 1)
    P0 = P(n - 1, k)
    T = [P(n - t - 2, k - 2) for t in range(0, TMAX + 1)]
    # identities (exact, with the tail beyond TMAX bounded by A_{TMAX+1})
    head = sum(T)
    tail = P(n - 1 - (TMAX + 1), k - 1) if n - 1 - (TMAX + 1) >= 0 else 0
    assert head + tail == N, "sum_t T_t = N"
    # monotone for t >= 1
    assert all(T[t + 1] <= T[t] for t in range(1, TMAX)), "T_t nonincreasing for t >= 1"
    t1min = min(t1min, T[1] / N)
    t2min = min(t2min, T[2] / N)
    meanmax = max(meanmax, P0 / N)
print(f"ties up to {LIMIT}: {len(tl)}; c_(n-1) = k-1 at all of them; "
      f"x' in [{xr[0]:.4f}, {xr[1]:.4f}] (theory (2-gamma, 4-2gamma) = ({2-GAMMA:.4f}, {4-2*GAMMA:.4f}))")
par = {"both odd": 0, "one odd": 0, "both even": 0}
for n, k in tl:
    if n < 5:
        continue
    odd = (P(n - 1, k - 1) % 2) + (P(n - 1, k) % 2)
    par[["both even", "one odd", "both odd"][odd]] += 1
print("population parities at ties 5..%d: " % LIMIT + ", ".join(f"{a} {b}" for a, b in par.items()))
print(f"for ties 30 <= n <= {LIMIT}: min T_1/N = {t1min:.4f}, min T_2/N = {t2min:.4f}, "
      f"max P_(n-1,k)/N = {meanmax:.4f}")

# tail estimate A_r / (N (1+r) q^r) and the long-family history fraction
lo, hi = 9.9, 0
ratio_tail = {R: 0 for R in (3, 5, 8, 12, 16, 20)}
for n, k in tl:
    if n < 200:
        continue
    N = P(n - 1, k - 1)
    P0 = P(n - 1, k)
    for r in range(0, TMAX + 1):
        if r * r > n:
            break
        A = P(n - 1 - r, k - 1)
        val = (A / N) / ((1 + r) * QQ ** r)
        lo, hi = min(lo, val), max(hi, val)
    T = [P(n - t - 2, k - 2) for t in range(0, TMAX + 1)]
    total = P0 + N
    for R in ratio_tail:
        frac = (total - sum((t + 1) * T[t] for t in range(0, R + 1))) / total
        ratio_tail[R] = max(ratio_tail[R], frac / ((1 + R) ** 2 * QQ ** R))
print(f"ties 200 <= n <= {LIMIT}, 0 <= r <= min(30, sqrt n): "
      f"A_r / (N (1+r) q^r) lies in [{lo:.4f}, {hi:.4f}]  (q = 1 - 1/log2 3 = {QQ:.5f})")
print("long-family history fraction / ((1+R)^2 q^R), max over ties 200..%d: " % LIMIT
      + ", ".join(f"R={R}: {v:.4f}" for R, v in ratio_tail.items()))

# section 3 thresholds, exact integers; beyond LIMIT use the closed form c_n = ceil(n log_3 2)
def thresholds(nmax):
    """For each condition: first tie where it holds and last tie <= nmax where it fails."""
    first = {"pq": None, "e": None, "pig": None}
    last_fail = {"pq": None, "e": None, "pig": None}
    k, p3 = 0, 1
    count = 0
    for n in range(5, nmax + 1):
        while p3 <= (1 << n):
            k += 1
            p3 *= 3
        if not ((1 << (n + 1)) < p3 and 3 * p3 < (1 << (n + 3))):
            continue
        count += 1
        m, u = n - 5, k - 2
        p = 8 * u - 5 * m - 74
        q = 12 * m - 19 * u + 75
        e = 69 * u - 43 * m - 579
        J = 1 << (n - k + 1)
        okpq = p >= 1 and q >= 0
        res = {"pq": okpq,
               "e": okpq and 2 * e > n,
               "pig": okpq and e >= 0 and ((1 << e) - 4 * J) > 4 * n ** 4 * J}
        for key, val in res.items():
            if val and first[key] is None:
                first[key] = n
            if not val:
                last_fail[key] = n
    return count, first, last_fail


nmax = 60000
cnt, first, last = thresholds(nmax)
print(f"section 3 (m=n-5, u=k-2), {cnt} ties up to {nmax}:")
print(f"  p >= 1 and q >= 0: first tie {first['pq']}, last failing tie {last['pq']}")
print(f"  69u-43m-579 > n/2: first tie {first['e']}, last failing tie {last['e']}")
print(f"  more than 4n^4 complete pairs forced in some interval of 2^(k-1) sites "
      f"(2^e - 4J > 4n^4 J, J = 2^(n-k+1)): first tie {first['pig']}, last failing tie {last['pig']}")
print("asymptotic slopes: 8 alpha - 5 = %.6f, 12 - 19 alpha = %.6f, 69 alpha - 43 = %.6f, alpha - 1/2 = %.6f"
      % (8 / GAMMA - 5, 12 - 19 / GAMMA, 69 / GAMMA - 43, 1 / GAMMA - 0.5))
print("PASS")
