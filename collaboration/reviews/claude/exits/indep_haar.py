"""Independent evaluation of the Haar term B of exits.md, section 4.

Written from the definitions, without reusing exits.py.

B_m = (1/2) int_1^{3/2} E_mu A_m(u, z) du/u, where A_m(u, z) is the largest
gain g_k = 3^k/2^{s_k} of an inverse word of length k <= m admissible at z
whose prefix gains all satisfy g_i >= u. All breakpoints are of the form
3^i/2^s, so B_m = alpha log 3 + beta log 2 with alpha, beta rational, and
the tail bound (7), T_m = (1/2) sum_{|w|=m} 2^{-s_w} log c_w, has the same
form. We compute alpha, beta exactly by two methods:

  atoms: enumerate words, group them by cylinder, split Z_3 into atoms
         (a cylinder minus its maximal sub-cylinders), integrate the
         envelope on each atom;
  brute: for each residue r mod 3^m, run the integer inverse map directly
         on r to find the admissible words, integrate the envelope, average.

Then enclose log 2 and log 3 rigorously and print B_m and B_m + T_m.
Standard library only; writes nothing.
"""
import sys
import time
from fractions import Fraction as Fr


# ---------- rigorous logs ----------

def atanh_bounds(z, terms=80):
    """Lower and upper bounds for atanh(z), 0 <= z < 1, z rational."""
    s = Fr(0)
    for j in range(1, 2 * terms, 2):
        s += z ** j / j
    N = 2 * terms + 1
    rem = z ** N / (N * (1 - z * z))
    return s, s + rem


L2 = tuple(2 * v for v in atanh_bounds(Fr(1, 3)))          # log 2
L32 = tuple(2 * v for v in atanh_bounds(Fr(1, 5)))         # log 3/2
L3 = (L2[0] + L32[0], L2[1] + L32[1])                      # log 3


def enclose(alpha, beta):
    """Interval for alpha log 3 + beta log 2."""
    a = sorted((alpha * L3[0], alpha * L3[1]))
    b = sorted((beta * L2[0], beta * L2[1]))
    return a[0] + b[0], a[1] + b[1]


# ---------- envelope integral ----------

def envelope(pairs):
    """int_1^{3/2} max{g : c >= u} du/u for pairs (c, g) with c, g given as
    (i, s) meaning 3^i/2^s, all c > 1. Returns (alpha, beta) rationals."""
    val = lambda p: Fr(3 ** p[0], 2 ** p[1])
    ps = sorted(pairs, key=lambda cg: val(cg[0]), reverse=True)
    alpha = beta = Fr(0)
    best = Fr(0)
    for idx, (c, g) in enumerate(ps):
        gv = val(g)
        if gv > best:
            best = gv
        nxt = ps[idx + 1][0] if idx + 1 < len(ps) else (0, 0)  # u = 1
        # best * (log c - log nxt), log(3^i/2^s) = i log3 - s log2
        alpha += best * (c[0] - nxt[0])
        beta += best * (-(c[1]) + nxt[1])
    return alpha, beta


# ---------- word enumeration ----------

def words_upto(m):
    """Yield (k, s_list) for words of length 1..m with all prefix gains > 1.
    Each word: tuple of prefix sums s_1..s_k."""
    out = []
    stack = [((), 0)]
    while stack:
        pref, s = stack.pop()
        k = len(pref)
        if k >= 1:
            out.append(pref)
        if k == m:
            continue
        l = 1
        while 2 ** (s + l) < 3 ** (k + 1):
            stack.append((pref + (s + l,), s + l))
            l += 1
    return out


def residue(pref):
    """b_w mod 3^k with b_w = sum_i 3^(i-1) 2^(-s_i)."""
    k = len(pref)
    mod = 3 ** k
    inv2 = pow(2, -1, mod)
    return sum(3 ** (i - 1) * pow(inv2, si, mod)
               for i, si in enumerate(pref, 1)) % mod


def cg(pref):
    """(c, g) as (i, s) pairs: c = min prefix gain, g = final gain."""
    k = len(pref)
    best = None
    for i, si in enumerate(pref, 1):
        if best is None or Fr(3 ** i, 2 ** si) < Fr(3 ** best[0], 2 ** best[1]):
            best = (i, si)
    return best, (k, pref[-1])


