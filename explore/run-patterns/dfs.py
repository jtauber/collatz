"""General search: is there a cycle of T(n) = (3n + sig)/2 (odd), n/2 (even), with K odd steps,
p steps and at most m runs?  sig = +1 is Collatz; sig = -1 (3n - 1) has real cycles to test on.

Runs are indexed from the cycle's minimum s_1 (a run start). With x_j = (1 - u_j)/s_j,
u_j = (2/3)^k_j, the exact identity is  Lam := sig (p ln2 - K ln3) = sum_j sig ln(1 + sig x_j).
Facts used:
  s_j + sig = 2^k_j a_j (a_j odd), so k_j <= Y_j := log2(s_j + sig)           (Lemma 8)
  Y_{j+1} <= log2(3^Y_j / 2 + (1 + sig)/4)                                     (growth)
  s_j >= s_1                                                                     (minimum)
The parity vector of s_1 is fixed bit by bit (a prefix of n bits is one class mod 2^n). When
a class has at most one member in the allowed interval for s_1, that member is followed
concretely until its trajectory drops below it (or comes back: a real cycle).
"""
import sys, math, time
from decimal import Decimal as D, getcontext
getcontext().prec = 120
sys.setrecursionlimit(20000)

LN2, LN3 = D(2).ln(), D(3).ln()
DELTA = float(LN3 / LN2)
A15 = math.log2(1.5)
YSTAR = 1 / (DELTA - 1)


def step(y, sig):
    if y > 60:
        return DELTA * y - 1 + 1e-15 * y
    return math.log2(3.0 ** y / 2 + (1 + sig) / 4) + 1e-12


def Mf(y, r, sig):
    """Upper bound on the climbs of r runs from height y."""
    t = 0.0
    while r > 0 and y <= 60:
        t += y
        y = step(y, sig)
        r -= 1
    if r <= 0:
        return t
    return t + (r * YSTAR + (y - YSTAR) * (DELTA ** r - 1) / (DELTA - 1)) * (1 + 1e-12) + r * 1e-9


def ginv(need, r, sig):
    """Least y with Mf(y, r) >= need (a safe lower value)."""
    lo, hi = -1.0, 1e30
    if Mf(hi, r, sig) < need:
        return hi
    for _ in range(300):
        mid = (lo + hi) / 2
        if Mf(mid, r, sig) >= need:
            hi = mid
        else:
            lo = mid
    return lo


