"""Independent numerical check of the displacement tail, ternary.md section 3
(Claude, review of 987b0e5a).  Shares no code with ternary.py.

Run:  uv run --offline --with numpy python -B tail.py

A = sum over ones of 2^i 3^-nu (nu = index of the one, i its position).
The term added by a one at position t as the (a+1)th one is
tau(t, a) = 2^t / 3^(a+1) = 2^(-H)/3, H = a log2 3 - t the height before it.
Since A is a sum of such terms, exp(cA) is a product, and the moments of A
follow a binomial update, so both can be computed exactly (in floating
point) by a dynamic programme over (time, weight) with positivity
3^a > 2^t.  Each step carries the walk weight p or q = 1 - p
(p = 1/log2 3); these weights are constant on each (t, a) and cancel in
the ratios, and they keep the numbers in range.

Output per tie n (k = c_n), for each cell b (last bit):
  E_b[A], E_b[A^s]^(1/s)/s for s = 4, 8 (bounded if E A^s <= s! C^s),
  E_b[exp(cA)] for c = 0.2, 0.4, 0.5, 0.6, 0.8, 1, and log2((N0+N1)/2^n).
A summary then shows, for each c, the largest value over ties in
successive date ranges: bounded for small c, growing for c near 1.
Validation: all quantities against direct enumeration for n <= 24.
Also the exact distribution of floor(A) per cell at n = 29 by enumeration.
"""
import math
import numpy as np
from recon import count_k, is_tie, words

LN2, LN3 = math.log(2), math.log(3)
p = 1/math.log2(3)
q = 1 - p
S = 8
CS = (0.2, 0.4, 0.5, 0.6, 0.8, 1.0)
NMAX = 3000


def binom_update(M, tau):
    """Moments after adding tau to A: M_j <- sum_i C(j,i) tau^(j-i) M_i."""
    out = np.zeros_like(M)
    for j in range(S+1):
        for i in range(j+1):
            out[j] += math.comb(j, i) * tau**(j-i) * M[i]
    return out


def dp(nmax):
    cmin = [count_k(t) for t in range(nmax+1)]
    a_idx = np.arange(nmax+2)
    # M[j, a]: walk-weighted sum of A^j over positive prefixes at time t
    M = np.zeros((S+1, nmax+2)); M[0, 0] = 1.0
    V = np.zeros((len(CS), nmax+2)); V[:, 0] = 1.0
    cnt = [0]*(nmax+2); cnt[0] = 1          # exact counts
    ties = {n for n in range(5, nmax+1) if is_tie(n)}
    res = {}
    for t in range(0, nmax):
        # record at m = t for ties n = t+1
        n = t + 1
        if n in ties:
            k = count_k(n)
            row = {}
            for b in (0, 1):
                a = k - b
                Mb = M[:, a].copy()
                Vb = V[:, a].copy()
                if b == 1:                   # last one at position m = t
                    tau = math.exp(t*LN2 - k*LN3)
                    Mb = binom_update(Mb, tau)
                    Vb = Vb * np.exp(np.array(CS)*tau)
                mom = Mb / Mb[0]
                row[b] = (mom, Vb / Mb[0])
            tot = cnt[k] + cnt[k-1]
            row["frac"] = math.log2(tot) - n
            row["N"] = (cnt[k], cnt[k-1])
            res[n] = row
        # step t -> t+1
        # term for a one from weight a; zero below the barrier (unused states)
        ex = t*LN2 - (a_idx[:t+1]+1)*LN3
        tau = np.where(a_idx[:t+1] >= cmin[t], np.exp(np.minimum(ex, 0.0)), 0.0)
        newM = np.zeros_like(M); newV = np.zeros_like(V)
        newM[:, :t+1] += q*M[:, :t+1]
        newV[:, :t+1] += q*V[:, :t+1]
        # one: binomial update vectorised over a
        upd = np.zeros((S+1, t+1))
        for j in range(S+1):
            for i in range(j+1):
                upd[j] += math.comb(j, i) * tau**(j-i) * M[i, :t+1]
        newM[:, 1:t+2] += p*upd
        newV[:, 1:t+2] += p*V[:, :t+1]*np.exp(np.outer(CS, tau))
        newcnt = [0]*(nmax+2)
        lo = cmin[t+1]
        for a in range(lo, t+2):
            newcnt[a] = cnt[a] + (cnt[a-1] if a >= 1 else 0)
        newM[:, :lo] = 0; newV[:, :lo] = 0
        M, V, cnt = newM, newV, newcnt
    return res


