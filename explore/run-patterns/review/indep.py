"""An independent search, written from argument.md and not from dfs.py: exact affine run maps
(s_j = (3^h s + c) / 2^n on the class), exact integer bisection for the pin, Decimal bootstrap.
Prints every candidate minimum it would check, for comparison with dfs.Search.checked."""
import sys, math, json
from decimal import Decimal as D, getcontext
getcontext().prec = 110
LN2, LN3 = D(2).ln(), D(3).ln()
def log2(x): return D(x).ln() / LN2
def T(n): return n >> 1 if n & 1 == 0 else (3 * n + 1) >> 1
def f(y):
    if y > 200: return y * LN3 / LN2 - 1 + (D(3) ** (-y)) / LN2
    return log2((D(3) ** y) / 2 + D(1) / 2)
DEL = LN3 / LN2
TINY = D(2) ** -150      # 3^-y / ln 2 < 2^-150 for y > 100
def M(y, r):
    """sum y_0..y_{r-1}, y_{i+1} = f(y_i); above y = 100, f(y) <= DEL y - 1 + TINY (an upper bound)"""
    t = D(0)
    while r > 0 and y <= 100:
        t += y; y = f(y); r -= 1
    if r <= 0: return t
    ys = (1 - TINY) / (DEL - 1)          # fixed point of z -> DEL z - 1 + TINY
    return t + r * ys + (y - ys) * (DEL ** r - 1) / (DEL - 1)
def ginv(need, r):
    if need <= 0: return D(-1)
    lo, hi = D(0), D(10) ** 25
    for _ in range(160):
        mid = (lo + hi) / 2
        if M(mid, r) >= need: hi = mid
        else: lo = mid
    return lo - D(10) ** -20

