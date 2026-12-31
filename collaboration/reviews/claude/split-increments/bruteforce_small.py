"""Independent exact check of SplitIncrements.md at depths n <= 5.

Claude review code. Shares nothing with split_increments.py or split_recovery.py.

Method: from the definition. A letter e >= 1 has probability 2^-e. At depth n the
k-th letter (k = 1 outermost) matters only modulo P_k = 2*3^(n-k), so we enumerate
"class words" (rho_1..rho_n) with rho_k in 1..P_k, class probability
2^-rho/(1-2^-P). Two independent words with the same class at position t have
equal letters there with probability q_t = (2^P_t - 1)/(2^P_t + 1). Hence
    P(x = x' = c mod 3^n, K >= i) = prod_{t<=i} q_t * sum_{|v|=i} D_v(c)^2,
where D_v(c) is the probability of the words extending the class prefix v with
output c. A depth-first walk over the class-word tree computes every D_v.
All arithmetic is exact (integers and Fractions).

Checks (all exact):
  * M_n, b_j, and the late rows of (5): E_h p_i = b_{n-i} t_h for i >= h,
    with t_h computed from a separate walk with letter law 3*4^-e;
  * (7) pointwise: 0 <= 2 W_l <= G_l and t_l <= f_l^2;
  * branch sums: sum over first-letter classes of the branch rows = p_i;
  * (9) after integration, for every 1 <= h <= n <= 5 and 1 <= d <= n+1;
  * the terminal reduction of (11) pointwise (cancel the top a_0 late dates);
  * V_{0,r,d} = B_{r,d};
  * the late block has a common profile in every branch.
Prints exact list successes, difference quotients and entropies (binary64).
"""
from fractions import Fraction as Q
from math import fsum, log2
import sys
import time


def require(ok, tag):
    if not ok:
        raise AssertionError(tag)


def walk(n, base):
    """Walk the class-word tree at depth n.

    base = 2: ordinary letters 2^-e; base = 4: letters 3*4^-e.
    Integer weight of class rho at level k is base^(P_k - rho).
    Returns (sq, bsq, root, first) with integer entries:
      sq[i][c]      = sum over prefixes v of length i of Dv(c)^2   (unscaled)
      bsq[r][i][c]  = same, restricted to first class r (i >= 1)
      root[c]       = D_root(c)
      first[r][c]   = D_r(c), the first-class-r part of root
    and the scale factor C with true probability = C * integer weight.
    """
    mod = 3**n
    P = [2*3**(n-k) for k in range(1, n+1)]
    invs = {}
    sq = [dict() for _ in range(n+1)]
    bsq = {}
    first = {}

    def add(dct, key, val):
        dct[key] = dct.get(key, 0) + val

    def rec(k, A, B, Wv, r1):
        # node at depth k with composed map y -> A*y + B (mod 3^n), prefix weight Wv
        if k == n:
            out = B % mod
            add(sq[n], out, Wv*Wv)
            if r1 is not None:
                add(bsq[r1][n], out, Wv*Wv)
            return {out: 1}
        res = {}
        Pk = P[k]
        for rho in range(1, Pk+1):
            w = base**(Pk-rho)
            iv = invs.get(rho)
            if iv is None:
                iv = invs[rho] = pow(2, -rho, mod)
            A2 = A*3*iv % mod
            B2 = (A*iv + B) % mod
            rr = rho if k == 0 else r1
            if k == 0:
                bsq[rho] = [None] + [dict() for _ in range(n)]
            sub = rec(k+1, A2, B2, Wv*w, rr)
            if k+1 < n:
                for c, val in sub.items():
                    add(sq[k+1], c, (Wv*w*val)**2)
                    add(bsq[rr][k+1], c, (Wv*w*val)**2)
            if k == 0:
                first[rho] = {c: w*val for c, val in sub.items()}
            for c, val in sub.items():
                add(res, c, w*val)
        return res

    root = rec(0, 1, 0, 1, None)
    if n == 0:
        root = {0: 1}
    sq[0] = {c: v*v for c, v in root.items()}
    if base == 2:
        C = Q(1)
        for Pk in P:
            C *= Q(1, 2**Pk) / (1 - Q(1, 2**Pk))
    else:
        C = Q(1)
        for Pk in P:
            C *= Q(3, 4**Pk) / (1 - Q(1, 4**Pk))
    return sq, bsq, root, first, C, P