def enum_check(n, res):
    k = count_k(n)
    P = 3**k
    A = [[], []]
    for bits, C in words(n, k):
        A[(bits >> (n-1)) & 1].append(C / P)
    worst = 0.0
    for b in (0, 1):
        arr = np.array(A[b])
        mom = [np.mean(arr**s) for s in range(S+1)]
        ex = [np.mean(np.exp(c*arr)) for c in CS]
        mdp, vdp = res[n][b]
        worst = max(worst, max(abs(mdp[s]/mom[s]-1) for s in range(S+1)),
                    max(abs(vdp[i]/ex[i]-1) for i in range(len(CS))))
        assert len(arr) == res[n]["N"][b]
    return worst


def floor_dist(n):
    k = count_k(n)
    P = 3**k
    dist = [{}, {}]
    for bits, C in words(n, k):
        b = (bits >> (n-1)) & 1
        f = C // P
        dist[b][f] = dist[b].get(f, 0) + 1
    return dist


def main():
    res = dp(NMAX)
    print("validation against enumeration (max relative error over moments "
          "0..8 and exp(cA), c in", CS, "):")
    for n in (5, 10, 13, 18, 21, 24):
        print(" ", n, f"{enum_check(n, res):.1e}")
    print("floor(A) distribution by enumeration, n = 29 (cell: {j: count}):")
    for b, dd in enumerate(floor_dist(29)):
        print("  cell", b, dict(sorted(dd.items())))
    print("n k b E[A] E[A^4]^(1/4)/4 E[A^8]^(1/8)/8 | E[e^cA] for c in",
          CS, "| k/3 log2((N0+N1)/2^n)")
    ties = sorted(res)
    marks = (100, 200, 400, 700, 1000, 1500, 2000, 2500, 3000)
    show = [n for n in ties if n <= 70]
    for v in marks:
        near = min(ties, key=lambda n: abs(n - v))
        if near not in show:
            show.append(near)
    for n in show:
        k = count_k(n)
        for b in (0, 1):
            mom, ex = res[n][b]
            print(n, k, b, f"{mom[1]:.4f}", f"{mom[4]**0.25/4:.4f}",
                  f"{mom[8]**0.125/8:.4f}", "|",
                  " ".join(f"{v:.4g}" for v in ex),
                  "|", f"{k/3:.1f}", f"{res[n]['frac']:.2f}")
    print("max over ties in each date range of E_b[e^cA] (both cells):")
    edges = [5, 100, 500, 1000, 1500, 2000, 2500, NMAX+1]
    print("c   " + " ".join(f"[{lo},{hi})" for lo, hi in zip(edges, edges[1:])))
    for i, c in enumerate(CS):
        vals = []
        for lo, hi in zip(edges, edges[1:]):
            vals.append(max(res[n][b][1][i] for n in ties if lo <= n < hi
                            for b in (0, 1)))
        print(f"{c:<4g}" + " ".join(f"{v:.4g}" for v in vals))
    print("max over ties in each date range of E_b[A] and E_b[A^8]^(1/8)/8:")
    for s_, name in ((1, "E[A]"), (8, "E[A^8]^(1/8)/8")):
        vals = []
        for lo, hi in zip(edges, edges[1:]):
            vals.append(max((res[n][b][0][s_] ** (1/s_)) / (1 if s_ == 1 else s_)
                            for n in ties if lo <= n < hi for b in (0, 1)))
        print(f"{name:<15}" + " ".join(f"{v:.4f}" for v in vals))
    print("PASS")


if __name__ == "__main__":
    main()
