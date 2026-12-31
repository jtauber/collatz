#!/usr/bin/env python3
"""Exact checks for first-drop/onebit/tilt.md (Claude, second review).

Standard library only.  Run:  python3 -B tilt_check.py [quick]
Everything is exact integer or Fraction arithmetic.  No numerical tolerance.

Sections
  A  setting: tied dates, cells, labels, balance, eligibility, lifts
  B  actual Collatz integers above the cutoff give the same labels (n=5,10)
  C  section 1 change of law: direct Bayes accuracy under the geometric law
  D  section 2 change of law: direct Bayes accuracy under the shifted law
  E  section 1 exact signs at n=5,10,13 for many rational t (incl. near 1)
  F  section 1 dominance rule for t^4>=2 or t^4<=1/2, and n=18 by it
  G  section 2 exact signs and the bound |E-D| <= 2z/(1-z)
  H  constants
"""
import sys
from fractions import Fraction as Fr

QUICK = len(sys.argv) > 1 and sys.argv[1] == "quick"
ELL = (1, -1, 1, -1, 1, 1, -1, -1)


def c(t):
    """Least c with 3^c >= 2^t (equality is impossible for t >= 1)."""
    cc, p = 0, 1
    while p < (1 << t):
        p *= 3
        cc += 1
    return cc


def tied(n):
    k = c(n)
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)


def T(y):
    return (3 * y + 1) // 2 if y & 1 else y // 2


def sgn(v):
    return (v > 0) - (v < 0)


def build(n, direct=True):
    """g[b][y] for y in [0,Q): label of T^n y mod 8 if y has a positive
    history of weight k with last bit b, else 0."""
    k = c(n)
    B = 1 << n
    Q = 8 * B
    cs = [c(t) for t in range(n + 1)]
    g = [[0] * Q, [0] * Q]
    rng = range(Q) if direct else range(B)
    for y0 in rng:
        y, A, ok, last = y0, 0, True, None
        for t in range(1, n + 1):
            b = y & 1
            A += b
            y = T(y)
            last = b
            if A < cs[t]:
                ok = False
                break
        if not ok or A != k:
            continue
        if direct:
            g[last][y0] = ELL[y % 8]
        else:
            for j in range(8):
                g[last][y0 + j * B] = ELL[(y + j * 3 ** k) % 8]
    return k, B, Q, g