def top(v, d):
    return sum(sorted(v, reverse=True)[:d])


def run(nmax):
    data = {0: dict(V={(0, 1): Q(1)}, M=Q(1), b={0: Q(1)})}
    M = {0: Q(1)}
    tdens = {0: [Q(1)]}
    for n in range(1, nmax+1):
        t0 = time.time()
        mod = 3**n
        sq, bsq, root, first, C, P = walk(n, 2)
        q = [None] + [Q(2**Pt-1, 2**Pt+1) for Pt in P]
        qprod = [Q(1)]
        for t in range(1, n+1):
            qprod.append(qprod[-1]*q[t])
        tail = [[qprod[i]*C*C*sq[i].get(c, 0) for c in range(mod)] for i in range(n+1)]
        scale = Q(9**n)
        p = [[scale*(tail[i][c]-tail[i+1][c]) for c in range(mod)] for i in range(n)]
        p.append([scale*tail[n][c] for c in range(mod)])
        # branches by first-letter class mod 2*3^(n-1)
        btail = {r: [None]+[[qprod[i]*C*C*bsq[r][i].get(c, 0) for c in range(mod)]
                            for i in range(1, n+1)] for r in bsq}
        pb = {}
        for r in btail:
            rows = [None]
            for i in range(1, n):
                rows.append([scale*(btail[r][i][c]-btail[r][i+1][c]) for c in range(mod)])
            rows.append([scale*btail[r][n][c] for c in range(mod)])
            pb[r] = rows
        # densities
        f = [3**n*C*root.get(c, 0) for c in range(mod)]
        Mn = sum(x*x for x in f)/mod
        require(Mn == sum(sum(row) for row in p)/mod, ("energy", n))
        M[n] = Mn
        # P2 law for t_n
        _, _, root2, first2, C2, _ = walk(n, 4)
        t = [3**n*C2*root2.get(c, 0) for c in range(mod)]
        require(sum(t)/mod == 1, ("t mass", n))
        tdens[n] = t
        # nonnegativity, G_n = p_0, t_n <= f_n^2
        for row in p:
            require(min(row) >= 0, ("row sign", n))
        require(all(t[c] <= f[c]**2 for c in range(mod)), ("t<=f^2", n))
        # branch sums
        for i in range(1, n+1):
            require([sum(pb[r][i][c] for r in pb) for c in range(mod)] == p[i], ("branch sum", n, i))
        # (7): W_n <= G_n/2 with the first-letter rule at depth l = n
        P1 = P[0]
        frac_u = 1 - Q(1, 2**P1)               # share of the least exponent in a class (ordinary)
        sum_sq = (1-Q(1, 2**P1))**2/(1-Q(1, 4**P1))  # sum of squared shares in a class
        frac_t = 1 - Q(1, 4**P1)               # share of the least exponent in a class (P2)
        G = []
        for c in range(mod):
            m_r = {r: 3**n*C*first[r].get(c, 0) for r in first}
            Gc = f[c]**2 - sum(v*v for v in m_r.values())*sum_sq
            G.append(Gc)
            # e_* = least exponent maximising u_e; within a class the least exponent is largest
            best = max(m_r.values())
            if best == 0:
                continue
            rstar = min(r for r, v in m_r.items() if v == best)
            Tstar = 3**n*C2*first2[rstar].get(c, 0)*frac_t
            W = t[c] - Tstar
            require(0 <= 2*W <= Gc, ("(7)", n, c))
        require(G == p[0], ("G_n = p_0", n))
        b = {0: Q(1)}
        for j in range(1, n+1):
            b[j] = M[j]-M[j-1]
        # projections and scores
        V = {}
        proj = {}
        projb = {}
        for h in range(n, -1, -1):
            m = 3**h
            k = 3**(n-h)
            pr = [[sum(row[c] for c in range(x, mod, m))/k for x in range(m)] for row in p]
            proj[h] = pr
            projb[h] = {r: [None]+[[sum(rows[i][c] for c in range(x, mod, m))/k for x in range(m)]
                                   for i in range(1, n+1)] for r, rows in pb.items()}
            for d in range(1, n+2):
                V[h, d] = sum(top([pr[i][x] for i in range(n+1)], d) for x in range(m))/m
        data[n] = dict(V=V, M=Mn, b=b, proj=proj, projb=projb, p=p)
        # V_{0,r,d} = B_{r,d}
        for d in range(1, n+2):
            require(V[0, d] == top([b[j] for j in range(n+1)], d), ("B", n, d))
        # (5) late rows: E_h p_i = b_{n-i} t_h for i >= h
        for h in range(0, n+1):
            th = tdens[h]
            for i in range(h, n+1):
                require(proj[h][i] == [b[n-i]*x for x in th], ("late rows (5)", n, h, i))
        # (9) and the terminal reduction of (11)
        cases = 0
        for h in range(1, n+1):
            m = 3**h
            pr = proj[h]
            prb = projb[h]
            late = sorted(range(h, n+1), key=lambda i: (-b[n-i], i))
            # common profile of the late block in every branch
            for r in prb:
                for x in range(m):
                    prof = [prb[r][i][x]/b[n-i] for i in range(h, n+1)]
                    require(len(set(prof)) == 1, ("late profile", n, h, r, x))
            for d in range(1, n+2):
                total = Q(0)
                a0 = max(0, d-h)
                keep = late[a0:d]
                for x in range(m):
                    col = [pr[i][x] for i in range(n+1)]
                    J = top(col, d) - sum(top([0]+[prb[r][i][x] for i in range(1, n+1)], d) for r in prb)
                    total += J
                    small = [pr[i][x] for i in range(h)] + [pr[i][x] for i in keep]
                    Jr = top(small, d-a0) - sum(top([0]+[prb[r][i][x] for i in range(1, h)]
                                                    + [prb[r][i][x] for i in keep], d-a0) for r in prb)
                    require(J == Jr, ("terminal reduction", n, h, d, x))
                    # budget d - a0 leaves J_{h-1} unchanged
                    e1 = [pr[i][x] for i in range(h)]
                    Jh1 = top(e1, d) - sum(top([0]+[prb[r][i][x] for i in range(1, h)], d) for r in prb)
                    Jh2 = top(e1, d-a0) - sum(top([0]+[prb[r][i][x] for i in range(1, h)], d-a0) for r in prb)
                    require(Jh1 == Jh2, ("budget", n, h, d))
                lhs = total/m
                rhs = V[h, d] - data[n-1]['V'][h-1, min(d, n)]
                require(lhs == rhs, ("(9)", n, h, d))
                cases += 1
        print(f"n={n}: all exact checks passed; (9) and terminal reduction on {cases} (h,d) pairs; "
              f"M_n = {Mn} ({float(Mn):.10f}); {time.time()-t0:.1f} s", flush=True)
    return data, M


