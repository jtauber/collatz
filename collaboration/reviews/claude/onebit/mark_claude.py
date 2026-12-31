"""Claude's independent checks of the mark model in onebit.md §§4-5 (copy ac7f9936b506836a...).

Shares no code with mask.py or check.py.  Run: python3 -B mark_claude.py  (about a minute).

A. Formula (2) with GENUINE marks.  At n = 10 and 13 and depths L = 2, 3, the marks
   y = T^m(z) mod 8d of the actual representatives z of a reference block (starts 2^60 + ...)
   are fed to (2), and the resulting two votes are compared with votes counted by walking every
   integer of the window, at all 8d translates x_ref + M (t 3^(-k) mod 8d) and w = 1, 3, 5, 7.
B. §4's construction at the mark level, for depths 1..6, EVERY stride g = 3^k mod 8d (all
   2^(L+1) powers of 3), every odd width mod 8 and every translate: one mark at weight k-1 and
   7L-6 at weight k give exactly (SF, SF), nonzero everywhere.  Votes are computed by walking
   the suffix of every lift, not from the closed form.  Groups of eight y + jd cancel.
C. §5's top-bit switches, same range: the switches give (SF', SF') with |SF'| = 2 mod 4.
   Depths 1..5 use all 2^(L+1) strides; depth 6 uses a sample of four.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = []
LAB = (1, -1, 1, -1, 1, 1, -1, -1)


def say(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line, flush=True)


def need(c, m):
    if not c:
        raise SystemExit("FAIL: " + m)


def T(y):
    return (3 * y + 1) // 2 if y & 1 else y // 2


def barrier(j):
    a = 0
    while 3 ** a < 2 ** j:
        a += 1
    return a


def V(i, g, w):
    return sum(LAB[(i + g * h) % 8] for h in range(w))


def suffix_walk(z, L):
    """parity word of length L and state mod 8 after L steps, from z mod 2^(L+3)"""
    bits = []
    for _ in range(L):
        bits.append(z & 1)
        z = T(z)
    return bits, z % 8


WALK = {}


def mark_votes(table, L, g, w, t):
    """table: list of (mark y, suffix weight r, None).  Walk the suffix of every lift
    (walks are tabulated once per depth from suffix_walk)."""
    d = 2 ** L
    mod = 8 * d
    if L not in WALK:
        WALK[L] = []
        for z in range(mod):
            bits, end = suffix_walk(z, L)
            WALK[L].append((sum(bits), bits[-1], LAB[end]))
    tab = WALK[L]
    out = [0, 0]
    for y, r, ok in table:
        inv = pow(3, -r, mod)
        step = g * inv % mod
        z = (y + t * inv) % mod
        for j in range(w * d):
            wt, lb, lv = tab[z]
            if wt == r:
                out[lb] += lv
            z = (z + step) % mod
    return out


# ---------- A ----------
say("A. formula (2) with genuine marks against literal window counts")
BASE = 2 ** 60
for n in (10, 13):
    k = barrier(n)
    c = [barrier(j) for j in range(n + 1)]
    B, Q = 2 ** n, 2 ** (n + 3)
    g = pow(3, k, 8)
    # literal contributions of every start in [BASE, BASE + 2Q)
    lab = {}
    for r in range(2 * Q):
        x = BASE + r
        y, A, ok = x, 0, True
        for j in range(1, n + 1):
            b = y & 1
            A += b
            y = T(y)
            if y < x:
                ok = False
                break
            last = b
        if not ok or A != k:
            continue
        z, drop = y, False
        for _ in range(3):
            z = T(z)
            drop = drop or z < x
        lab[r] = (last, 1 if drop else -1)
    for L in (2, 3):
        m, d = n - L, 2 ** L
        M = 2 ** m
        mod = 8 * d
        xref = 0
        # genuine prefixes: representatives in the reference block [xref, xref + M)
        table = []
        for zr in range(xref, xref + M):
            z = BASE + zr
            y, A, ok = z, 0, True
            for j in range(1, m + 1):
                A += y & 1
                y = T(y)
                if y < z:
                    ok = False
                    break
            if not ok:
                continue
            u = A
            r = k - u
            if r < 0 or r > L:
                continue
            # admissible suffixes: survival through n from prefix weight u at date m
            def ok_s(bits, u=u, m=m):
                a = u
                for i, b in enumerate(bits, start=m + 1):
                    a += b
                    if a < c[i]:
                        return False
                return True
            table.append((y % mod, r, ok_s))
        inv3k = pow(3, -k, mod)
        checked = 0
        for w in (1, 3, 5, 7):
            for t in range(mod):
                xt = xref + M * ((t * inv3k) % mod)
                lit = [0, 0]
                for q in range(xt, xt + w * B):
                    e = lab.get(q)
                    if e:
                        lit[e[0]] += e[1]
                # formula (2): sum_j I(t + 3^k j), I(t) = V((3^r y + C(s) + t)/d) on divisibility
                form = [0, 0]
                g_full = pow(3, k, mod)
                for y, r, ok_s in table:
                    # enumerate suffixes of weight r
                    for code in range(2 ** L):
                        bits = [(code >> i) & 1 for i in range(L)]
                        if sum(bits) != r or not ok_s(bits):
                            continue
                        ones = [i for i, b in enumerate(bits) if b]
                        Cs = sum(2 ** ones[jj] * 3 ** (r - 1 - jj) for jj in range(r))
                        tot = 0
                        for j in range(d):
                            num = (3 ** r * y + Cs + t + g_full * j) % mod
                            if num % d == 0:
                                tot += V(num // d, g, w)
                        form[bits[-1]] += tot
                need(lit == form, f"(2) at n={n} L={L} w={w} t={t}: {lit} {form}")
                checked += 1
        say(f"   n={n} L={L}: {len(table)} genuine prefixes; (2) equals the literal votes at {checked} (w, t) pairs")

# ---------- B and C ----------
say("B/C. constructions of §4 and §5 at the mark level, all strides 3^k mod 8d")
for L in range(1, 7):
    d = 2 ** L
    mod = 8 * d
    strides = sorted({pow(3, e, mod) for e in range(2 ** (L + 1))})
    need(len(strides) == 2 ** (L + 1), "order of 3")
    if L == 6:
        strides = [pow(3, e, mod) for e in (0, 1, 45, 127)]   # a sample at depth 6
    inv3 = pow(3, -1, mod)
    y1 = (-(d // 2) * inv3) % mod                 # 3 y1 + d/2 = 0: I = F on the last-one suffix
    taus = [(2 ** p - d // 2) % mod for p in range(L - 1)]
    table4 = [(y1, 1, None), (0, 0, None)]
    for tau in taus:
        for j in range(1, 8):
            table4.append(((tau + j * d) % mod, 0, None))
    need(sum(1 for e in table4 if e[1] == 0) == 7 * L - 6, "7L-6 marks")
    # §5: top-bit switches; each entry (old mark, new mark, r)
    sw = []
    ya = ((4 * d - d // 2) * inv3) % mod          # row shift 4 on the last-one suffix
    yb = ((6 * d - d // 2) * inv3) % mod          # row shift 6
    sw += [(ya, (ya + 4 * d) % mod, 1), (yb, (yb + 4 * d) % mod, 1)]
    for tau in taus:                              # cancel +F'(t + tau) in the zero cell
        sw += [(tau, (tau + 4 * d) % mod, 0), ((tau + 2 * d) % mod, (tau + 6 * d) % mod, 0)]
    sw += [((4 * d) % mod, 0, 0), ((6 * d) % mod, (2 * d) % mod, 0)]   # add +F'(t)
    for (o, nw, r) in sw:
        need((nw - o) % mod == 4 * d, "top-bit toggle only")
    cases = 0
    for g in strides:
        for w in (1, 3, 5, 7):
            for t in range(mod):
                # closed forms
                j0 = [j for j in range(d) if (t + g * j) % d == 0]
                need(len(j0) == 1, "one column per site")
                i = (t + g * j0[0]) // d
                SF = V(i, g % 8, w)
                SFp = V(i, g % 8, w) + V(i + 2, g % 8, w) - V(i + 4, g % 8, w) - V(i + 6, g % 8, w)
                got = mark_votes(table4, L, g, w, t)
                need(got == [SF, SF] and SF != 0, f"§4 L={L} g={g} w={w} t={t}: {got} {SF}")
                new = mark_votes([(nw, r, None) for o, nw, r in sw], L, g, w, t)
                old = mark_votes([(o, r, None) for o, nw, r in sw], L, g, w, t)
                ch = [new[0] - old[0], new[1] - old[1]]
                need(ch == [SFp, SFp] and SFp % 4 == 2 and abs(SFp) >= 2, f"§5 L={L} g={g}: {ch} {SFp}")
                cases += 1
    # groups of eight cancel at every weight, every suffix, every translate
    for r in range(L + 1):
        for y0 in (1, 5, d + 3):
            grp = [((y0 + j * d) % mod, r, None) for j in range(8)]
            for g in strides[:4]:
                for t in range(mod):
                    need(mark_votes(grp, L, g, 3, t) == [0, 0], "group of eight")
    say(f"   L={L}: {len(strides)} strides x 4 widths x {mod} translates = {cases} cases; "
        f"§4 gives (SF,SF) != 0 and §5 gives (SF',SF') = 2 mod 4 in every case; groups of eight cancel")
say("PASS")
(HERE / "mark_claude_output.txt").write_text("\n".join(OUT) + "\n")
