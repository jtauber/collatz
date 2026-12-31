"""Brute-force check of linked.md §§1-2 in the depth-D relaxation.

Run:  uv run --offline --with numpy python -B brute_relaxed.py

At small ties n it enumerates every input z < 2^(n-D), keeps the positive
length-m prefixes (m = n-D) and their true marks y = T^m(z) mod 8d
(d = 2^D), applies assignments y -> y + 2d*a(z) (a mod 4), and lifts with
mark + 3^u t at z + tM exactly as in controls.md §1.  For each assignment
it checks, at every source and every endpoint x mod Q = 2^(n+3), for the
odd widths w = 1, 3, 5, 7:

  (A) the true model: T^n(x) mod 8 by direct iteration equals the lifted
      state, and onebit (1)  D_0(x) = sum_r J_r(x - delta_r)  exactly;
  (B) linked (1): assigned - true state = 2a 3^(k-u) mod 8 at every source;
  (C) linked §1 translation: for every two words with a common length-m
      prefix, x -> x + M 3^(-k)(C(s)-C(s')) maps every lift of the first
      to a lift of the second with the same assigned state;
  (D) linked (2):  H~_r(x) = J~_r(x - delta_r) for 1 <= r < D (all x, w);
      and records for which r >= D it fails;
  (E) the transport error  E(x) = D~_0(x) - sum_r J~_r(x - delta_r):
        |E| <= 6 * (#broken links)  and per r;
        |E| <= 6 sum_{r>=D} A_r;
        |E| <= 6 R'*(#modified words) + 6 sum_{r>=R'} A_r  for all R' > D;
  (F) induced depth-L marks for 1 <= L < D: congruent to the true mark
      mod 2^(L+1), change = 2^(L+1) a 3^(r') mod 2^(L+3), same parity
      word, and the depth-L lift law mark + 3^(u') t'' exactly;
  (G) link counts |H_r| = |J_r| = A_r = P_{n-1-r,k-1}, N_0 = sum A_r;
  (H) each word's window sum has magnitude <= 3 for odd w.
"""
import gc, random, sys
import numpy as np

ELL = [1, -1, 1, -1, 1, 1, -1, -1]

def cfun(j):
    a = 0
    while 3 ** a < 2 ** j:
        a += 1
    return a

def T(x):
    return (3 * x + 1) >> 1 if x & 1 else x >> 1

def pascal(nmax):
    C = [cfun(j) for j in range(nmax + 1)]
    P = {(0, 0): 1}
    row = {0: 1}
    for s in range(1, nmax + 1):
        new = {}
        for u, v in row.items():
            if u >= C[s]:
                new[u] = new.get(u, 0) + v
            if u + 1 >= C[s]:
                new[u + 1] = new.get(u + 1, 0) + v
        row = new
        for u, v in row.items():
            P[(s, u)] = v
    return P

def corr(bits):
    ones = [i for i, b in enumerate(bits) if b]
    r = len(ones)
    return sum((1 << i) * 3 ** (r - 1 - j) for j, i in enumerate(ones))

def window_votes(lab, W):
    # V(x) = sum_{i<W} lab[(x+i) mod Q], all x (int32 is ample: |V| <= Q)
    Q = lab.shape[0]
    S = np.zeros(Q + 1, dtype=np.int32)
    np.cumsum(lab, dtype=np.int32, out=S[1:])
    res = np.empty(Q, dtype=np.int32)
    cut = Q - W
    res[:cut + 1] = S[W:Q + 1] - S[:cut + 1]
    res[cut + 1:] = (S[Q] - S[cut + 1:Q]) + S[1:W]
    return res