def entropy(p):
    cols = list(zip(*p))
    num = []
    tot = 0.0
    for col in cols:
        s = sum(col)
        if s == 0:
            continue
        for v in col:
            if v:
                num.append(float(v)*log2(float(s/v)))
        tot += float(s)
    return fsum(num)/tot


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    t0 = time.time()
    data, M = run(nmax)
    # data for n = 0
    print()
    print("Exact values (rounded to 8 decimals for display)")
    print(" n  S(n,n,1)     quotient d=1  d=2         d=3         r=1,d=1     r=2,d=1     H(K|x) bits")
    for h in range(1, nmax+1):
        Mh = data[h]['M']
        S = data[h]['V'][h, 1]/Mh
        den = data[h]['b'][h]
        Vprev = (lambda d: data[h-1]['V'][h-1, min(d, h)])
        quots = [(data[h]['V'][h, min(d, h+1)] - Vprev(d))/den for d in (1, 2, 3)]
        extra = []
        for r in (1, 2):
            n = h+r
            if n <= nmax:
                Vn = data[n]['V'][h, 1]
                Vm = data[n-1]['V'][h-1, 1]
                extra.append(f"{float((Vn-Vm)/den):.8f}")
            else:
                extra.append("    -     ")
        H = entropy(data[h]['p'])
        print(f"{h:2d}  {float(S):.8f}   {float(quots[0]):.8f}   {float(quots[1]):.8f}  "
              f"{float(quots[2]):.8f}  {extra[0]}  {extra[1]}  {H:.8f}")
    print()
    print("Selected exact fractions")
    print(" S(2,2,1) =", data[2]['V'][2, 1]/data[2]['M'])
    print(" b_1, b_2 =", data[2]['b'][1], data[2]['b'][2])
    print(" quotient d=1 at h=2 =", (data[2]['V'][2, 1]-data[1]['V'][1, 1])/data[2]['b'][2])
    print(f"Total time {time.time()-t0:.1f} s")


if __name__ == "__main__":
    main()
