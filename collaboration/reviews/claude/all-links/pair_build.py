"""Build explicit pairs of section 3 of all_links.md and verify them by literal walks.

Follows the paired construction of Paper 7 (first-drop/ordered/ordered.md, section 5)
through length m = n-5 with weight u = k-2, then lifts so that the lower output is
4 mod 32 and the upper 13 mod 32. Every claim is then re-checked on the final
integers by walking them n steps from scratch: positivity at every step, weight k,
the final five letters, the last bits and the family parameters t = 1 and t = 3.
Independent of all_links.py. Run: python3 -B pair_build.py
"""
import random

U_HEAD = 488060929395154635847200399515
Z_HEAD = 991507586719487529035848376801


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def walk(x, s):
    w = []
    for _ in range(s):
        w.append(x & 1)
        x = T(x)
    return w, x


def positive(word):
    a, p3, p2 = 0, 1, 1
    for b in word:
        if b:
            p3 *= 3
        p2 *= 2
        if p3 <= p2:
            return False
    return True


def ties(lo, hi):
    out = []
    k, p3 = 0, 1
    for n in range(1, hi + 1):
        while p3 <= (1 << n):
            k += 1
            p3 *= 3
        if n >= lo and (1 << (n + 1)) < p3 and 3 * p3 < (1 << (n + 3)):
            out.append((n, k))
    return out


log = []
# ---- the head (Paper 7, section 5) ----
pos = []
for i in range(-3, 16):
    w, y = walk(U_HEAD + i, 102)
    if positive(w):
        pos.append((i, sum(w), y - Z_HEAD))
assert pos == [(0, 65, 9), (4, 65, 0), (12, 65, 9)], pos
log.append("head: among U+i, -3<=i<=15, exactly offsets 0,4,12 positive through 102 steps, "
           "weight 65, outputs z+9, z, z+9")


def block_ok(lo_state, gap, s, f):
    w1, y1 = walk(lo_state, s)
    w2, y2 = walk(lo_state + gap, s)
    if sum(w1) != f or sum(w2) != f:
        return None
    return y2 - y1, w1, w2


def ratio_prefix_min(word):
    # min over prefixes of 3^a / 2^i, returned as (num, den) compared via cross-multiplication
    best = (1, 1)
    a = 0
    for i, b in enumerate(word, 1):
        a += b
        if 3 ** a * best[1] < best[0] * 2 ** i:
            best = (3 ** a, 2 ** i)
    return best


def ratio_suffix_max(word):
    best = (1, 1)
    s = len(word)
    for j in range(s):
        suf = word[j:]
        num, den = 3 ** sum(suf), 2 ** len(suf)
        if num * best[1] > best[0] * den:
            best = (num, den)
    return best


for rho in (1854, 1086, 1598, 1982, 446, 2014):
    gap, w1, w2 = block_ok(rho, 9, 11, 7)
    assert gap == 9
    for wd in (w1, w2):
        a, b = ratio_prefix_min(wd)
        assert 2 * a >= b          # every prefix ratio >= 1/2
log.append("stage 1: the six lower states mod 2^11 return gap 9 with weight 7 on both paths; prefix ratios >= 1/2")
for rho in (156, 157):
    gap, w1, w2 = block_ok(rho, 9, 8, 5)
    assert gap == 9
    for wd in (w1, w2):
        a, b = ratio_suffix_max(wd)
        assert a <= 6 * b          # every suffix ratio <= 6
log.append("stage 3: lower states 156, 157 mod 256 return gap 9 with weight 5; suffix ratios <= 6")

G = range(2, 21)


def build(n, k, rng):
    m, u = n - 5, k - 2
    p = 8 * u - 5 * m - 74
    q = 12 * m - 19 * u + 75
    assert p >= 1 and q >= 0
    assert 806 + 19 * p + 8 * q == m and 513 + 12 * p + 5 * q == u
    zlo = U_HEAD + 4            # lower path input
    L, wt = 102, 65
    ylo, gap = Z_HEAD, 9

    def lift_to(rho, s):
        nonlocal zlo, ylo
        j = ((rho - ylo) * pow(3, -wt, 1 << s)) % (1 << s)
        zlo += j << L
        ylo += j * 3 ** wt

    def advance(s, f):
        nonlocal ylo, gap, L, wt
        res = block_ok(ylo, gap, s, f)
        assert res is not None
        gap = res[0]
        ylo = walk(ylo, s)[1]
        L += s
        wt += f

    for _ in range(64):
        lift_to(rng.choice((1854, 1086, 1598, 1982, 446, 2014)), 11)
        advance(11, 7)
        assert gap == 9
    for blk in range(p):
        last = blk == p - 1
        while True:
            rho = rng.randrange(1 << 19)
            res = block_ok(rho, gap, 19, 12)
            if res and (res[0] == 9 if last else res[0] in G):
                break
        lift_to(rho, 19)
        advance(19, 12)
    assert gap == 9
    for _ in range(q):
        lift_to(rng.choice((156, 157)), 8)
        advance(8, 5)
        assert gap == 9
    assert (L, wt) == (m, u)
    lift_to(4, 5)
    assert ylo % 32 == 4 and (ylo + 9) % 32 == 13
    return zlo - 4, zlo, p, q          # (upper input = offset 0, lower input = offset 4)


rng = random.Random(31122026)
B_cache = {}
for n, k in [ties(1260, 1400)[0], ties(3051, 3200)[0]]:
    B = 1 << n
    seen = set()
    for rep in range(3):
        zu, zl, p, q = build(n, k, rng)
        assert zl - zu == 4
        wu, yu = walk(zu, n)
        wl, yl = walk(zl, n)
        assert positive(wu) and positive(wl)
        assert sum(wu) == k and sum(wl) == k
        assert wl[-5:] == [0, 0, 1, 0, 1] and wu[-5:] == [1, 0, 0, 1, 0]
        assert wl[-1] == 1 and wu[-1] == 0
        # family parameters: zeros between the (k-1)th one and position n-1 in the root
        ones_l = [i for i, b in enumerate(wl) if b]
        ones_u = [i for i, b in enumerate(wu) if b]
        t_l = (n - 1) - ones_l[-2] - 1        # root itself: final one at n-1
        t_u = (n - 1) - ones_u[-2] - 1        # member: root has final one at n-1
        assert (t_l, t_u) == (1, 3)
        # suffix ratio check behind positivity: 3^k / 2^n > 2
        assert 3 ** k > 2 * 2 ** n
        assert (zu % B) not in seen and (zl % B) not in seen
        seen.update({zu % B, zl % B})
    log.append(f"n={n}, k={k}: p={p}, q={q}; three pairs built; each pair z, z+4 is positive through n steps "
               f"with weight k; words end 10010 (bit 0, family t=3) and 00101 (bit 1, family t=1); "
               f"the six starts are distinct mod 2^n")
log.append("PASS")
print("\n".join(log))