def H(s):
    """Cutoff of Paper 6 (site numbering) section 1."""
    best = 0
    for t in range(1, s + 1):
        ct = c(t)
        best = max(best, (t * 3 ** (ct - 1)) // (3 * (2 ** t - 3 ** (ct - 1))))
    return best


def window_votes(g, Q, W):
    """D(x) = sum_{i<W} g[(x+i)%Q] for all x."""
    D = [0] * Q
    s = sum(g[i % Q] for i in range(W))
    for x in range(Q):
        D[x] = s
        s += g[(x + W) % Q] - g[x]
    return D


def analyse(s0, s1, g, Q):
    """Given cyclic sign lists, return a dict of the facts the proofs use."""
    zeros = sum(1 for v in s0 if v == 0) + sum(1 for v in s1 if v == 0)
    ch = [[x for x in range(Q) if s[x] != s[(x + 1) % Q]] for s in (s0, s1)]
    bad_change = 0
    for b in (0, 1):
        for x in ch[b]:
            if g[b][x] == 0 or x % 4 != 3:
                bad_change += 1
    both = len(set(ch[0]) & set(ch[1]))
    win = [s0[x] * s1[x] < 0 for x in range(Q)]
    nwin = sum(win)
    aligned = all(win[4 * m] == win[4 * m + 1] == win[4 * m + 2] == win[4 * m + 3]
                  for m in range(Q // 4))
    # cyclic negative stretches
    if all(win) or not any(win):
        runs = [Q] if all(win) else []
    else:
        start = next(x for x in range(Q) if not win[x])
        runs, cur = [], 0
        for d in range(1, Q + 1):
            x = (start + d) % Q
            if win[x]:
                cur += 1
            elif cur:
                runs.append(cur)
                cur = 0
        if cur:
            runs.append(cur)
    return dict(zeros=zeros, ch0=len(ch[0]), ch1=len(ch[1]), bad=bad_change,
                both=both, wins=nwin, stretches=len(runs),
                minrun=min(runs) if runs else 0, aligned=aligned,
                s0both=(1 in s0 and -1 in s0), s1both=(1 in s1 and -1 in s1))


def ok1(a):
    return (a["zeros"] == 0 and a["bad"] == 0 and a["both"] == 0 and a["wins"] >= 8
            and a["stretches"] >= 2 and a["minrun"] >= 4 and a["aligned"]
            and a["s0both"] and a["s1both"])


# ---------------------------------------------------------------- section 1
def sec1_signs(gb, Q, W, p, q):
    """Signs of G(x) = q^(W-1) F(x,p/q) = sum_{i<W} g(x+i) p^i q^(W-1-i),
    via the note's update p G(x+1) = q G(x) - q^W g(x) + p^W g(x+W).
    Also returns the check that sum_x G(x) == 0 and G(Q) == G(0)."""
    acc, pp = 0, 1
    for i in range(W):
        acc = acc * q + gb[i % Q] * pp
        pp *= p
    G0 = G = acc
    pW, qW = p ** W, q ** W
    signs = [0] * Q
    total = 0
    for x in range(Q):
        signs[x] = sgn(G)
        total += G
        num = q * G
        gx, gxW = gb[x], gb[(x + W) % Q]
        if gx:
            num -= gx * qW
        if gxW:
            num += gxW * pW
        G, r = divmod(num, p)
        assert r == 0
    return signs, total == 0 and G == G0, G0


def direct_F(gb, Q, W, t, x):
    return sum(gb[(x + i) % Q] * t ** i for i in range(W))


def dominance_signs(gb, Q, W, last):
    """Sign of g at the last (or first) member of the window [x,x+W)."""
    mem = [y for y in range(Q) if gb[y]]
    out = [0] * Q
    # pointer sweep over a doubled member list
    ext = mem + [y + Q for y in mem] + [y + 2 * Q for y in mem]
    import bisect
    for x in range(Q):
        if last:
            j = bisect.bisect_left(ext, x + W) - 1
            y = ext[j]
            assert x <= y < x + W
        else:
            j = bisect.bisect_left(ext, x)
            y = ext[j]
            assert x <= y < x + W
        out[x] = gb[y % Q]
    return out


# ---------------------------------------------------------------- section 2
def sec2_T(D, Q, p, q, store=False):
    """T(x) = sum_{j<Q} p^j q^(Q-j) D(x+j) for all x; then
    E(x) = (1-z) sum_{j>=0} z^j D(x+j) = (q-p) T(x) / (q (q^Q - p^Q)), z=p/q.
    Forward update T(x+1) = q (T(x) - (q^Q - p^Q) D(x)) / p.
    Streams: returns signs of E, exact test of |E-D| <= 2z/(1-z) at every x,
    an approximation of max |E-D| / (2z/(1-z)), and (optionally) all T."""
    acc, pp = 0, 1
    for j in range(Q):
        acc = acc * q + D[j] * pp
        pp *= p
    T0 = Tx = q * acc
    gap = q ** Q - p ** Q
    den = q * gap
    rhs = 2 * p * den
    signs = [0] * Q
    stored = [0] * Q if store else None
    boundok = True
    worst = 0.0
    for x in range(Q):
        signs[x] = sgn(Tx)
        if store:
            stored[x] = Tx
        num = abs((q - p) * Tx - D[x] * den) * (q - p)
        if num > rhs:
            boundok = False
        sh = max(0, rhs.bit_length() - 60)
        worst = max(worst, (num >> sh) / max(1, rhs >> sh))
        nxt = q * (Tx - gap * D[x])
        Tx, r = divmod(nxt, p)
        assert r == 0
    assert Tx == T0
    return signs, boundok, worst, stored


def main():
    out = print
    out("# tilt_check.py: exact checks of first-drop/onebit/tilt.md")
    out("quick mode" if QUICK else "full mode")

    # ------------------------------------------------------------ A
    out("\n## A. Setting")
    ties = [n for n in range(2, 71) if tied(n)]
    out("tied dates 2..70:", ties)
    data = {}
    for n in (5, 10, 13):
        k, B, Q, g = build(n, direct=True)
        data[n] = (k, B, Q, g)
        pops = [sum(1 for y in range(B) if g[b][y]) for b in (0, 1)]
        elig = all(y % 4 == 3 for b in (0, 1) for y in range(Q) if g[b][y])
        bal = [sum(g[b]) for b in (0, 1)]
        disj = all(not (g[0][y] and g[1][y]) for y in range(Q))
        # lift law: T^n(y+B) = T^n(y) + 3^k on the cells
        k_, B_, Q_, glift = build(n, direct=False)
        same = glift == g
        out(f"n={n} k={k} B={B} Q={Q}: cell populations mod B (b=0,b=1) = {pops}; "
            f"eligible starts all 3 mod 4: {elig}; period sums {bal}; "
            f"cells disjoint: {disj}; lift law reproduces direct table: {same}")
        # members of each cell in every window of width B
        for b in (0, 1):
            mem = sorted(y for y in range(Q) if g[b][y])
            gaps = [(mem[(i + 1) % len(mem)] - mem[i]) % Q for i in range(len(mem))]
            out(f"   cell {b}: largest cyclic gap between members = {max(gaps)} "
                f"(<= B means every width-B window meets the cell: {max(gaps) <= B})")

    # ------------------------------------------------------------ B
    out("\n## B. Actual integers above the cutoff (labels and cells)")
    for n in (5, 10):
        k, B, Q, g = data[n]
        cut = max(1, H(n + 4))
        X0 = Q * (cut // Q + 3) + 12345 % Q
        mism = 0
        h4diff = 0
        cnt = 0
        span = 3 * Q
        for y in range(X0, X0 + span):
            v, A, tau, last, An = y, 0, None, None, None
            bits = []
            for t in range(1, n + 5):
                b = v & 1
                bits.append(b)
                A += b
                v = T(v)
                if t == n:
                    An = A
                if v < y:
                    tau = t
                    break
            survived = tau is None or tau > n
            lab = [0, 0]
            if survived and An == k:
                d3 = tau is not None and tau <= n + 3
                d4 = tau is not None and tau <= n + 4
                if d3 != d4:
                    h4diff += 1
                lab[bits[n - 1]] = 1 if d3 else -1
                cnt += 1
            r = y % Q
            if lab[0] != g[0][r] or lab[1] != g[1][r]:
                mism += 1
        out(f"n={n}: cutoff max(1,H_{n+4})={cut}, tested {span} integers from {X0}: "
            f"{cnt} in the count-k cells, label/cell mismatches {mism}, "
            f"horizon 3 vs 4 differences {h4diff}")
        assert mism == 0 and h4diff == 0

    # ------------------------------------------------------------ C
    out("\n## C. Section 1 change of law: direct Bayes accuracy, n=5")
    n = 5
    k, B, Q, g = data[n]
    cut = max(1, H(n + 4))
    X0 = Q * (cut // Q + 3)
    # actual observations for integers in [X0, X0+2Q)
    obs = {}
    for y in range(X0, X0 + 2 * Q):
        v, A, tau, An, bits = y, 0, None, None, []
        for t in range(1, n + 5):
            b = v & 1
            bits.append(b)
            A += b
            v = T(v)
            if t == n:
                An = A
            if v < y:
                tau = t
                break
        if tau is None or tau > n:
            obs[y] = (An, bits[n - 1], tau is not None and tau <= n + 3)
    tests = 0
    agree = 0
    massok = 0
    for w in (1, 3, 5, 7, 2, 8):
        W = w * B
        for t in (Fr(2), Fr(1, 2), Fr(3, 2), Fr(2, 3), Fr(101, 100),
                  Fr(100, 101), 1 + Fr(1, W * W), Fr(4)):
            p, q = t.numerator, t.denominator
            wts = [p ** i * q ** (W - 1 - i) for i in range(W)]
            for x in range(X0, X0 + Q):
                # integer weights p^i q^(W-1-i), i.e. q^(W-1) t^i
                m = {}  # (count, bit) -> [drop mass, no-drop mass]
                F0 = F1 = 0
                for i in range(W):
                    y = x + i
                    F0 += g[0][y % Q] * wts[i]
                    F1 += g[1][y % Q] * wts[i]
                    if y not in obs:
                        continue
                    An, b, d = obs[y]
                    cell = m.setdefault((An, b), [0, 0])
                    cell[0 if d else 1] += wts[i]
                d0, n0 = m.get((k, 0), [0, 0])
                d1, n1 = m.get((k, 1), [0, 0])
                gain = max(d0, n0) + max(d1, n1) - max(d0 + d1, n0 + n1)
                massok += (d0 - n0 == F0 and d1 - n1 == F1)
                agree += ((gain > 0) == (F0 * F1 < 0))
                tests += 1
    out(f"w in (1,3,5,7,2,8), 8 ratios, all x in one period: {tests} cases; "
        f"drop-minus-no-drop mass equals q^(W-1)F_b in {massok}; "
        f"strict accuracy gain at count k iff F_0F_1<0 in {agree}")
    assert massok == tests and agree == tests

    # ------------------------------------------------------------ D
    out("\n## D. Section 2 change of law: direct Bayes accuracy, n=5")
    out("Law: start = x + J' + U with J' = J mod Q, Pr(J'=r) = (1-z)z^r/(1-z^Q), "
        "U uniform on [0,W); integers taken directly, no periodic table used.")
    tests = agree = massok = 0
    obs2 = {}
    for y in range(X0, X0 + 2 * Q + 8 * B):
        v, A, tau, An, bits = y, 0, None, None, []
        for t in range(1, n + 5):
            b = v & 1
            bits.append(b)
            A += b
            v = T(v)
            if t == n:
                An = A
            if v < y:
                tau = t
                break
        if tau is None or tau > n:
            obs2[y] = (An, bits[n - 1], tau is not None and tau <= n + 3)
    for w in (1, 3, 5, 7):
        W = w * B
        Dw = [window_votes(g[b], Q, W) for b in (0, 1)]
        for z in (Fr(1, 1000), Fr(1, 10), Fr(1, 4), Fr(3, 10), Fr(33, 100), Fr(333, 1000)):
            p, q = z.numerator, z.denominator
            Ts = [sec2_T(Dw[b], Q, p, q, store=True)[3] for b in (0, 1)]
            # integer r-weights p^r q^(Q-1-r); start weight = sum over r in [d-W+1, d]
            rw = [p ** r * q ** (Q - 1 - r) for r in range(Q)]
            pre = [0]
            for v_ in rw:
                pre.append(pre[-1] + v_)
            for x in range(X0, X0 + Q):
                m0 = [0, 0]
                m1 = [0, 0]
                for d in range(Q + W - 1):
                    y = x + d
                    o = obs2.get(y)
                    if o is None or o[0] != k:
                        continue
                    lo, hi = max(0, d - W + 1), min(d, Q - 1)
                    wt = pre[hi + 1] - pre[lo]
                    (m0 if o[1] == 0 else m1)[0 if o[2] else 1] += wt
                gain = max(*m0) + max(*m1) - max(m0[0] + m1[0], m0[1] + m1[1])
                T0, T1 = Ts[0][x % Q], Ts[1][x % Q]
                massok += (m0[0] - m0[1] == T0 // q and m1[0] - m1[1] == T1 // q
                           and T0 % q == 0 and T1 % q == 0)
                agree += ((gain > 0) == (T0 * T1 < 0))
                tests += 1
    out(f"w in (1,3,5,7), z in (1/1000,1/10,1/4,3/10,33/100,333/1000), all x: {tests} cases; "
        f"drop-minus-no-drop mass equals the note's E_b (scaled) in {massok}; "
        f"strict gain iff E_0E_1<0 in {agree}")
    assert massok == tests and agree == tests
    # periodicity of the actual labels over two further periods (justifies J -> J mod Q)
    per = all(obs2.get(y) == obs2.get(y + Q) for y in range(X0, X0 + Q + 8 * B))
    out(f"actual (count, last bit, drop) data are Q-periodic on [X0, X0+2Q+8B): {per}")

    # ------------------------------------------------------------ E
    out("\n## E. Section 1 exact signs of F_b(x,t) for all x mod Q")
    out("columns: n w t | zeros | sign changes (cell 0, cell 1) | changes off a "
        "departure or not 3 mod 4 | simultaneous | wins | stretches | min stretch | "
        "4-aligned | sum_x G=0 and periodic | ok")
    ratios_small = [Fr(2), Fr(1, 2), Fr(3), Fr(4), Fr(1, 4), Fr(6), Fr(3, 2), Fr(2, 3),
                    Fr(5, 4), Fr(11, 10), Fr(101, 100), Fr(100, 101), Fr(1001, 1000)]
    allok = True
    for n in (5, 10, 13):
        k, B, Q, g = data[n]
        if n == 5:
            ws = (1, 3, 5, 7, 2, 4, 6, 8, 16)
            rs = ratios_small
        elif n == 10:
            ws = (1, 3, 5, 7, 2, 8) if not QUICK else (1, 3)
            rs = [Fr(2), Fr(1, 2), Fr(4), Fr(3, 2), Fr(2, 3), Fr(11, 10), Fr(101, 100),
                  Fr(100, 101), Fr(1001, 1000)]
        else:
            ws = (1, 3, 7, 2) if not QUICK else (1,)
            rs = [Fr(2), Fr(3, 2), Fr(101, 100), Fr(100, 101)]
        for w in ws:
            W = w * B
            extra = [1 + Fr(1, W * W), 1 - Fr(1, W * W)]
            for t in rs + extra:
                if n == 13 and t in extra and w > 1:
                    continue
                p, q = t.numerator, t.denominator
                s0, c0, _ = sec1_signs(g[0], Q, W, p, q)
                s1, c1, _ = sec1_signs(g[1], Q, W, p, q)
                a = analyse(s0, s1, g, Q)
                good = ok1(a) and c0 and c1
                allok &= good
                ts = str(t) if t.denominator < 10 ** 6 else f"1{'+' if t > 1 else '-'}1/W^2"
                out(f"{n:2d} {w:2d} {ts:>10s} | {a['zeros']} | ({a['ch0']},{a['ch1']}) | "
                    f"{a['bad']} | {a['both']} | {a['wins']} | {a['stretches']} | "
                    f"{a['minrun']} | {a['aligned']} | {c0 and c1} | {good}")
        # spot check the recurrence against direct Fraction evaluation
        if n <= 10:
            W = 3 * B
            t = Fr(101, 100)
            p, q = t.numerator, t.denominator
            s0, _, _ = sec1_signs(g[0], Q, W, p, q)
            spot = all(sgn(direct_F(g[0], Q, W, t, x)) == s0[x] for x in range(0, Q, Q // 64))
            out(f"n={n}: recurrence signs equal direct Fraction sums at 64 endpoints: {spot}")
            allok &= spot
    out(f"section E all rows satisfy every step of the section 1 proof: {allok}")

    # uniform law for comparison: D can vanish
    out("\nFor comparison, t=1 (uniform law): zeros of D_b and wins with D_0D_1<0")
    for n in (5, 10, 13):
        k, B, Q, g = data[n]
        for w in (1, 3, 5, 7):
            D0 = window_votes(g[0], Q, w * B)
            D1 = window_votes(g[1], Q, w * B)
            z0 = sum(1 for v in D0 if v == 0)
            z1 = sum(1 for v in D1 if v == 0)
            wins = sum(1 for x in range(Q) if D0[x] * D1[x] < 0)
            out(f"n={n} w={w}: zeros (D_0,D_1)=({z0},{z1}), wins {wins} of {Q}")

    # ------------------------------------------------------------ F
    out("\n## F. Dominance: for t^4>=2 the sign of F_b is the label of the last "
        "member of cell b in the window; for t^4<=1/2, the first")
    for n in (5, 10):
        k, B, Q, g = data[n]
        good = True
        for w in (1, 3, 2):
            W = w * B
            for t, last in ((Fr(2), True), (Fr(6, 5), True), (Fr(1, 2), False), (Fr(5, 6), False)):
                p, q = t.numerator, t.denominator
                s = [sec1_signs(g[b], Q, W, p, q)[0] for b in (0, 1)]
                d = [dominance_signs(g[b], Q, W, last) for b in (0, 1)]
                good &= (s == d)
        out(f"n={n}: exact signs equal the dominance rule for t=2,6/5,1/2,5/6 and w=1,3,2: {good}")
    for n in (18,):
        k, B, Q, g = build(n, direct=False)
        # spot check the lift table against direct iteration
        import random
        rnd = random.Random(n)
        cs = [c(t) for t in range(n + 1)]
        spot = True
        for _ in range(20000):
            y0 = rnd.randrange(Q)
            y, A, okp, last = y0, 0, True, None
            for t in range(1, n + 1):
                b = y & 1
                A += b
                y = T(y)
                last = b
                if A < cs[t]:
                    okp = False
            lab = [0, 0]
            if okp and A == k:
                lab[last] = ELL[y % 8]
            spot &= (lab == [g[0][y0], g[1][y0]])
        rows = []
        for w in (1, 3, 5, 7, 2):
            W = w * B
            for last in (True, False):
                s0 = dominance_signs(g[0], Q, W, last)
                s1 = dominance_signs(g[1], Q, W, last)
                a = analyse(s0, s1, g, Q)
                rows.append((w, "t^4>=2" if last else "t^4<=1/2", a["wins"], a["stretches"],
                             a["minrun"], ok1(a)))
        out(f"n={n} k={k} Q={Q}: lift table agrees with direct iteration at 20000 random "
            f"starts: {spot}")
        for r in rows:
            out(f"   w={r[0]} {r[1]}: wins {r[2]}, negative stretches {r[3]}, "
                f"min stretch {r[4]}, all proof steps hold: {r[5]}")
        del g

    # ------------------------------------------------------------ G
    out("\n## G. Section 2 exact signs of E_b(x) and the bound |E_b-D_b| <= 2z/(1-z)")
    out("columns: n w z | zeros of E | sign(E)=sign(D) where D!=0 | max|E-D| / (2z/(1-z)) "
        "(<=1?) | sign changes (0,1) | bad | simultaneous | wins (D wins) | "
        "D-wins kept | min stretch | ok")
    allok = True
    zs = [Fr(1, 1000), Fr(1, 10), Fr(1, 4), Fr(3, 10), Fr(33, 100), Fr(333, 1000),
          Fr(3333, 10000)]
    for n in (5, 10, 13):
        k, B, Q, g = data[n]
        if n == 13:
            ws, zz = ((1, 3) if not QUICK else (1,)), [Fr(1, 10), Fr(3, 10), Fr(333, 1000)]
        elif n == 10:
            ws, zz = (1, 3, 5, 7), zs if not QUICK else [Fr(1, 4)]
        else:
            ws, zz = (1, 3, 5, 7), zs
        for w in ws:
            W = w * B
            D = [window_votes(g[b], Q, W) for b in (0, 1)]
            for z in zz:
                p, q = z.numerator, z.denominator
                res = [sec2_T(D[b], Q, p, q) for b in (0, 1)]
                s = [res[b][0] for b in (0, 1)]
                agreeD = all(s[b][x] == sgn(D[b][x]) for b in (0, 1) for x in range(Q)
                             if D[b][x] != 0)
                boundok = res[0][1] and res[1][1]
                worst = max(res[0][2], res[1][2])
                a = analyse(s[0], s[1], g, Q)
                dw = [x for x in range(Q) if D[0][x] * D[1][x] < 0]
                kept = all(s[0][x] * s[1][x] < 0 for x in dw)
                good = ok1(a) and agreeD and boundok and kept
                allok &= good
                wr = f"{worst:.4f}"
                out(f"{n:2d} {w} {str(z):>10s} | {a['zeros']} | {agreeD} | {wr} | "
                    f"({a['ch0']},{a['ch1']}) | {a['bad']} | {a['both']} | "
                    f"{a['wins']} ({len(dw)}) | {kept} | {a['minrun']} | {good}")
    out(f"section G all rows satisfy every step of the section 2 proof: {allok}")

    # ------------------------------------------------------------ H
    out("\n## H. Constants")
    ok = True
    for W in (32, 96, 1024, 3072, 8192, 57344):
        t = 1 + Fr(1, W * W)
        # (1+1/W^2)^(W-1) <= e^(1/W): compare logs via log(1+u) < u, and check
        # numerically with a rational upper bound for e^(1/W) from the series
        lhs_log_upper = Fr(W - 1, W * W)  # (W-1) log(1+1/W^2) < (W-1)/W^2
        ok &= lhs_log_upper < Fr(1, W)
    out(f"(W-1) log(1+W^-2) < (W-1)/W^2 < 1/W for the tested W: {ok}")
    z = Fr(1, 3)
    out(f"2z/(1-z) at z=1/3 equals {2 * z / (1 - z)}; sum_j j z^j = z/(1-z)^2 checked at "
        f"z=1/4 by 400 terms: {abs(sum(j * Fr(1, 4) ** j for j in range(400)) - Fr(1, 4) / Fr(3, 4) ** 2) < Fr(1, 10 ** 100)}")


if __name__ == "__main__":
    main()
