"""Idealized (o(1) = 0) realization of the construction of controls.md sections 2-4.

Written for the second review; shares no code with controls.py.

At an actual tie n and depth L we build the frequency model of section 2 from the
exact eligible-suffix structure of every relevant weight and the exact population
ratios P_{m,u}/N_b.  We then
  * check that uniform frequencies give zero derivative,
  * check that weights k-1 and k alone reach every target in E^(2d) (rank 12d),
  * build the template path, the four crossing intervals with forced choices
    (all eligible categories at every relevant weight), and the linear outside
    pieces, solving for the outside frequencies,
  * verify every sign condition of section 4 at the knots of this piecewise
    linear path (exact for piecewise linear paths), the strict target slope
    >= 1/d, frequencies >= 1/(16d), and the edit fraction.
The idealized model takes the realized normalized scores equal to the path; the
o(1) terms of sections 2 and 5 are not modelled.
Run: python3 -B construction_sim.py
"""
from fractions import Fraction as Fr
import math, random

ELL = [1, -1, 1, -1, 1, 1, -1, -1]


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def barriers(N):
    c, a, p3 = [], 0, 1
    for i in range(N + 1):
        while p3 < (1 << i):
            a += 1
            p3 *= 3
        c.append(a)
    return c


C = barriers(800)


def Ptab(s):
    row = {0: 1}
    for j in range(1, s + 1):
        new = {}
        for a, v in row.items():
            for b in (0, 1):
                if a + b >= C[j]:
                    new[a + b] = new.get(a + b, 0) + v
        row = new
    return row


def check(cond, name):
    if not cond:
        raise SystemExit("FAIL: " + name)


PRIME = (1 << 61) - 1


def rank_modp(rows):
    """Rank over F_p of an integer matrix; full rank mod p implies full rank over Q."""
    m = [[x % PRIME for x in r] for r in rows]
    r = 0
    for col in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][col]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        inv = pow(m[r][col], PRIME - 2, PRIME)
        m[r] = [x * inv % PRIME for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][col]:
                f = m[i][col]
                m[i] = [(a - f * b) % PRIME for a, b in zip(m[i], m[r])]
        r += 1
    return r


def solve_float(rows, rhs):
    """Gaussian elimination with partial pivoting (square, nonsingular)."""
    n = len(rows)
    m = [list(map(float, r)) + [float(rhs[i])] for i, r in enumerate(rows)]
    for col in range(n):
        p = max(range(col, n), key=lambda i: abs(m[i][col]))
        check(abs(m[p][col]) > 1e-12, "nonsingular")
        m[col], m[p] = m[p], m[col]
        for i in range(col + 1, n):
            f = m[i][col] / m[col][col]
            if f:
                m[i] = [a - f * b for a, b in zip(m[i], m[col])]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (m[i][n] - sum(m[i][j] * x[j] for j in range(i + 1, n))) / m[i][i]
    return x


class Model:
    def __init__(self, n, L):
        self.n, self.L = n, L
        k = C[n]
        self.k, self.m, self.d = k, n - L, 2 ** L
        d, m = self.d, self.m
        check(C[n - 1] == k - 1, "tie")
        self.g = pow(3, k, 8)
        ginv = pow(self.g, -1, 8)
        P = Ptab(m)
        self.U = list(range(max(C[m], k - L), k + 1))
        self.rho = {(u, b): Fr(P.get(u, 0), P[k - b]) for u in self.U for b in (0, 1)}
        self.Nb = (P[k], P[k - 1])
        vv = [ELL[(self.g * i) % 8] for i in range(8)]
        self.Dw = {}
        for w in (1, 3):
            vw = [sum(vv[(i + a) % 8] for a in range(w)) for i in range(8)]
            self.Dw[w] = [vw[(i + 1) % 8] - vw[i] for i in range(8)]
        # el[u][yb][a][c] = (bit, j) or None
        self.el = {}
        for u in self.U:
            for yb in range(2 * d):
                for a in range(4):
                    y = yb + 2 * d * a
                    for c in range(d):
                        r = (y + pow(3, u) * c) % (8 * d)
                        x, A, bits, good = r, u, [], True
                        for st in range(L):
                            bits.append(x % 2)
                            A += x % 2
                            x = T(x)
                            if A < C[m + st + 1]:
                                good = False
                        if good and A == k:
                            self.el[u, yb, a, c] = (bits[-1], (ginv * (x % 8)) % 8)
                        else:
                            self.el[u, yb, a, c] = None
        # eligibility independent of the choice a; bit independent of a
        for u in self.U:
            for yb in range(2 * d):
                for c in range(d):
                    e = [self.el[u, yb, a, c] for a in range(4)]
                    check(all((x is None) == (e[0] is None) for x in e), "eligibility independent of a")
                    if e[0] is not None:
                        check(len({x[0] for x in e}) == 1, "bit independent of a")
                        js = sorted(x[1] for x in e)
                        check(len({j % 2 for j in js}) == 1 and len(set(js)) == 4, "four rows of one parity")

    def deriv(self, freq):
        """Width-one derivative G[b][t], t = c + d i, from freq[(u,yb,a)]."""
        d = self.d
        zero = Fr(0) if all(isinstance(f, (int, Fr)) for f in freq.values()) else 0.0
        G = [[zero] * (8 * d) for _ in (0, 1)]
        for (u, yb, a), f in freq.items():
            if f == 0:
                continue
            for c in range(d):
                e = self.el[u, yb, a, c]
                if e is None:
                    continue
                b, j = e
                coef = self.rho[u, b] * f
                for i in range(8):
                    G[b][c + d * i] += coef * self.Dw[1][(i + j) % 8]
        return G

    def uniform(self):
        return {(u, yb, a): Fr(1, 8 * self.d) for u in self.U for yb in range(2 * self.d) for a in range(4)}


