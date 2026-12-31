"""Independent checks of meeting.md (3) (counting part) and Section 4.

Reviewer code (Claude). Exact integers and fractions; decimals only for display.

(a) U_L by a backward dynamic program over ORDERED PAIRS of counts: the number
    of pairs of positive tails from (j,a), (j,b), a<b, to (m,k-1), (m,k) that
    stay strictly ordered at every time j..m, weighted by P_{j,a} P_{j,b}.
    This does not use first-meeting exchange.
(b) U_L by the exchange sum of Section 4, sum_{a<b} [p1(a)p0(b) - p0(a)p1(b)],
    reimplemented here; also every bracket is checked to be >= 0.
(a) and (b) agree for every tie n <= 260; (b) is then used to n = 1002.
(c) The law of R: median, E R, E R^2 compared with meeting.txt; also
    E R/log n, E R^2/n, E R^(1/2) and the rescaled tail
    rho(L) = Pr(R > L) / ((n-L)/(nL)) over 1 <= L <= n-3.
(d) The single-law total variation of the time-j count, compared with the
    product-law distance U_L/(N0 N1): ratio must lie in [1, 2].
"""
from fractions import Fraction
from math import log


def cc(i):
    a = 0
    while 3**a < 2**i:
        a += 1
    return a


def is_tie(n):
    k = cc(n)
    return 2**(n+1) < 3**k and 3**(k+1) < 2**(n+3)


def forward(n):
    """P[i][a] = number of positive words of length i and weight a."""
    m = n - 1
    c = [cc(i) for i in range(m+1)]
    P = [{0: 1}]
    for i in range(1, m+1):
        row = {}
        for a in range(c[i], i+1):
            v = P[-1].get(a, 0) + P[-1].get(a-1, 0)
            if v:
                row[a] = v
        P.append(row)
    return P, c


def backward(n, c):
    """g[i][a] = (#tails (i,a)->(m,k) , #tails (i,a)->(m,k-1)), positive."""
    k, m = cc(n), n-1
    g = [None]*(m+1)
    g[m] = {k: (1, 0), k-1: (0, 1)}
    for i in range(m-1, -1, -1):
        row = {}
        for a in range(c[i], i+1):
            u0 = g[i+1].get(a, (0, 0))
            u1 = g[i+1].get(a+1, (0, 0)) if a+1 >= c[i+1] else (0, 0)
            v = (u0[0]+u1[0], u0[1]+u1[1])
            if v != (0, 0):
                row[a] = v
        g[i] = row
    return g


def U_exchange(n, brackets=False):
    k, m = cc(n), n-1
    P, c = forward(n)
    g = backward(n, c)
    N0, N1 = P[m][k], P[m][k-1]
    U = {1: N0*N1}
    single = {}
    for j in range(m-1, 1, -1):
        L = n - j
        a_s = sorted(set(P[j]) & set(g[j]))
        p0 = {a: P[j][a]*g[j][a][0] for a in a_s}
        p1 = {a: P[j][a]*g[j][a][1] for a in a_s}
        assert sum(p0.values()) == N0 and sum(p1.values()) == N1
        tot = s0 = s1 = 0
        for b in a_s:               # running totals over a < b
            tot += p0[b]*s1 - p1[b]*s0
            s0 += p0[b]
            s1 += p1[b]
        if brackets:
            for x in range(len(a_s)):
                for y in range(x+1, len(a_s)):
                    a, b = a_s[x], a_s[y]
                    assert p1[a]*p0[b] - p0[a]*p1[b] >= 0
        U[L] = tot
        # single-law TV times N0 N1 (twice), as an integer
        single[L] = sum(abs(p1[a]*N0 - p0[a]*N1) for a in a_s)
    U[n-2] = 0 if n-2 not in U else U[n-2]
    return U, N0, N1, single


def U_pairdp(n):
    k, m = cc(n), n-1
    P, c = forward(n)
    W = {(k-1, k): 1}
    U = {1: P[m][k-1]*P[m][k]}
    for i in range(m-1, 1, -1):
        new = {}
        lo_a, lo_b = max(c[i], k-1-(m-i)), max(c[i], k-(m-i))
        for a in range(lo_a, min(i, k-1)+1):
            for b in range(max(a+1, lo_b), min(i, k)+1):
                v = (W.get((a, b), 0) + W.get((a+1, b), 0)
                     + W.get((a, b+1), 0) + W.get((a+1, b+1), 0))
                if v:
                    new[(a, b)] = v
        W = new
        U[n-i] = sum(P[i].get(a, 0)*P[i].get(b, 0)*v for (a, b), v in W.items())
    return U