class Indep:
    def __init__(self, K, P, m):
        self.K, self.P, self.m = K, P, m
        self.lam = P * LN2 - K * LN3
        assert self.lam > 0
        lam = self.lam
        self.S1LO = int(1 / (3 * (lam.exp() - 1)))          # floor: s_1 >= this
        s1max = D(m) / lam + 1
        for _ in range(60):
            y1max = log2(s1max + 1)
            g = {j: ginv(K - M(y1max, j - 1), m + 1 - j) for j in range(2, m + 1)}
            tot = 1 + sum((D(1) if g[j] < 1 else min(D(1), s1max / (D(2) ** g[j] - 1))) if g[j] < 3000 else D(0)
                          for j in range(2, m + 1))
            new = tot / lam
            if new >= s1max * (1 - D(10) ** -40): break
            s1max = new
        self.S1HI, self.g, self.y1max = int(s1max) + 1, g, y1max
        self.ok = M(y1max, m) >= K
        self.cands, self.nodes = set(), 0

    def gl(self, j):
        return self.g[j] if 2 <= j <= self.m else D(-1)

    def rest(self, s, J):
        """upper bound on sum_{i > J} x_i, i <= m (runs J+1.. not yet known)"""
        if not hasattr(self, "p2g"):
            self.p2g = {i: (D(2) ** self.g[i] - 1 if self.g[i] >= 1 else D(1)) for i in range(2, self.m + 1) if self.g[i] <= 2000}
        t = D(0)
        ds = D(s)
        for i in range(J + 1, self.m + 1):
            if i in self.p2g:
                t += 1 / max(ds, self.p2g[i])
        return t

    def bounds(self, runs, lo, hi):
        """runs: list of (A, C, k) with s_i = (A s + C) (A, C Fractions as (num, den) ints);
        returns the integer interval of s in [lo, hi] allowed by the pin."""
        J = len(runs)
        def xs(s):
            out = []
            for (a, c, den, k) in runs:
                si = D(a * s + c) / D(den)
                out.append((1 - (D(2) / 3) ** k) / si)
            return out
        def low_ok(s):    # necessary: sum (x - x^2/2) <= Lam  (decreasing in s)
            return sum(x - x * x / 2 for x in xs(s)) <= self.lam * (1 + D(10) ** -30)
        def up_ok(s, nxt):      # necessary: Lam <= sum x + bound for run J+1 + rest (decreasing in s)
            b = sum(xs(s))
            if J < self.m:
                if nxt is not None:
                    a, c, den = nxt
                    b += 1 / max(D(s), D(a * s + c) / D(den))
                else:
                    b += 1 / D(s)
            return self.lam <= (b + self.rest(s, J + 1)) * (1 + D(10) ** -30)
        return low_ok, up_ok

    def run(self):
        if not self.ok:
            return "budget alone"
        # node: n bits fixed, class r, runs fixed so far
        self.node([], 0, 0, 0, self.S1LO, self.S1HI)
        return f"nodes {self.nodes}, candidates {len(self.cands)}"

    def affine(self, r, n):
        """T^n(s) = (A s + C)/2^n for s = r mod 2^n: returns A, C."""
        x, h = r, 0
        for _ in range(n):
            if x & 1: h += 1
            x = T(x)
        A = 3 ** h
        C = x * (1 << n) - A * r
        return A, C

    def interval(self, runs, nxt, lo, hi):
        low_ok, up_ok = self.bounds(runs, lo, hi)
        # least s in [lo, hi] with low_ok
        if runs:
            if not low_ok(hi): return None
            a, b = lo, hi
            if not low_ok(a):
                while b - a > 1:
                    mid = (a + b) // 2
                    if low_ok(mid): b = mid
                    else: a = mid
                lo = b
        if not up_ok(lo, nxt): return None
        a, b = lo, hi
        if not up_ok(b, nxt):
            while b - a > 1:
                mid = (a + b) // 2
                if up_ok(mid, nxt): a = mid
                else: b = mid
            hi = a
        return lo, hi

    def concrete(self, r, n, lo, hi):
        mod = 1 << n
        s = lo + ((r - lo) % mod)
        assert (hi - s) // mod < 10 ** 7
        while s <= hi:
            if s & 1: self.cands.add(s)
            s += mod

    def node(self, runs, r, n, ksum, lo, hi):
        """runs 1..J fixed (J = len(runs)); bits 0..n-1 of s_1 fixed (class r)."""
        self.nodes += 1
        J, m = len(runs), self.m
        if J == m:
            if ksum != self.K: return
            iv = self.interval(runs, None, lo, hi)
            if iv: self.concrete(r, n, *iv)
            return
        A, C = self.affine(r, n)    # s_{J+1} = (A s + C) / 2^n
        nxt = (A, C, 1 << n) if J > 0 else None
        iv = self.interval(runs, nxt, lo, hi)
        if iv is None: return
        lo, hi = iv
        if (1 << n) > hi - lo:
            self.concrete(r, n, lo, hi); return
        # s_{J+1} at the top of the interval, and the minimum
        sJ1hi = (A * hi + C) / (1 << n)
        if J > 0 and (A * hi + C) < hi * (1 << n) and (A * lo + C) < lo * (1 << n):
            return                                        # s_{J+1} < s_1 throughout
        YJ1 = log2(D(A * hi + C) / D(1 << n) + 1)
        if J + 1 >= 2 and YJ1 < self.gl(J + 1): return
        if ksum + M(YJ1, m - J) < self.K: return
        for k in range(1, int(YJ1) + 1):
            # fix k ones, then zeros
            rr, nn = r, n
            ok = True
            for b in [1] * k + [0]:
                rr, nn = self.fixbit(rr, nn, b)
            run = (A, C, 1 << n, k)
            l = 1
            while True:
                if l > 1:
                    rr, nn = self.fixbit(rr, nn, 0)
                # s_{J+2} = T^{nn}(s); bound it at hi
                A2, C2 = self.affine(rr, nn)
                s2hi = D(A2 * hi + C2) / D(1 << nn)
                if J + 2 <= m and log2(s2hi + 1) < self.gl(J + 2): break
                if s2hi < lo: break
                if J + 2 <= m and ksum + k + M(log2(s2hi + 1), m - J - 1) < self.K: break
                if J + 1 == m and ksum + k < self.K: break
                self.node(runs + [run], rr, nn, ksum + k, lo, hi)
                l += 1

    def fixbit(self, r, n, b):
        # choose bit n of s so that T^n(s) has parity b
        x = r
        for _ in range(n): x = T(x)
        if (x & 1) != b:
            r += 1 << n
        return r, n + 1

if __name__ == "__main__":
    K, P, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    S = Indep(K, P, m)
    print(f"S1 in [{S.S1LO}, {S.S1HI}], g2..4 = {[float(S.g[j]) for j in (2, 3, 4)]}", flush=True)
    res = S.run()
    print(res)
    json.dump(sorted(S.cands), open(sys.argv[4], "w"))