def w3(vec, d):
    D8 = 8 * d
    return [vec[t] + vec[(t + d) % D8] + vec[(t + 2 * d) % D8] for t in range(D8)]


A_ = [1, 1, 1, 1, -1, -1, -1, -1]
J_ = [1, 1.5, 2, -0.25, -1, -1, -2, -0.25]
C_ = A_[1:] + A_[:1]
CROSS = [(1, 3, Fr(2, 5), -1), (1, 7, Fr(3, 5), 1), (3, 2, Fr(5, 7), -1), (3, 6, Fr(7, 9), 1)]


def template(d, eps, s):
    """R_t(s) = eps f((t+s)/d) for all t, width one."""
    out = []
    for t in range(8 * d):
        c, i = t % d, t // d
        th = (c + s) / d
        if th <= 0.5:
            val = A_[i] + 2 * th * (J_[i] - A_[i])
        else:
            val = J_[i] + (2 * th - 1) * (C_[i] - J_[i])
        out.append(eps * val)
    return out


def simulate(n, L, eps, verbose=False):
    M = Model(n, L)
    d, k = M.d, M.k
    D8 = 8 * d
    uni = M.uniform()
    G0 = M.deriv(uni)
    check(all(abs(x) < 1e-12 for row in G0 for x in row), "uniform gives zero derivative")
    # local freedom: unknowns at weights k-1, k, with sum over a zero per low mark
    unk = []
    for u in (k - 1, k):
        for yb in range(2 * d):
            for a in range(3):
                unk.append((u, yb, a))
    cols = []
    for (u, yb, a) in unk:
        fr = {(u, yb, a): Fr(1), (u, yb, 3): Fr(-1)}
        G = M.deriv(fr)
        # coordinates: for each bit and column, rows 0..5 (E is determined by them)
        vec = []
        for b in (0, 1):
            for c in range(d):
                col = [G[b][c + d * i] for i in range(8)]
                check(sum(col[0::2]) == 0 and sum(col[1::2]) == 0, "derivative in E")
                vec += col[:6]
        cols.append(vec)
    rows = [[cols[j][i] for j in range(len(unk))] for i in range(len(cols[0]))]
    # integer version: row for bit b scaled by N_b = P_{m,k-b}
    introws = []
    for i, r in enumerate(rows):
        b = i // (6 * d)
        scaled = [x * M.Nb[b] for x in r]
        check(all(x.denominator == 1 for x in scaled), "integral scaling")
        introws.append([int(x) for x in scaled])
    rk = rank_modp(introws)
    check(rk == 12 * d, "local freedom rank 12d")
    rowsf = [[float(x) for x in r] for r in rows]

    def solve_freq(target):
        """target[b][t] in E per column -> frequencies at weights k-1,k (others uniform)."""
        rhs = [target[b][c + d * i] for b in (0, 1) for c in range(d) for i in range(6)]
        sol = solve_float(rowsf, rhs)
        fr = {key: float(v) for key, v in uni.items()}
        for (u, yb, a), x in zip(unk, sol):
            fr[u, yb, a] += x
            fr[u, yb, 3] -= x
        return fr

    h = eps * eps
    xs = []
    for (w, row, th, dr) in CROSS:
        tstar = d * row + math.floor(d * th)
        sstar = float(d * th - math.floor(d * th))
        xs.append((sstar, w, tstar, dr))
    xs.sort()
    # crossing-interval forced derivatives
    knots = [(0.0, template(d, eps, 0.0))]
    intervals = []
    for (sstar, w, tstar, dr) in xs:
        cst, ist = tstar % d, tstar // d
        fr = dict(uni)
        forced = 0
        for u in M.U:
            for yb in range(2 * d):
                e = M.el[u, yb, 0, cst]
                if e is None:
                    continue
                vals = [M.Dw[w][(ist + M.el[u, yb, a, cst][1]) % 8] for a in range(4)]
                # strict whenever possible: most negative for down, most positive for up
                a_ch = min(range(4), key=lambda a: vals[a]) if dr < 0 else max(range(4), key=lambda a: vals[a])
                check(dr * vals[a_ch] >= 0, "weakly monotone choice exists")
                for a in range(4):
                    fr[u, yb, a] = Fr(1, 2 * d) if a == a_ch else Fr(0)
                forced += 1
        G = M.deriv(fr)
        G = [[float(x) for x in row] for row in G]
        for b in (0, 1):
            Gw = G[b] if w == 1 else w3(G[b], d)
            check(dr * Gw[tstar] >= 1.0 / d - 1e-12, "target slope >= 1/d")
        mid = template(d, eps, sstar)
        lo = [[mid[t] - h * G[b][t] for t in range(D8)] for b in (0, 1)]
        hi = [[mid[t] + h * G[b][t] for t in range(D8)] for b in (0, 1)]
        intervals.append((sstar, w, tstar, dr, G, lo, hi, forced))
    # path knots: (s, value[b][t]) piecewise linear
    pts = [(0.0, [template(d, eps, 0.0)] * 2)]
    for (sstar, w, tstar, dr, G, lo, hi, forced) in intervals:
        pts.append((sstar - h, lo))
        pts.append((sstar, [template(d, eps, sstar)] * 2))
        pts.append((sstar + h, hi))
    pts.append((1.0, [template(d, eps, 1.0)] * 2))
    # boundary condition: R_t(1) = R_{t+1}(0)
    t0, t1 = template(d, eps, 0.0), template(d, eps, 1.0)
    check(all(abs(t1[t] - t0[(t + 1) % D8]) < 1e-12 for t in range(D8)), "boundary condition")
    # outside pieces: slopes, frequencies
    minfreq = 1.0
    maxdev = 0.0
    edit_out = 0.0
    pieces = [(pts[0], pts[1])] + [(pts[3 * q + 3], pts[3 * q + 4]) for q in range(4)]
    for (sa, va), (sb, vb) in pieces:
        slope = [[(vb[b][t] - va[b][t]) / (sb - sa) for t in range(D8)] for b in (0, 1)]
        for b in (0, 1):
            for c in range(d):
                col = [slope[b][c + d * i] for i in range(8)]
                check(abs(sum(col[0::2])) < 1e-9 and abs(sum(col[1::2])) < 1e-9, "outside slope in E")
        fr = solve_freq(slope)
        Gchk = M.deriv(fr)
        check(all(abs(float(Gchk[b][t]) - slope[b][t]) < 1e-9 for b in (0, 1) for t in range(D8)),
              "outside frequencies realize slope")
        minfreq = min(minfreq, min(float(x) for x in fr.values()))
        # transport cost: mass moved per low mark, relative to population, times length
        for u in (k - 1, k):
            for yb in range(2 * d):
                moved = sum(max(0.0, 1.0 / (8 * d) - float(fr[u, yb, a])) for a in range(4))
                edit_out = max(edit_out, moved * 2 * d)
    for (s, v) in pts:
        tm = template(d, eps, s)
        maxdev = max(maxdev, max(abs(v[b][t] - tm[t]) for b in (0, 1) for t in range(D8)))
    check(minfreq >= 1.0 / (16 * d), "frequencies >= 1/(16d)")
    # sign checks at all knots; the path is linear between consecutive knots
    targets = {(tstar, w): (sstar, dr) for (sstar, w, tstar, dr, *_r) in intervals}
    margin_nontarget = float("inf")
    margin_target_out = float("inf")
    for (sa, va), (sb, vb) in zip(pts, pts[1:]):
        for w in (1, 3):
            Va = [va[b] if w == 1 else w3(va[b], d) for b in (0, 1)]
            Vb = [vb[b] if w == 1 else w3(vb[b], d) for b in (0, 1)]
            for t in range(D8):
                key = (t, w)
                if key in targets and sa >= targets[key][0] - h - 1e-12 and sb <= targets[key][0] + h + 1e-12:
                    sstar, dr = targets[key]
                    # inside the target's crossing interval: zero at s_*, signs on each side
                    for b in (0, 1):
                        slope = (Vb[b][t] - Va[b][t]) / (sb - sa)
                        check(dr * slope >= 1.0 / d - 1e-9, "target monotone in interval")
                        check(abs(Va[b][t] if sa > sstar - 1e-12 else Vb[b][t]) < 1e-12, "target zero at s_*")
                    continue
                vals = [Va[0][t], Va[1][t], Vb[0][t], Vb[1][t]]
                check(all(x > 0 for x in vals) or all(x < 0 for x in vals),
                      "same strict sign both bits n=%d L=%d t=%d w=%d s=[%.5f,%.5f] vals=%s" % (n, L, t, w, sa, sb, vals))
                if key in targets:
                    margin_target_out = min(margin_target_out, min(abs(x) for x in vals))
                else:
                    margin_nontarget = min(margin_nontarget, min(abs(x) for x in vals))
    # target values at interval edges: correct side by at least h/d
    for (sstar, w, tstar, dr, G, lo, hi, forced) in intervals:
        for b in (0, 1):
            lw = lo[b] if w == 1 else w3(lo[b], d)
            hw = hi[b] if w == 1 else w3(hi[b], d)
            check(-dr * lw[tstar] >= h / d - 1e-12 and dr * hw[tstar] >= h / d - 1e-12, "edges by strict slope")
    # edit fraction at each weight: outside transport + forced intervals
    edit_cross = 4 * 2 * h * 0.75
    if verbose:
        print("  n=%d k=%d g=%d L=%d eps=%g: weights %s, forced categories per interval %s"
              % (n, k, M.g, L, eps, M.U, [iv[7] for iv in intervals]))
        print("    min outside frequency %.5f (bound 1/(16d)=%.5f); max |path-template| %.2e = %.2f h"
              % (minfreq, 1 / (16 * d), maxdev, maxdev / h))
        print("    min margin at knots: other coordinates %.3e = %.3f eps; targets outside their interval %.3e = %.2f h/d"
              % (margin_nontarget, margin_nontarget / eps, margin_target_out, margin_target_out * d / h))
        print("    edit fraction per weight <= %.4f outside + %.2e crossings" % (edit_out, edit_cross))
    return dict(minfreq=minfreq, maxdev=maxdev, margin=margin_nontarget, edit=edit_out + edit_cross)