class Search:
    def __init__(self, K, P, m, sig=1, limit=10 ** 7):
        self.K, self.P, self.m, self.sig = K, P, m, sig
        self.limit = limit
        lam = float(sig * (P * LN2 - K * LN3))
        assert lam > 0, "Lam must be positive"
        self.lam = lam
        self.nodes = self.cands = self.maxdepth = 0
        self.survivors, self.unresolved = [], []
        self.checked = set()

    def bootstrap(self):
        K, m, sig, lam = self.K, self.m, self.sig, self.lam
        # s_1 >= 1/(3 (e^Lam - 1)) (sig = +1) or 1/(3 Lam) (sig = -1)
        s1min = 1 / (3 * math.expm1(lam)) if sig == 1 else 1 / (3 * lam)
        s1min = max(1, int(s1min * (1 - 1e-12)))
        s1max = m / lam + 1
        for _ in range(80):
            y1max = math.log2(s1max + sig) + 1e-9
            if Mf(y1max, m, sig) < K:
                return None
            g = {}
            for j in range(2, m + 1):
                need = K - Mf(y1max, j - 1, sig)
                g[j] = ginv(need, m + 1 - j, sig) if need > 0 else -1.0
            tot = 1.0
            for j in range(2, m + 1):
                if g[j] < 1:
                    tot += 1
                elif g[j] < 1000:
                    tot += min(1.0, s1max / (2.0 ** g[j] - 1))
            new = tot / lam * (1 + 2.0 / s1min) * (1 + 1e-12) + 1
            if new >= s1max * (1 - 1e-13):
                break
            s1max = new
        self.S1LO, self.S1HI, self.g = s1min, int(s1max) + 1, g
        self.EPS = max(1e-9, 4.0 * (m + 2) / s1min)
        return True

    def run(self):
        if self.bootstrap() is None:
            return "killed by the budget alone"
        m, g = self.m, self.g
        self.y1hi = math.log2(self.S1HI + self.sig)
        self.near, self.far = {}, {}
        for j in range(0, m + 2):
            nr, fr = 0, 0.0
            for i in range(max(j + 1, 2), m + 1):
                if g[i] > self.y1hi + 1:
                    fr += 2.0 ** (1 - g[i]) if g[i] < 1000 else 0.0
                else:
                    nr += 1
            self.near[j], self.far[j] = nr, fr
        self.node(1, 0, 0, 0, 0, 0, 0.0, 0.0)
        if self.unresolved:
            return f"UNRESOLVED {len(self.unresolved)}"
        return f"{len(self.survivors)} survivors"

    def fix(self, st, b):
        n, r, x, h = st
        if (b - x) & 1:
            r += 1 << n
            x += 3 ** h
        if b:
            x = (3 * x + self.sig) >> 1
            h += 1
        else:
            x >>= 1
        return (n + 1, r, x, h)

    def interval(self, j_known, pin, extra):
        lam, E = self.lam, self.EPS
        lo = max(self.S1LO, int(pin / lam * (1 - E)) if pin > 0 else self.S1LO)
        den = lam - self.far[j_known + 1]
        hi = (pin + extra + self.near[j_known + 1]) / den * (1 + E) + 1 if den > 0 else 1e300
        return lo, min(self.S1HI, int(min(hi, 1e300)) + 1)

    def concrete(self, st, lo, hi):
        n, r = st[0], st[1]
        mod = 1 << n
        s = lo + ((r - lo) % mod)
        if (hi - s) // mod > self.limit:
            self.unresolved.append((n, r, lo, hi))
            return
        while s <= hi:
            if s % 2 == 1 and s not in self.checked:
                self.cands += 1
                self.checked.add(s)
                x = s
                for _ in range(10 ** 6):
                    x = x >> 1 if x % 2 == 0 else (3 * x + self.sig) >> 1
                    if x <= s:
                        break
                if x == s:
                    self.survivors.append(s)
                elif x > s:
                    self.unresolved.append(s)
            s += mod

    def node(self, j, n, r, x, h, ksum, pin, logmu):
        """Start of run j: bits 0..n-1 fixed (runs 1..j-1 complete), s_j ~ 2^logmu s_1."""
        self.nodes += 1
        self.maxdepth = max(self.maxdepth, j)
        K, m, g, sig = self.K, self.m, self.g, self.sig
        st = (n, r, x, h)
        lE = math.log2(1 + self.EPS)
        mu = 2.0 ** logmu
        if j > m:   # all m runs used: the class must close the cycle; check what is left
            lo, hi = self.S1LO, self.S1HI
            self.concrete(st, lo, hi)
            return
        lo, hi = self.interval(j - 1, pin, (1.0 / mu) * (1 + self.EPS) if j > 1 else 1.0)
        if lo > hi:
            return
        if (1 << n) > hi - lo:
            self.concrete(st, lo, hi)
            return
        yj = logmu + math.log2(hi + sig) + lE + 1e-9
        if j >= 2 and (yj < g[j] or logmu < -lE - 1e-9):
            return
        if ksum + Mf(yj, m - j + 1, sig) < K:
            return
        ones = st
        for k in range(1, int(yj) + 1):
            ones = self.fix(ones, 1)
            ynext = logmu + k * A15 - 1 + math.log2(hi + sig) + 2 * lE + 1e-9
            if j + 1 <= m and ynext < g[j + 1]:
                continue
            if ksum + k + Mf(ynext, m - j, sig) < K:
                continue
            ex = self.fix(ones, 0)
            u = (2.0 / 3.0) ** k
            pin2 = pin + (1 - u) / mu
            extra = 1.0 if j + 1 <= m else 0.0   # no run m + 1
            if j + 1 <= m and g[j + 1] > self.y1hi + 1:
                extra = 2.0 ** (1 - g[j + 1]) * hi
            lo2, hi2 = self.interval(j, pin2, extra)
            lo2, hi2 = max(lo2, lo), min(hi2, hi)
            if lo2 > hi2:
                continue
            if (1 << ex[0]) > hi2 - lo2:
                self.concrete(ex, lo2, hi2)
                continue
            zs = ex
            for l in range(1, 10 ** 6):
                if l > 1:
                    zs = self.fix(zs, 0)
                lm = logmu + k * A15 - l
                if lm < -2 * lE - 1e-9:
                    break
                y2 = lm + math.log2(hi2 + sig) + 2 * lE + 1e-9
                if j + 1 <= m and y2 < g[j + 1]:
                    break
                if ksum + k + Mf(y2, m - j, sig) < K:
                    break
                self.node(j + 1, zs[0], zs[1], zs[2], zs[3], ksum + k, pin2, lm)


def main(K, P, m, sig=1):
    S = Search(K, P, m, sig)
    t0 = time.time()
    res = S.run()
    tag = f"m={m} K={K} sig={sig:+d}: Lam=2^{math.log2(S.lam):.2f}"
    if not hasattr(S, "g"):
        print(f"{tag}; {res}")
    else:
        gs = [round(S.g[j], 1) for j in range(2, min(m, 6) + 1)]
        print(f"{tag}; s1 in [2^{math.log2(S.S1LO):.2f}, 2^{math.log2(S.S1HI):.2f}]; "
              f"g = {gs}; nodes {S.nodes}, depth {S.maxdepth}, checked {S.cands}; {res}; "
              f"{time.time() - t0:.1f} s")
        for s in S.survivors[:5]:
            print("  CYCLE MINIMUM", s)
    return S


if __name__ == "__main__":
    a = sys.argv[1:]
    main(int(a[0]), int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1)