def atoms_method(m, ws):
    cyl = {}
    for pref in ws:
        key = (len(pref), residue(pref))
        cyl.setdefault(key, []).append(cg(pref))
    parent = {}
    for (k, r) in cyl:
        par = None
        for j in range(k - 1, 0, -1):
            if (j, r % 3 ** j) in cyl:
                par = (j, r % 3 ** j)
                break
        parent[(k, r)] = par
    atom = {key: Fr(1, 3 ** key[0]) for key in cyl}
    for key, par in parent.items():
        if par is not None:
            atom[par] -= Fr(1, 3 ** key[0])
    alpha = beta = Fr(0)
    for key in cyl:
        if atom[key] == 0:
            continue
        assert atom[key] > 0
        pairs = []
        node = key
        while node is not None:
            pairs.extend(cyl[node])
            node = parent[node]
        a, b = envelope(pairs)
        alpha += atom[key] * a
        beta += atom[key] * b
    roots = [key for key, p in parent.items() if p is None]
    assert roots == [(1, 2)], roots
    return alpha / 2, beta / 2


def brute_method(m):
    """For each r mod 3^m, the integer inverse map applied to r itself."""
    mod = 3 ** m
    alpha = beta = Fr(0)
    for r in range(mod):
        pairs = []
        # stack: (integer ancestor, depth k, s, min (i,s))
        stack = [(r, 0, 0, None)]
        while stack:
            z, k, s, cmin = stack.pop()
            if k == m:
                continue
            l = 1
            while 2 ** (s + l) < 3 ** (k + 1):
                t = (z << l) - 1
                if t % 3 == 0:
                    g = (k + 1, s + l)
                    if cmin is None or Fr(3 ** g[0], 2 ** g[1]) < Fr(3 ** cmin[0], 2 ** cmin[1]):
                        c = g
                    else:
                        c = cmin
                    pairs.append((c, g))
                    stack.append((t // 3, k + 1, s + l, c))
                l += 1
        if pairs:
            a, b = envelope(pairs)
            alpha += a
            beta += b
    return alpha / (2 * mod), beta / (2 * mod)


def tail(ws, m):
    alpha = beta = Fr(0)
    for pref in ws:
        if len(pref) != m:
            continue
        c, g = cg(pref)
        w = Fr(1, 2 ** pref[-1]) / 2
        alpha += w * c[0]
        beta -= w * c[1]
    return alpha, beta


def main():
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    BRUTE = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    t0 = time.time()
    ws_all = words_upto(M)
    print(f"log2 in [{float(L2[0]):.17f}, {float(L2[1]):.17f}], width {float(L2[1]-L2[0]):.1e}")
    print("m  words(len m)  B_m low  B_m high  B_m+T_m high  brute agrees")
    for m in range(1, M + 1):
        ws = [w for w in ws_all if len(w) <= m]
        nm = sum(1 for w in ws if len(w) == m)
        a, b = atoms_method(m, ws)
        lo, hi = enclose(a, b)
        ta, tb = tail(ws, m)
        tlo, thi = enclose(ta, tb)
        agree = ""
        if m <= BRUTE:
            ba, bb = brute_method(m)
            agree = "exact" if (ba, bb) == (a, b) else f"DIFFER {ba} {bb}"
            assert (ba, bb) == (a, b)
        print(m, nm, f"{float(lo):.12f}", f"{float(hi):.12f}",
              f"{float(hi + thi):.12f}", agree, f"({time.time()-t0:.1f} s)")
        if m == 1:
            # B_1 = (1/4) log(3/2)
            assert (a, b) == (Fr(1, 4), Fr(-1, 4))
        if m == 12:
            print("   B_12 low > 0.14550680:", lo > Fr(14550680, 10 ** 8),
                  "  B_12+T_12 high < 0.15297528:", hi + thi < Fr(15297528, 10 ** 8))
            print(f"   exact: B_12 = ({a}) log 3 + ({b}) log 2"
                  if len(str(a)) < 200 else "   (exact coefficients too long to print)")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