def sync_logic(trials=20000):
    """Section 5 rule on abstract monotone votes: one bit moves per step, by 0 or 2."""
    rng = random.Random(7)
    for _ in range(trials):
        npos = rng.randrange(20, 60)
        par = [rng.randrange(2), rng.randrange(2)]
        if par == [1, 1]:
            continue
        dr = rng.choice((-1, 1))
        # steps: each position moves one bit (or none) by 0 or 2*dr
        steps = []
        for _ in range(npos):
            b = rng.randrange(3)
            steps.append((b, 2 * dr if (b < 2 and rng.random() < 0.6) else 0))
        # choose cut
        odd = [b for b in (0, 1) if par[b] == 1]
        if odd:
            ob = odd[0]
            strict = [p for p, (b, s) in enumerate(steps) if b == ob and s != 0]
            if not strict:
                continue
            cut = rng.choice(strict)  # cut immediately before this departure
        else:
            cut = rng.randrange(npos)
        vals = [[0] * (npos + 1) for _ in (0, 1)]
        for b in (0, 1):
            for p, (bb, s) in enumerate(steps):
                vals[b][p + 1] = vals[b][p] + (s if bb == b else 0)
            # target at cut: 0 for even, -dr for odd (+1 before a down step, -1 before an up step)
            target = 0 if par[b] == 0 else -dr
            shift = target - vals[b][cut]
            vals[b] = [x + shift for x in vals[b]]
        for p in range(npos + 1):
            check(vals[0][p] * vals[1][p] >= 0, "no strict disagreement")
    return True


if __name__ == "__main__":
    print("Idealized construction (o(1) terms set to zero)")
    for n in (59, 62, 67, 70, 151, 400):
        for L in (1, 2, 3, 4):
            if C[n] > n - L:
                continue
            best = None
            for eps in (0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002):
                try:
                    r = simulate(n, L, eps)
                    best = eps
                    break
                except SystemExit as e:
                    last = str(e)
            check(best is not None, "some eps works n=%d L=%d (%s)" % (n, L, last))
            simulate(n, L, best, verbose=True)
            # and every smaller eps in the list also works
            for eps in (0.002, 0.001):
                if eps < best:
                    simulate(n, L, eps)
    sync_logic()
    print("section 5 synchronization rule: no strict disagreement in random monotone trials")
    print("PASS")