def run(n, D, schemes, out, direct_sample):
    C = [cfun(j) for j in range(n + 2)]
    k = C[n]
    assert 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3), "not tied"
    B = 1 << n; Q = 8 * B; m = n - D; M = 1 << m; d = 1 << D
    P = PAS
    inv3k = pow(3, -k, Q)
    g = pow(3, k, 8)
    delta = {r: ((1 << (n - 1)) - (1 << (n - 1 - r))) * inv3k % Q for r in range(1, n - k + 1)}
    out.append(f"\n== n={n} k={k} D={D} m={m} 3^k mod 8={g}")
    # positive prefixes
    pref = []
    for z in range(M):
        x = z; A = 0; bits = []; ok = True
        for j in range(m):
            b = x & 1; bits.append(b); A += b; x = T(x)
            if A < C[j + 1]:
                ok = False; break
        if ok and k - D <= A <= k:
            pref.append((z, A, x, tuple(bits)))
    out.append(f"relevant positive prefixes: {len(pref)}")
    # population checks (G)
    A_r = {r: P.get((n - 1 - r, k - 1), 0) for r in range(0, n - k + 2)}
    fails = []
    for scheme in schemes:
        name, afun = scheme
        rng = random.Random(name)
        a_of = {z: afun(rng, z, u) for (z, u, Y, bits) in pref}
        nmod_pref = sum(1 for z in a_of if a_of[z] % 4)
        word_at = np.full(Q, -1, dtype=np.int32)
        st_at = np.full(Q, -1, dtype=np.int8)
        words = []          # (bits, u, a, last, cat)
        widx = {}
        by_prefix = {}
        nsrc = 0
        for (z, u, Y, pbits) in pref:
            a = a_of[z] % 4
            y = Y % (8 * d)
            yp = (y + 2 * d * a) % (8 * d)
            for t in range(8 * d):
                mark = (yp + 3 ** u * t) % (8 * d)
                tmark = (Y + 3 ** u * t)          # true integer T^m(z+tM)
                xs = mark; xt = tmark; A = u; sb = []; ok = True
                for j in range(D):
                    b = xs & 1
                    if b != (xt & 1):
                        fails.append(("parity changed", n, D, name)); ok = False; break
                    sb.append(b); A += b; xs = T(xs); xt = T(xt)
                    if A < C[m + j + 1]:
                        ok = False; break
                if not ok or A != k:
                    continue
                st = xs % 8; st_true = xt % 8
                if (xs - xt) % 2:
                    fails.append(("first forecast parity", n, D, name))
                # (B)
                if (st - st_true - 2 * a * 3 ** (k - u)) % 8:
                    fails.append(("(1) shift", n, D, name, z, t))
                full = pbits + tuple(sb)
                if full not in widx:
                    widx[full] = len(words)
                    last = full[-1]
                    words.append([full, u, a, last, tuple(sb), z])
                    by_prefix.setdefault(z, []).append(widx[full])
                wi = widx[full]
                x = z + t * M
                if word_at[x] != -1:
                    fails.append(("collision", n, D, x))
                word_at[x] = wi; st_at[x] = st
                nsrc += 1
                if name == "true" and (x < direct_sample or x % 97 == 0):
                    v = x
                    for _ in range(n):
                        v = T(v)
                    if v % 8 != st:
                        fails.append(("direct T^n", n, x))
        Pnk = P[(n, k)]
        if nsrc != 8 * Pnk or len(words) != Pnk:
            fails.append(("source count", n, D, nsrc, len(words), Pnk))
        # categories
        cnt_H = {}; cnt_J = {}
        labH = {r: np.zeros(Q, dtype=np.int8) for r in range(1, n - k + 1)}
        labJ = {r: np.zeros(Q, dtype=np.int8) for r in range(0, n - k + 1)}
        src = np.nonzero(word_at >= 0)[0]
        ell = np.array(ELL, dtype=np.int8)
        wl = word_at[src]; sl = st_at[src]
        for i, wd in enumerate(words):
            bits = wd[0]
            if bits[-1] == 0:
                r = 0
                while bits[-1 - r] == 0:
                    r += 1
                wd.append(("H", r)); cnt_H[r] = cnt_H.get(r, 0) + 1
            else:
                t0 = 0
                while bits[-2 - t0] == 0:
                    t0 += 1
                wd.append(("J", t0))
                for r in range(0, t0 + 1):
                    cnt_J[r] = cnt_J.get(r, 0) + 1
        catH = np.array([wd[6][1] if wd[6][0] == "H" else -1 for wd in words])
        catJ = np.array([wd[6][1] if wd[6][0] == "J" else -1 for wd in words])
        for r in labH:
            sel = src[catH[wl] == r]
            labH[r][sel] = ell[st_at[sel]]
        for r in labJ:
            sel = src[catJ[wl] >= r]
            labJ[r][sel] = ell[st_at[sel]]
        if name == schemes[0][0]:
            for r in range(1, n - k + 1):
                if cnt_H.get(r, 0) != A_r[r] or cnt_J.get(r, 0) != A_r[r]:
                    fails.append(("|H_r|=|J_r|=A_r", n, r))
            if cnt_J.get(0, 0) != A_r[0] or sum(A_r[r] for r in range(1, n - k + 1)) != P[(n - 1, k)]:
                fails.append(("N_1, N_0", n))
            out.append("A_r = " + ", ".join(f"{A_r[r]}" for r in range(0, n - k + 1)) + "  (= |H_r| = |J_r| by enumeration)")
        # (C) translation within each prefix
        # vectorised translation check: for every source x, every sibling word
        sib_fail = 0; sib_checked = 0
        order = np.argsort(wl, kind="stable")
        wl_sorted = wl[order]; src_sorted = src[order]
        bounds = np.searchsorted(wl_sorted, np.arange(len(words) + 1))
        for z, lst in by_prefix.items():
            for i in lst:
                xi = src_sorted[bounds[i]:bounds[i + 1]]
                for j in lst:
                    if i == j:
                        continue
                    tau = M * inv3k * (corr(words[i][4]) - corr(words[j][4])) % Q
                    xj = (xi + tau) % Q
                    sib_checked += len(xi)
                    bad = (word_at[xj] != j) | (st_at[xj] != st_at[xi])
                    sib_fail += int(bad.sum())
        if sib_fail:
            fails.append(("(C) translation", n, D, name, sib_fail))
        # link bookkeeping
        shift = {}
        for i, wd in enumerate(words):
            shift[i] = (2 * wd[2] * 3 ** (k - wd[1])) % 8
        nmod_words = sum(1 for i in shift if shift[i])
        broken = {r: 0 for r in range(1, n - k + 1)}
        for i, wd in enumerate(words):
            if wd[6][0] == "H":
                r = wd[6][1]
                bits = list(wd[0]); pos = n - 1 - r
                partner = bits[:pos] + [0] * r + [1]
                jdx = widx.get(tuple(partner))
                if jdx is None:
                    fails.append(("missing partner", n, r)); continue
                if shift[i] != shift[jdx]:
                    broken[r] += 1
                    if r < D:
                        fails.append(("broken link r<D", n, D, name, r))
        # (D), (E)
        tailA = {R: sum(A_r[r] for r in range(R, n - k + 1)) for R in range(0, n - k + 2)}
        fail_r_geD = set()
        maxE = 0
        labD0 = np.zeros(Q, dtype=np.int8)
        for r in labH:
            labD0 += labH[r]
        for w in (1, 3, 5, 7):
            W = w * B
            D0 = window_votes(labD0, W)        # D~_0 = sum_r H~_r
            E = D0.copy()
            for r in labH:
                E -= np.roll(window_votes(labJ[r], W), delta[r])
            del D0
            maxabs = int(np.abs(E).max())
            maxE = max(maxE, maxabs)
            if name == "true" and maxabs != 0:
                fails.append(("onebit (1)", n, w))
            del E
            for r in labH:
                diff = window_votes(labH[r], W) - np.roll(window_votes(labJ[r], W), delta[r])
                md = int(np.abs(diff).max())
                del diff
                if r < D and md != 0:
                    fails.append(("(2)", n, D, name, w, r))
                if r >= D and md != 0:
                    fail_r_geD.add(r)
                if md > 6 * broken[r]:
                    fails.append(("per-r broken bound", n, D, name, w, r))
            if maxabs > 6 * sum(broken.values()):
                fails.append(("broken bound", n, D, name, w))
            if maxabs > 6 * tailA[D]:
                fails.append(("6 sum_{r>=D} A_r", n, D, name, w))
            for Rp in range(D + 1, n - k + 2):
                if maxabs > 6 * Rp * nmod_words + 6 * tailA[Rp]:
                    fails.append(("truncation bound", n, D, name, w, Rp))
        if name == "true" and D >= 2:
            # negative controls: the checks must be able to fail
            nc = []
            W = B
            r = 1
            wrong = window_votes(labH[r], W) - np.roll(window_votes(labJ[r], W), (delta[r] + B) % Q)
            nc.append(int(np.abs(wrong).max()) > 0)
            rngw = random.Random(1)
            wshift = np.array([2 * rngw.randrange(4) for _ in words], dtype=np.int32)
            st2 = (st_at[src] + wshift[wl]) % 8
            lh = np.zeros(Q, dtype=np.int8); lj = np.zeros(Q, dtype=np.int8)
            selH = catH[wl] == r; selJ = catJ[wl] >= r
            lh[src[selH]] = ell[st2[selH]]; lj[src[selJ]] = ell[st2[selJ]]
            perword = window_votes(lh, W) - np.roll(window_votes(lj, W), delta[r])
            nc.append(int(np.abs(perword).max()) > 0)
            out.append(f"negative controls (wrong delta_1 + B; independent shift per word) detected: {nc}")
            if not all(nc):
                fails.append(("negative control not detected", n, D, nc))
        out.append(f"[{name}] modified prefixes {nmod_pref}/{len(pref)}, modified words {nmod_words}/{len(words)}, "
                   f"broken links by r {dict((r, b) for r, b in broken.items() if b)}; "
                   f"sibling translations checked {sib_checked}; max|E| {maxE} <= 6*sum_(r>=D)A_r = {6*tailA[D]}; "
                   f"(2) fails at r>=D: {sorted(fail_r_geD)}")
        # (F) induced depth-L marks
        nF = 0
        for L in range(1, D):
            dl = 1 << L; step = D - L
            for (z, u, Y, pbits) in pref:
                a = a_of[z] % 4
                yp = (Y % (8 * d) + 2 * d * a) % (8 * d)
                for t in range(1 << step):
                    def walk(markD, Ytrue_t):
                        xs = markD; xt = Ytrue_t; A = u; bits = []
                        for j in range(step):
                            b = xs & 1; bits.append(b); A += b; xs = T(xs); xt = T(xt)
                            if A < C[m + j + 1]:
                                return None
                        return xs, xt, A, tuple(bits)
                    res = walk((yp + 3 ** u * t) % (8 * d), Y + 3 ** u * t)
                    if res is None:
                        continue
                    ind, tru, up, bits0 = res
                    if up < k - L or up > k:
                        continue
                    rp = up - u
                    ind %= 8 * dl; tru_m = tru % (8 * dl)
                    if (ind - tru_m) % (2 * dl):
                        fails.append(("(F) low bits", n, D, L))
                    if (ind - tru_m - 2 * dl * a * 3 ** rp) % (8 * dl):
                        fails.append(("(F) change", n, D, L))
                    for t2 in range(8 * dl):
                        tt = t + t2 * (1 << step)
                        res2 = walk((yp + 3 ** u * tt) % (8 * d), Y + 3 ** u * tt)
                        if res2 is None or res2[3] != bits0:
                            fails.append(("(F) prefix not preserved", n, D, L)); break
                        if (res2[0] - ind - 3 ** up * t2) % (8 * dl):
                            fails.append(("(F) lift law", n, D, L)); break
                        nF += 1
        out.append(f"[{name}] induced depth-L lift-law checks: {nF}")
        del word_at, st_at, labH, labJ, labD0, src, wl, sl
        gc.collect()
    # (H)
    for gg in (1, 3):
        for w in (1, 3, 5, 7):
            for s0 in range(8):
                v = sum(ELL[(s0 + j * gg) % 8] for j in range(w))
                if abs(v) > 3 or v % 2 == 0:
                    fails.append(("(H)", gg, w, s0, v))
    return fails

if __name__ == "__main__":
    PAS = pascal(30)
    allfails = []
    out = []
    schemes = [
        ("true", lambda rng, z, u: 0),
        ("uniform-a-1", lambda rng, z, u: rng.randrange(4)),
        ("uniform-a-2", lambda rng, z, u: rng.randrange(4)),
        ("sparse-5pc", lambda rng, z, u: rng.randrange(1, 4) if rng.random() < 0.05 else 0),
        ("one-weight", lambda rng, z, u: 2 if u == KREF[0] - 1 else 0),
    ]
    KREF = [0]
    plan = [(10, 1), (10, 2), (10, 3), (13, 1), (13, 2), (13, 3), (13, 4), (18, 2), (18, 3), (18, 4), (21, 3)]
    if len(sys.argv) > 1:
        plan = [p for p in plan if p[0] <= int(sys.argv[1])]
    for (n, D) in plan:
        KREF[0] = cfun(n)
        allfails += run(n, D, schemes, out, direct_sample=4096)
        print(out[-1], file=sys.stderr, flush=True)
    print("\n".join(out))
    print("\nfailures:", allfails if allfails else "none")
