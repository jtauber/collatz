"""Small-tie search in the relaxation of controls.md: can an assignment of marks
(kept modulo 2d) leave no strict win at any endpoint and any odd width?

Finite illustration only; the theorem is asymptotic.  Written for the second
review; shares no code with controls.py.  Any assignment found is re-checked by
a separate pure-Python evaluation over all endpoints and widths 1, 3, 5, 7.
Run: uv run --offline --with numpy python -B search_check.py
"""
import math
import random
import numpy as np

ELL = [1, -1, 1, -1, 1, 1, -1, -1]


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def cc(i):
    a = 0
    while 3 ** a < 2 ** i:
        a += 1
    return a


def walk(x, s):
    bits = []
    for _ in range(s):
        bits.append(x % 2)
        x = T(x)
    return bits, x


class Inst:
    def __init__(self, n, L):
        self.n, self.L = n, L
        self.k = k = cc(n)
        self.m = m = n - L
        self.d = d = 2 ** L
        self.M, self.B, self.Q = 2 ** m, 2 ** n, 2 ** (n + 3)
        c = [cc(i) for i in range(n + 1)]
        self.pref = []
        for z in range(self.M):
            bits, y = walk(z, m)
            A, ok = 0, True
            for j in range(m):
                A += bits[j]
                if A < c[j + 1]:
                    ok = False
                    break
            if ok and k - L <= A <= k:
                self.pref.append((z, A, y % (8 * d)))
        # contribution of prefix p with choice a: list of (position, bit, label)
        self.opts = []
        for (z, u, y) in self.pref:
            yb = y % (2 * d)
            row = []
            for a in range(4):
                mk = yb + 2 * d * a
                lst = []
                for t in range(8 * d):
                    r = (mk + pow(3, u) * t) % (8 * d)
                    bits, st = walk(r, L)
                    A, ok = u, True
                    for q in range(L):
                        A += bits[q]
                        if A < c[m + q + 1]:
                            ok = False
                    if ok and A == k:
                        lst.append((z + t * self.M, bits[-1], ELL[st % 8]))
                row.append(lst)
            self.opts.append(row)
        self.true = [((y - y % (2 * d)) // (2 * d)) for (_, _, y) in self.pref]

    def contrib(self, choice):
        con = np.zeros((2, self.Q), dtype=np.int64)
        for p, a in enumerate(choice):
            for (x, b, v) in self.opts[p][a]:
                con[b, x] += v
        return con

    def votes(self, con, w):
        Q, W = self.Q, w * self.B
        ext = np.concatenate([con, con], axis=1)
        cs = np.concatenate([np.zeros((2, 1), dtype=np.int64), np.cumsum(ext, axis=1)], axis=1)
        return cs[:, W:W + Q] - cs[:, 0:Q]

    def score(self, con):
        bad = 0
        soft = 0
        for w in (1, 3):
            V = self.votes(con, w)
            prod = V[0] * V[1]
            mask = prod < 0
            bad += int(mask.sum())
            soft += int(np.minimum(np.abs(V[0]), np.abs(V[1]))[mask].sum())
        return bad, soft


def pure_check(inst, choice):
    """Independent recheck: all endpoints, widths 1,3,5,7, plain Python."""
    Q, B = inst.Q, inst.B
    con = [[0] * Q, [0] * Q]
    for p, a in enumerate(choice):
        for (x, b, v) in inst.opts[p][a]:
            con[b][x] += v
    wins = 0
    for w in (1, 3, 5, 7):
        Dv = []
        for b in (0, 1):
            s = sum(con[b][x % Q] for x in range(w * B))
            arr = []
            for x in range(Q):
                arr.append(s)
                s += con[b][(x + w * B) % Q] - con[b][x]
            Dv.append(arr)
        wins += sum(1 for x in range(Q) if Dv[0][x] * Dv[1][x] < 0)
    return wins


def anneal(inst, seed, sweeps, T0=3.0):
    rng = random.Random(seed)
    choice = list(inst.true)
    con = inst.contrib(choice)
    cur = inst.score(con)
    best = (cur, list(choice))
    P = len(choice)
    for sw in range(sweeps):
        temp = T0 * (1 - sw / sweeps) + 1e-3
        for _ in range(P):
            p = rng.randrange(P)
            a = rng.randrange(4)
            if a == choice[p]:
                continue
            for (x, b, v) in inst.opts[p][choice[p]]:
                con[b, x] -= v
            for (x, b, v) in inst.opts[p][a]:
                con[b, x] += v
            new = inst.score(con)
            dE = (new[0] - cur[0]) + 0.01 * (new[1] - cur[1])
            if dE <= 0 or rng.random() < math.exp(-dE / temp):
                choice[p] = a
                cur = new
                if cur < best[0]:
                    best = (cur, list(choice))
                    if cur[0] == 0:
                        return best
            else:
                for (x, b, v) in inst.opts[p][a]:
                    con[b, x] -= v
                for (x, b, v) in inst.opts[p][choice[p]]:
                    con[b, x] += v
    return best


if __name__ == "__main__":
    for n, L in ((10, 1), (10, 2), (10, 3), (13, 1), (13, 2), (13, 3)):
        inst = Inst(n, L)
        con = inst.contrib(inst.true)
        true_score = inst.score(con)
        found = None
        for seed in range(3):
            (sc, ch) = anneal(inst, seed, sweeps=60 if n < 18 else 8)
            if found is None or sc < found[0]:
                found = (sc, ch)
            if sc[0] == 0:
                break
        sc, ch = found
        moved = sum(1 for a, b in zip(ch, inst.true) if a != b)
        line = "n=%d L=%d k=%d relevant prefixes=%d true strict-win endpoints (w=1,3)=%d best found=%d (changed %d)" % (
            n, L, inst.k, len(inst.pref), true_score[0], sc[0], moved)
        if sc[0] == 0 and n < 18:
            line += "; pure-Python recheck over widths 1,3,5,7: %d strict wins" % pure_check(inst, ch)
        print(line, flush=True)
    # a longer run at the tie with one odd population (n=13: populations 88, 85)
    inst = Inst(13, 1)
    for seed in range(10, 14):
        sc_, ch = anneal(inst, seed, sweeps=150, T0=5.0)
        line = "n=13 L=1 long run seed %d: best strict-win endpoints %d" % (seed, sc_[0])
        if sc_[0] == 0:
            line += "; pure-Python recheck: %d" % pure_check(inst, ch)
        print(line, flush=True)
        if sc_[0] == 0:
            break
    print("done")
