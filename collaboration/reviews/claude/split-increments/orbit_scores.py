"""Independent computation of the SplitIncrements.md table to depth 11.

Claude review code. Shares nothing with split_increments.py or split_recovery.py.

Transfer by a different recurrence. For a unit x mod 3^(u+1) the admissible
first letters are e = e0 + 2k (e0 = 1 if x = 2 mod 3, else 2), with preimages
z_k = phi^k(z_0), phi(z) = 4z + 1 mod 3^u, z_0 = (2^e0 x - 1)/3. phi is a single
cycle of length 3^u (asserted). So
    S_p g(x) = (3/2^e0)^p H(z_0),   H(z) = g(z) + 4^-p H(phi z),
and H is computed backwards around the cycle. p = 1 gives f_{j}, p = 2 is T.

Arithmetic: fixed point with floor rounding at two scales (2^128 and 2^192),
which must agree to 1e-30 on every reported number; binary64 for the
illustrative diagnostics (entropy, norms, decay of (6), (7), (10), (11)).
"""
from fractions import Fraction as Q
from math import exp, fsum, log2, ceil
import sys
import time

NMAX = 11
CYCLES = {}


def require(ok, tag):
    if not ok:
        raise AssertionError(tag)


def cycle(u):
    if u not in CYCLES:
        N = 3**u
        order = []
        z = 0
        for _ in range(N):
            order.append(z)
            z = (4*z+1) % N
        require(z == 0 and len(set(order)) == N, ("single cycle", u))
        CYCLES[u] = order
    return CYCLES[u]