def main():
    ties = [n for n in range(5, 1003) if is_tie(n)]
    print(f"{len(ties)} ties in 5..1002")
    small = [n for n in ties if n <= 260]
    for n in small:
        Ue, N0, N1, _ = U_exchange(n, brackets=True)
        Ud = U_pairdp(n)
        assert all(Ue.get(L, 0) == Ud.get(L, 0) for L in range(1, n-1)), n
        assert Ue[1] == N0*N1 and Ue.get(n-2, 0) == 0
        assert all(Ue[L] >= Ue[L+1] for L in range(1, n-2))
    print(f"(a) pair DP = (b) exchange sum for U_L at all {len(small)} ties n <= 260, "
          f"every L; every exchange bracket >= 0; U_1 = N0 N1, U_(n-2) = 0, U_L nonincreasing")
    # meeting.txt values
    saved = {}
    for line in open("../../../first-drop/onebit/meeting.txt"):
        f = line.split()
        if len(f) == 4 and f[0].isdigit():
            saved[int(f[0])] = (int(f[1]), f[2], f[3])
    print("\n(c) n  median  E R (exact, 8 dp)  E R^2  | saved meeting.txt")
    rows = []
    for n in ties:
        U, N0, N1, single = U_exchange(n)
        tot = N0*N1
        tail = [Fraction(1)] + [Fraction(U.get(L, 0), tot) for L in range(1, n-1)]
        med = next(L for L, t in enumerate(tail) if 2*t <= 1)
        ER = sum(tail)
        ER2 = sum((2*L+1)*t for L, t in enumerate(tail))
        ERh = sum(((L+1)**0.5 - L**0.5)*float(t) for L, t in enumerate(tail))
        rho = [float(tail[L]) / ((n-L)/(n*L)) for L in range(1, n-2)]
        ratio = [float(Fraction(2*U[L], single[L])) for L in single if single[L]]
        rows.append((n, med, ER, ER2, ERh, min(rho), max(rho), min(ratio), max(ratio)))
        if n in saved:
            s = saved[n]
            ok = (s[0] == med and s[1] == "%.8f" % float(ER) and s[2] == "%.8f" % float(ER2))
            print(f"  {n:5d} {med:3d} {float(ER):.8f} {float(ER2):.8f} | "
                  f"{s[0]} {s[1]} {s[2]} {'match' if ok else 'MISMATCH'}")
            assert ok
    print("\n n  E R/ln n  E R^2/n  E R^(1/2)  min rho  max rho  (rho = Pr(R>L)/((n-L)/(nL)), 1<=L<=n-3)"
          "  prodTV/TV min max")
    for (n, med, ER, ER2, ERh, rmin, rmax, qmin, qmax) in rows:
        if n <= 30 or n in (40, 51, 70, 102, 251, 503, 1002) or n == ties[-1] or n % 100 < 4:
            print(f" {n:5d} {float(ER)/log(n):.4f} {float(ER2)/n:.4f} {ERh:.4f} "
                  f"{rmin:.4f} {rmax:.4f}  {qmin:.4f} {qmax:.4f}")
    late = [r for r in rows if r[0] >= 100]
    print(f"\nover ties 100..1002: rho in [{min(r[5] for r in late):.4f}, {max(r[6] for r in late):.4f}];"
          f" E R/ln n in [{min(float(r[2])/log(r[0]) for r in late):.4f}, "
          f"{max(float(r[2])/log(r[0]) for r in late):.4f}];"
          f" E R^2/n in [{min(float(r[3])/r[0] for r in late):.4f}, {max(float(r[3])/r[0] for r in late):.4f}];"
          f" median in {sorted(set(r[1] for r in rows))}")
    print(f"product-law / single-law TV over all ties and 3<=j<n: "
          f"[{min(r[7] for r in rows):.4f}, {max(r[8] for r in rows):.4f}] (must lie in [1,2])")
    print("PASS")


if __name__ == "__main__":
    main()