def start_points(u):
    """For each x mod 3^(u+1): (e0, z0) or None for non-units."""
    m = 3**(u+1)
    N = 3**u
    pts = [None]*m
    for x in range(m):
        if x % 3 == 0:
            continue
        e0 = 1 if x % 3 == 2 else 2
        y = (2**e0*x - 1) % m
        require(y % 3 == 0, "preimage")
        pts[x] = (e0, (y//3) % N)
    return pts


STARTS = {}


def transfer(g, p, exact_int, bits=0):
    N = len(g)
    u = round(__import__('math').log(N, 3)) if N > 1 else 0
    require(3**u == N, "size")
    order = cycle(u)
    if u not in STARTS:
        STARTS[u] = start_points(u)
    pts = STARTS[u]
    H = [0]*N
    if exact_int:
        sh = 2*p
        laps = 2 + ceil((bits + 80)/(sh*N))
        h = 0
        for _ in range(laps):
            for k in range(N-1, -1, -1):
                z = order[k]
                h = g[z] + (h >> sh)
                H[z] = h
        out = [0]*(3*N)
        c = 3**p
        for x, pt in enumerate(pts):
            if pt is not None:
                e0, z0 = pt
                out[x] = (c*H[z0]) >> (p*e0)
        return out
    r = 4.0**(-p)
    laps = 2 + ceil(60/(2*p*N))
    h = 0.0
    for _ in range(laps):
        for k in range(N-1, -1, -1):
            z = order[k]
            h = g[z] + r*h
            H[z] = h
    out = [0.0]*(3*N)
    for x, pt in enumerate(pts):
        if pt is not None:
            e0, z0 = pt
            out[x] = (3.0/2**e0)**p*H[z0]
    return out


def top_sums(col):
    """Prefix sums of the column sorted decreasingly: L_1, L_2, ..."""
    s = sorted(col, reverse=True)
    acc = []
    t = 0
    for v in s:
        t += v
        acc.append(t)
    return acc


def scores(bits):
    """Return V[n,h,d] as Fractions (unnormalised scores) and rows (ints)."""
    S = 1 << bits
    f = [S]
    tails = [[S]]
    V = {}
    allrows = {}
    for n in range(0, NMAX+1):
        if n:
            f = transfer(f, 1, True, bits)
            tails = [[x*x//S for x in f]] + [transfer(t, 2, True, bits) for t in tails]
        rows = [[max(0, a-b) for a, b in zip(tails[i], tails[i+1])] for i in range(n)] + [tails[n]]
        allrows[n] = rows
        mod = 3**n
        for h in range(n, -1, -1):
            m = 3**h
            if h == n:
                pr = rows
            else:
                pr = [[sum(row[x::m]) for x in range(m)] for row in rows]
            tot = [0]*(n+1)
            for col in zip(*pr):
                for k, v in enumerate(top_sums(col)):
                    tot[k] += v
            for d in range(1, n+2):
                V[n, h, d] = Q(tot[d-1], S*mod)
    return V, allrows


def fmt(x):
    return f"{float(x):.8f}"


def table(V):
    def quot(h, r, d):
        n = h+r
        return (V[n, h, min(d, n+1)] - V[n-1, h-1, min(d, n)])/(V[h, h, h+1]-V[h-1, h-1, h])
    lines = []
    lines.append(" h   S(h,h,1)    gain/energy increment, r=0             r=1        r=2")
    lines.append("                   d=1        d=2        d=3            d=1        d=1")
    for h in range(1, NMAX+1):
        vals = [V[h, h, 1]/V[h, h, h+1]] + [quot(h, 0, d) for d in (1, 2, 3)]
        vals += [quot(h, r, 1) for r in (1, 2) if h+r <= NMAX]
        lines.append(f"{h:2} " + " ".join(fmt(v) for v in vals))
    lines.append("Depth 11, all list sizes, h = 5, 11")
    for h in (5, 11):
        lines.append(f"{h} " + " ".join(fmt(V[11, h, d]/V[11, h, 12]) for d in range(1, 13)))
    return lines


def main():
    t0 = time.time()
    V1, rows1 = scores(128)
    t1 = time.time()
    V2, _ = scores(192)
    t2 = time.time()
    worst = max(abs(V1[k]-V2[k]) for k in V1)
    require(worst < Q(1, 10**30), "scale agreement")
    print(f"Fixed point at 2^128 ({t1-t0:.1f} s) and 2^192 ({t2-t1:.1f} s): "
          f"{len(V1)} scores agree within {float(worst):.1e}")
    lines = table(V2)
    for ln in lines:
        print(ln)
    # compare with the author's transcript, digit for digit
    with open(sys.argv[1] if len(sys.argv) > 1 else "../../../notes/split_increments.txt") as fh:
        theirs = fh.read().splitlines()
    mine_num = [ln.split() for ln in lines if ln.strip() and ln.split()[0].isdigit()]
    theirs_num = [ln.split() for ln in theirs if ln.strip() and ln.split()[0].isdigit()]
    require(len(mine_num) == len(theirs_num), "row count")
    mism = [(a, b) for a, b in zip(mine_num, theirs_num) if a != b]
    print(f"Rows compared with split_increments.txt: {len(mine_num)}, mismatches: {len(mism)}")
    for a, b in mism:
        print("  mine  ", a)
        print("  theirs", b)

    # ---- binary64 diagnostics ----
    S = 2.0**128
    rows = {n: [[v/S for v in row] for row in r] for n, r in rows1.items()}
    M = {n: fsum(map(fsum, rows[n]))/3**n for n in rows}
    b = {0: 1.0}
    for j in range(1, NMAX+1):
        b[j] = M[j]-M[j-1]
    print()
    print("b_j = M_j - M_{j-1}:", " ".join(f"{b[j]:.6f}" for j in range(NMAX+1)))
    # full-depth conditional entropy and its increments
    print()
    print("Full-depth conditional entropy H_n = H(K | x mod 3^n) in bits, and")
    print("the increment quotient (M_n H_n - M_{n-1} H_{n-1}) / b_n")
    Hs = {}
    for n in range(0, NMAX+1):
        acc = []
        for col in zip(*rows[n]):
            s = fsum(col)
            for v in col:
                if v > 0:
                    acc.append(v*log2(s/v))
        Hs[n] = fsum(acc)/3**n/M[n]
    for n in range(1, NMAX+1):
        q = (M[n]*Hs[n]-M[n-1]*Hs[n-1])/b[n]
        print(f"{n:2}  H_n = {Hs[n]:.8f}   quotient = {q:.8f}")
    # norms of G_j = row 0 at full depth
    print()
    print("||G_j||_p (Haar), j = 1..11, for p = 1.25, 1.5, 2, 3")
    for pw in (1.25, 1.5, 2.0, 3.0):
        vals = []
        for j in range(1, NMAX+1):
            G = rows[j][0]
            vals.append((fsum(g**pw for g in G)/3**j)**(1/pw))
        print(f" p={pw:<4} " + " ".join(f"{v:.4f}" for v in vals))
    # (6) with a = 0.2, and (7): integral of W_l
    t = [1.0]
    f = [1.0]
    print()
    print("(6) with a = 0.2: m(U_j) and the mass of t_j off U_j; (7): integral of W_l,")
    print("and max over cells of 2W_l/G_l (must be <= 1)")
    for l in range(1, NMAX+1):
        u = l-1
        N = 3**u
        order = cycle(u)
        # Mx(z) = max_k 4^-k f(phi^k z) with least k; Qt carries 16^-k t(z_k*)
        Mx = [0.0]*N
        Qt = [0.0]*N
        mx, qt = 0.0, 0.0
        for _ in range(2 + ceil(60/(2*N))):
            for k in range(N-1, -1, -1):
                z = order[k]
                if f[z] >= mx/4:
                    mx, qt = f[z], t[z]
                else:
                    mx, qt = mx/4, qt/16
                Mx[z], Qt[z] = mx, qt
        tn = transfer(t, 2, False)
        fn = transfer(f, 1, False)
        G = rows[l][0]
        pts = STARTS[u]
        W = [0.0]*(3*N)
        worst = 0.0
        for x, pt in enumerate(pts):
            if pt is None:
                continue
            e0, z0 = pt
            W[x] = tn[x] - (9.0/4**e0)*Qt[z0]
            if G[x] > 0:
                worst = max(worst, 2*W[x]/G[x])
            else:
                require(W[x] <= 1e-12, "W where G = 0")
        a = 0.2
        thr = exp(a*l)
        mU = sum(1 for v in tn if v >= thr)/3**l
        off = fsum(v for v in tn if v < thr)/3**l
        print(f"{l:2}  m(U)={mU:.3e}  mass off U={off:.4f}  int W={fsum(W)/3**l:.3e}  max 2W/G={worst:.6f}")
        t, f = tn, fn
    # (10) and (11): integrated increments of the truncated differences
    def Lsum(col, d):
        return sum(sorted(col, reverse=True)[:d])

    def proj(rr, h):
        n = len(rr)-1
        m = 3**h
        k = 3**(n-h)
        return [[fsum(row[x::m])/k for x in range(m)] for row in rr]

    def Jtrunc(n, h, d, j):
        """J_{L_d, j} at observation depth h: L_d(p_0..p_j) - T[L_d(p'_0..p'_{j-1})]."""
        p = proj(rows[n], h)
        pp = proj(rows[n-1], h-1)
        m = 3**h
        A = [Lsum([p[i][x] for i in range(j+1)], d) for x in range(m)]
        if j == 0:
            return A
        g = [Lsum([pp[i][y] for i in range(j)], d) for y in range(3**(h-1))]
        B = transfer(g, 2, False)
        return [a_-b_ for a_, b_ in zip(A, B)]

    print()
    print("(10) at full depth n = 11: integral of |J_j - J_{j-1}| for j = 1..11")
    for d in (1, 3):
        Js = [Jtrunc(11, 11, d, j) for j in range(0, 12)]
        diffs = [fsum(abs(a_-b_) for a_, b_ in zip(Js[j], Js[j-1]))/3**11 for j in range(1, 12)]
        tot = fsum(Js[11])/3**11
        V = V2
        exact = float(V[11, 11, d]-V[10, 10, d])
        print(f" d={d}: " + " ".join(f"{v:.2e}" for v in diffs)
              + f"   [int J = {tot:.10f}, V11-V10 = {exact:.10f}]")
    print()
    print("(11) at h = 5: integral of |J - J_{h-1}| for n = 5..11 (r = 0..6), d = 1..12")
    for n in range(5, NMAX+1):
        vals = []
        for d in range(1, 13):
            Jf = Jtrunc(n, 5, d, n)
            Jh = Jtrunc(n, 5, d, 4)
            vals.append(fsum(abs(a_-b_) for a_, b_ in zip(Jf, Jh))/3**5)
            if d == 1:
                chk = fsum(Jf)/3**5
                ex = float(V2[n, 5, 1]-V2[n-1, 4, 1])
                require(abs(chk-ex) < 1e-9, ("(9) float", n))
        print(f" r={n-5}: " + " ".join(f"{v:.1e}" for v in vals))
    print(f"Total time {time.time()-t0:.1f} s")


if __name__ == "__main__":
    main()
