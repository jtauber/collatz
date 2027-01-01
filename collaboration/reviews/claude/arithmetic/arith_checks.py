"""Claude's independent checks for arithmetic-exits/arithmetic.md (body cc27d70ee05f).

Shares no code with Astra's check.py. Standard library only, exact integer arithmetic
wherever a comparison decides anything.

    python3 -I -B collaboration/reviews/claude/arithmetic/arith_checks.py
"""
import itertools
import math
import random
from fractions import Fraction

ALPHA = math.log2(3)


def v2(n):
    return (n & -n).bit_length() - 1


def step(x, d):
    """One odd-to-odd step of S_d: returns (next odd, valuation)."""
    t = 3 * x + d
    v = v2(t)
    return t >> v, v


# ---------------------------------------------------------------- intro example
def example():
    d, Y, mid = 7, 524288, 11273
    rows = []
    for x0, cls, v_first in ((427491, 1, 4), (284819, 3, 6)):
        assert x0 % 7 == cls and Y // 2 < x0 <= Y
        x, k, s, at_mid, first = x0, 0, 0, None, None
        while True:
            x, v = step(x, d)
            k += 1; s += v
            if first is None:
                first = v
            if x == mid and at_mid is None:
                at_mid = (k, s)
            if x > Y:
                break
        assert first == v_first
        rows.append((x0, at_mid, (x, k, s)))
    print("example", rows)
    assert rows[0][1] == (3, 10) and rows[1][1] == (4, 11)
    assert rows[0][2] == (556949, 28, 44) and rows[1][2] == (556949, 29, 45)


# ---------------------------------------------------------------- Theorem 3 gaps
def order(a, d):
    if d == 1:
        return 1
    k, x = 1, a % d
    while x != 1:
        x = x * a % d; k += 1
    return k


def params(d):
    if d == 1:
        return 1, 1, 0
    p = order(2, d)
    pow2 = {pow(2, g, d): g for g in range(p)}
    h = 1
    while pow(3, h, d) not in pow2:
        h += 1
    return p, h, pow2[pow(3, h, d)]


def gap_exact(p, h, g, j1, z1, j2, z2):
    """R^j2 P^z2 / (R^j1 P^z1) as a pair (a, b) meaning 2^a / 3^b."""
    return (g * (j2 - j1) + p * (z2 - z1), h * (j2 - j1))


def sharp(d):
    """Return (p, h, g, N, K, exact G_{N-1}, exact G_N) by exact comparison of every gap."""
    p, h, g = params(d)
    four_thirds = lambda a, b: (3 * (2 ** a) if a >= 0 else 0, 4 * 3 ** b)   # unused helper shape

    def largest_gap(n):
        # points: log2 of R^j reduced into [0, p): j*(g - h*alpha) mod p, with the integer lift z
        pts = []
        for j in range(n):
            val = j * (g - h * ALPHA)
            z = -math.floor(val / p)
            pts.append((val + z * p, j, z))
        pts.sort()
        pts.append((pts[0][0] + p, pts[0][1], pts[0][2] + 1))
        best = None
        for (x1, j1, z1), (x2, j2, z2) in zip(pts, pts[1:]):
            a, b = gap_exact(p, h, g, j1, z1, j2, z2)
            # exact ratio 2^a/3^b; compare candidates exactly
            r = Fraction(2) ** a / Fraction(3) ** b
            assert r >= 1
            if best is None or r > best:
                best = r
        return best

    n, prev = 1, None
    while True:
        G = largest_gap(n)
        if G <= Fraction(4, 3):
            return p, h, g, n, 2 + h * n, prev, G
        prev = G
        n += 1


def as_pow(fr):
    """Write a Fraction of the form 2^a 3^b (a, b of either sign) exactly."""
    def split(n):
        a = v2(n); n >>= a
        b = 0
        while n % 3 == 0:
            n //= 3; b += 1
        assert n == 1
        return a, b
    a1, b1 = split(fr.numerator); a2, b2 = split(fr.denominator)
    num = "*".join(s for s in (f"2^{a1}" if a1 else "", f"3^{b1}" if b1 else "") if s) or "1"
    den = "*".join(s for s in (f"2^{a2}" if a2 else "", f"3^{b2}" if b2 else "") if s) or "1"
    return f"{num}/{den}"


def theorem3_table():
    want = {1: 5, 5: 19, 7: 24, 11: 41, 13: 141, 17: 52, 19: 136, 23: 333}
    for d, K_claim in want.items():
        p, h, g, N, K, Gprev, G = sharp(d)
        extra = ""
        if d in (7, 23):
            extra = f" G_(N-1) = {as_pow(Gprev)}, G_N = {as_pow(G)}"
        print(f"d={d:2d} p={p:2d} h={h} g={g:2d} N={N:3d} K={K:3d}{extra}")
        assert K == K_claim
        if d != 1:
            assert Gprev > Fraction(4, 3) > G
        else:
            assert G == Fraction(4, 3) and Gprev > Fraction(4, 3)
    p, h, g, N, K, Gprev, G = sharp(7)
    assert (Gprev, G) == (Fraction(3 ** 6, 2 ** 9), Fraction(2 ** 13, 3 ** 8))
    p, h, g, N, K, Gprev, G = sharp(23)
    assert (Gprev, G) == (Fraction(2 ** 487, 3 ** 307), Fraction(2 ** 506, 3 ** 319))
    # residues and cosets in the table
    assert (2 * pow(3, -1, 7)) % 7 == 3 and (2 * pow(3, -1, 23)) % 23 == 16 and (5 * 16) % 23 == 11
    squares23 = {x * x % 23 for x in range(1, 23)}
    H23 = {pow(2, a, 23) * pow(3, b, 23) % 23 for a in range(11) for b in range(11)}
    assert H23 == squares23 and 5 not in squares23 and 1 in squares23
    assert {pow(2, a, 7) * pow(3, b, 7) % 7 for a in range(3) for b in range(6)} == set(range(1, 7))
    print("table residues and cosets OK")


# ---------------------------------------------------------------- §3.2 finite facts
def section32():
    # block covers
    for hh, L in ((1, 4), (4, 12)):
        mod = 3 ** (hh + 1)
        vals = set()
        cnt = 0
        for w in itertools.combinations(range(L), hh):
            cnt += 1
            C = sum(3 ** (hh - 1 - i) * 2 ** w[i] for i in range(hh))
            for e in (1, 2):
                vals.add((C + 3 ** hh * e) % mod)
        units = {x for x in range(mod) if x % 3}
        assert vals == units, (hh, len(vals))
        print(f"block h={hh}: {cnt} date sets cover all {len(units)} units mod {mod}")
    # base mod 27: 18 consecutive dates give every unit
    for v in (4, 6):
        for start in range(v + 1, v + 2):
            got = {(9 + 3 * 2 ** v + 2 ** u) % 27 for u in range(start, start + 18)}
            assert got == {x for x in range(27) if x % 3}
    # date envelope (8): build the allocation exactly as described and test 2^u_j >= 3^j, u_j <= 3j+27
    worst = 0
    for v in (4, 6):
        for a in range(3, 335):
            lo, hi = [0, v, v + 1], [0, v, v + 18]
            pos = v + 18
            rest = a - 3
            nblocks, singles = divmod(rest, 4)
            j = 3
            for i in range(nblocks):
                for q in range(4):     # smallest and largest possible dates of index j in this block
                    lo.append(pos + 1 + q); hi.append(pos + 12 - 3 + q); j += 1
                pos += 12
            for q in range(singles):
                lo.append(pos + 1); hi.append(pos + 4); j += 1
                pos += 4
            assert len(lo) == a
            for jj in range(a):
                assert 2 ** lo[jj] >= 3 ** jj, (v, a, jj)
                assert hi[jj] <= 3 * jj + 27, (v, a, jj)
                worst = max(worst, hi[jj] - 3 * jj)
    print(f"envelope (8) holds for v=4,6 and every depth 3..334 (max u_j - 3j = {worst})")
    # the tail sum and the numeric inequalities
    tail = sum(Fraction(3 ** (h - 1), 8 ** h) for h in range(1, 400)) / 2 ** 9
    assert tail < Fraction(1, 2560) and Fraction(1, 2560) - tail < Fraction(1, 10 ** 100)
    assert 3 ** 25 * 2 ** 73 >= 2 ** (3 * 25 + 37) and 3 ** 334 * 2 ** 512 >= 2 ** (3 * 334 + 37)
    for d, G in ((7, Fraction(2 ** 13, 3 ** 8)), (23, Fraction(2 ** 506, 3 ** 319))):
        lower = (1 - Fraction(23, 2560)) * Fraction(2, 3) / G
        assert lower > Fraction(1, 2)
        print(f"d={d}: smaller start >= {float(lower):.5f} Y > Y/2")
    print("tail 1/2560, b >= 3a+36 endpoint checks OK")


# ---------------------------------------------------------------- §1.3 construction
def dlog2_3adic(a, n):
    """The exponent e in [0, 2*3^(n-1)) with 2^e = a (mod 3^n), by lifting one power of 3 at a time."""
    assert a % 3
    e = 0 if a % 3 == 1 else 1
    for j in range(2, n + 1):
        mod, per = 3 ** j, 2 * 3 ** (j - 2)
        while pow(2, e, mod) != a % mod:
            e += per
        e %= 2 * 3 ** (j - 1)
    assert pow(2, e, 3 ** n) == a % 3 ** n
    return e


def construct(d, m, A, word, k, r, rng, exact):
    """Follow the recipe of §1.3 for one branch: fix the clocks (k, s) first, then the dates.
    Returns (dates u_0..u_{k-1}, s). With exact=True, s is the least admissible value beyond the
    bounded date window, so the start can be computed and followed forward; otherwise s is huge
    and everything is checked modulo 3^k m."""
    h3, M = 0, m // d
    while M % 3 == 0:
        M //= 3; h3 += 1
    assert math.gcd(M, 6) == 1
    D = order(2, M) if M > 1 else 1
    vD = 0
    while D % 3 ** (vD + 1) == 0:
        vD += 1
    t_ = 1 + vD
    f = len(word)
    u = [0]
    for v in word:
        u.append(u[-1] + v)
    var_idx = list(range(f + 1, f + M))          # M-1 binary choices after the word
    assert all(k - 1 - j >= t_ for j in var_idx) and k + h3 >= t_ and k >= f + 2
    cur = u[-1]
    var_base = {}
    for j in var_idx:
        cur += 3; var_base[j] = cur              # U or U+1 keeps every gap >= 2
    if var_idx:
        cur += 1                                  # room after the variable dates
    fixed = {}
    for j in range(f + M, k - 1):
        cur += 2 + rng.randrange(3); fixed[j] = cur
    u_km2 = cur + 1
    mod3, per3 = 3 ** (k + h3), 2 * 3 ** (k + h3 - 1)
    joint = per3 * D // math.gcd(per3, D)
    p = order(2, d)
    s_start = (u_km2 + 2 + joint + 1) if exact else 10 ** 40
    s = next(s for s in range(s_start, s_start + p) if (pow(2, s, d) * r - pow(3, k, d) * A) % d == 0)
    big = d * mod3 * M
    Rm = ((pow(2, s, big) * r - pow(3, k, big) * A) % big) // d       # R mod 3^(k+h) M
    assert Rm % 3

    def dates(choice):
        w = dict(enumerate(u))
        for j in var_idx:
            w[j] = var_base[j] + choice.get(j, 0)
        w.update(fixed)
        return w

    def last_exp(w):
        partial = sum(3 ** (k - 1 - j) * pow(2, w[j], mod3) for j in range(k - 1)) % mod3
        return dlog2_3adic((Rm - partial) % mod3, k + h3)              # residue mod per3

    w0 = dates({})
    e0 = last_exp(w0) % D                                              # fixed residue mod D
    # subset sums over the binary choices, last term held fixed mod M
    base = (sum(3 ** (k - 1 - j) * pow(2, w0[j], M) for j in range(k - 1)) + pow(2, e0, M)) % M if M > 1 else 0
    reach = {base: {}}
    for j in var_idx:
        delta = 3 ** (k - 1 - j) * pow(2, var_base[j], M) % M
        nxt = dict(reach)
        for res, ch in reach.items():
            r2 = (res + delta) % M
            if r2 not in nxt:
                c2 = dict(ch); c2[j] = 1; nxt[r2] = c2
        reach = nxt
    assert len(reach) == M                                             # subset sums cover Z/M
    w = dates(reach[Rm % M])
    e = last_exp(w)
    g_ = math.gcd(per3, D)
    assert (e - e0) % g_ == 0, "exponent compatibility fails"           # the claim under test
    mult = ((e0 - e) // g_) * pow(per3 // g_, -1, D // g_) % (D // g_) if D // g_ > 1 else 0
    last = (e + per3 * mult) % joint
    while last < w[k - 2] + 2:
        last += joint
    assert last <= u_km2 + 2 + joint
    w[k - 1] = last
    assert last < s
    return [w[j] for j in range(k)], s


def test_construction():
    rng = random.Random(20270101)
    modular = exact_n = 0
    configs = [(7, 19, 2, False), (7, 1, 2, False), (5, 13, 1, False), (11, 25, 0, False), (1, 19, 2, False),
               (13, 7, 1, False), (23, 5, 3, False), (1, 5, 1, True), (7, 5, 0, True), (5, 1, 1, True), (7, 1, 1, True)]
    for d, M, h3, exact in configs:
        m = d * 3 ** h3 * M
        for _ in range(12 if not exact else 6):
            A = rng.randrange(m)
            while math.gcd(A, d) != 1:
                A = rng.randrange(m)
            word = [rng.choice([1, 2, 3, 4, 6])]
            tgt = A * pow(2, rng.randrange(12), d) * pow(3, rng.randrange(12), d) % d if d > 1 else 0
            r = rng.randrange(10 ** 5, 10 ** 6)
            while r % 2 == 0 or r % 3 == 0 or (d > 1 and r % d != tgt):
                r += 1
            vD = 0
            D = order(2, M) if M > 1 else 1
            while D % 3 ** (vD + 1) == 0:
                vD += 1
            k = len(word) + M + vD + 3 + (0 if exact else rng.randrange(6))
            while not any((pow(2, s_, d) * r - pow(3, k, d) * A) % d == 0 for s_ in range(order(2, d))):
                k += 1
            dts, s = construct(d, m, A, word, k, r, rng, exact)
            c_mod = sum(3 ** (k - 1 - j) * pow(2, dts[j], 3 ** k * m) for j in range(k)) % (3 ** k * m)
            MOD = 3 ** k * m
            assert (pow(2, s, MOD) * r - d * c_mod - pow(3, k, MOD) * A) % MOD == 0   # (4): integral, x = A mod m
            gaps = [b - a for a, b in zip(dts + [s], (dts + [s])[1:])]
            assert min(gaps) >= 1 and gaps[: len(word)] == word
            assert all(g >= 2 for g in gaps[len(word):-1])
            modular += 1
            if exact:
                c = sum(3 ** (k - 1 - j) * 2 ** dts[j] for j in range(k))
                num = 2 ** s * r - d * c
                assert num % 3 ** k == 0
                x = num // 3 ** k
                assert x % m == A % m
                y, seen = x, []
                for _i in range(k):
                    y, v = step(y, d); seen.append(v)
                assert y == r and seen == gaps
                exact_n += 1
    print(f"§1.3 recipe: {modular} branches built with the clocks fixed first; (4) holds modulo 3^k m in every case, "
          f"including M = 19 (order of 2 is 18, divisible by 9) and M = 25; {exact_n} small cases followed forward exactly")


# ---------------------------------------------------------------- brute force for d = 1
def pairs_min_depth(r, Y, d=1, kmax=6):
    """Least first-branch depth k of a valid pair at target r, cap Y (valuations 4 and 6,
    clocks (k,s) and (k+1,s+1), both starts in (Y/2, Y], all odd vertices before r in (r, Y])."""
    # inverse tree from r
    found = {}   # (k, s, v_first) -> exists start in (Y/2, Y]
    stack = [(r, 0, 0)]
    while stack:
        z, k, s = stack.pop()
        if k == kmax:
            continue
        e = 1
        while True:
            num = (z << e) - d
            if num > 3 * Y:
                break
            if num % 3 == 0:
                x = num // 3
                if x > r and x % 2 == 1:
                    kk, ss = k + 1, s + e
                    if Y // 2 < x <= Y and Y < 2 * x:
                        found.setdefault((kk, ss, e), x)
                    stack.append((x, kk, ss))
            e += 1
    best = None
    for (k, s, v), x in found.items():
        if v == 4 and (k + 1, s + 1, 6) in found:
            if best is None or k < best:
                best = k
    return best


def branch_ok(x, r, Y, d, v_first, k, s):
    """Follow x forward: first valuation v_first, exactly k odd steps and s halvings to r,
    every odd vertex before r in (r, Y], start in (Y/2, Y]."""
    if not (Y < 2 * x and x <= Y):
        return False
    y, kk, ss = x, 0, 0
    while kk < k:
        if not (r < y <= Y):
            return False
        y, v = step(y, d)
        if kk == 0 and v != v_first:
            return False
        kk += 1; ss += v
    return y == r and ss == s


def search_branch(r, Y, d, a, s, v_first, window=24):
    """My own search (not the note's recipe): any dates with u_1 = v_first, free internal dates in
    a window, the last date solved 3-adically, then the start verified exactly."""
    mod = 3 ** a
    per = 2 * 3 ** (a - 1)
    free = a - 2                      # dates u_2 .. u_{a-1}; the last is solved
    def rec(prefix):
        if len(prefix) == a:               # every date fixed (a = 2): just test it
            c = sum(3 ** (a - 1 - j) * 2 ** prefix[j] for j in range(a))
            num = 2 ** s * r - d * c
            if num <= 0 or num % mod:
                return None
            x = num // mod
            return x if branch_ok(x, r, Y, d, v_first, a, s) else None
        if len(prefix) == a - 1:
            partial = sum(3 ** (a - 1 - j) * 2 ** prefix[j] for j in range(a - 1))
            need = (2 ** s * r - 3 ** a * 0) % mod          # c = 2^s r / d (mod 3^a) when integral
            need = need * pow(d, -1, mod) % mod if d > 1 else need
            tgt = (need - partial) % mod
            if tgt % 3 == 0:
                return None
            e = dlog2_3adic(tgt, a)
            while e <= prefix[-1]:
                e += per
            if e >= s:
                return None
            u = prefix + [e]
            c = sum(3 ** (a - 1 - j) * 2 ** u[j] for j in range(a))
            num = 2 ** s * r - d * c
            if num % mod:
                return None
            x = num // mod
            return x if branch_ok(x, r, Y, d, v_first, a, s) else None
        lo = prefix[-1] + 1
        for u in range(lo, lo + window):
            got = rec(prefix + [u])
            if got:
                return got
        return None
    return rec([0, v_first]) if a >= 2 else None


def pair_by_search(r, Y, d, amax):
    for a in range(2, amax + 1):
        base = math.log2(Y / r) + a * ALPHA
        for s in range(int(base) - 2, int(base) + 2):
            x1 = search_branch(r, Y, d, a, s, 4)
            if x1 is None:
                continue
            x2 = search_branch(r, Y, d, a + 1, s + 1, 6)
            if x2 is not None:
                return a, x1, x2
    return None


def brute_force_d1():
    rng = random.Random(7)
    # sufficiency at large ratio: my own date search finds a pair at depth <= 5 for every target
    worst, tested = 0, 0
    for _ in range(60):
        r = rng.randrange(10 ** 5, 10 ** 7) | 1
        while r % 3 == 0:
            r += 2
        Y = int(r * 2 ** rng.uniform(60, 80))
        got = pair_by_search(r, Y, 1, 5)
        assert got is not None, (r, Y)
        worst = max(worst, got[0]); tested += 1
    print(f"d=1 sufficiency: {tested} random (r, Y) with Y/r in 2^60..2^80: an independent date search finds a valid pair "
          f"at first depth <= 5 every time (worst {worst})")
    # at moderate ratios the bound can fail (the last date needs room); record it
    small = [pairs_min_depth(r, int(r * 2 ** 15.676), kmax=8) for r in (162755,)]
    print(f"   (at Y/r = 2^15.7, r = 162755 the exhaustive inverse search needs depth {small[0]}: below the onset)")
    # sharpness: phase inside the 3/2 gap of depths 3, 4 and r off the depth-two class mod 9
    pts = sorted(((-k * ALPHA) % 1.0) for k in (3, 4))
    circ = pts + [pts[0] + 1]
    lo, hi = max(((a, b) for a, b in zip(circ, circ[1:])), key=lambda ab: ab[1] - ab[0])
    assert abs((hi - lo) - math.log2(1.5)) < 1e-12
    logT = (lo + math.log2(4 / 3) + hi) / 2
    blocked = 0
    for j in range(14, 19):
        for _ in range(30):
            r = rng.randrange(10 ** 5, 10 ** 6) | 1
            while True:
                Y = int(r * 2 ** (logT + j))
                s_cands = [s for s in range(1, 90) if 0.7 * Y <= 2 ** s * r / 9 <= 1.1 * Y]
                bad = {(19 * pow(2, -s, 9)) % 9 for s in s_cands}
                if r % 3 and (r % 9) not in bad:
                    break
                r += 2
            k = pairs_min_depth(r, Y, kmax=5)
            assert k is None, (r, Y, k)          # no pair with first depth <= 4
            blocked += 1
    print(f"d=1 sharpness: {blocked} (r, Y) built as in §3.3 (Y/r in 2^14..2^19, phase inside the 3/2 gap, "
          "r off the depth-two class mod 9): the exhaustive inverse search finds no pair at first depth <= 4")


# ---------------------------------------------------------------- Theorem 3 end to end at the stated ratios
def branch_dates(d, r, a, b, v):
    """Dates u_0..u_{a-1} with u_0 = 0, u_1 = v and envelope (8), solving c = 2^b r / d (mod 3^a).
    Positions: u_2 in [v+1, v+18]; then blocks of four indices in 12 positions, then singles in 4."""
    mod = 3 ** a
    target = pow(2, b, mod) * r * pow(d, -1, mod) % mod
    groups, pos, rest = [], v + 18, a - 3
    while rest >= 4:
        groups.append((4, pos, 12)); pos += 12; rest -= 4
    while rest:
        groups.append((1, pos, 4)); pos += 4; rest -= 1
    dates = {0: 0, 1: v}
    idx_end = a                      # indices still to fill are < idx_end
    t_, m_ = target, a               # remaining congruence: prefix sum = t_ (mod 3^m_)
    for h, start, L in reversed(groups):
        first = idx_end - h
        found = None
        for w in itertools.combinations(range(1, L + 1), h):
            gs = sum(3 ** (h - 1 - i) * 2 ** (start + w[i]) for i in range(h))
            diff = (t_ - gs) % 3 ** m_
            if diff % 3 ** h == 0 and (diff // 3 ** h) % 3:
                found = (w, diff // 3 ** h); break
        assert found is not None, "block cover failed"
        w, t_ = found
        for i in range(h):
            dates[first + i] = start + w[i]
        m_ -= h; t_ %= 3 ** m_; idx_end = first
    assert idx_end == 3 and m_ == 3
    u2 = next(u for u in range(v + 1, v + 19) if (9 + 3 * 2 ** v + 2 ** u - t_) % 27 == 0)
    dates[2] = u2
    u = [dates[j] for j in range(a)]
    assert all(x < y for x, y in zip(u, u[1:])) and u[-1] < b
    assert all(2 ** u[j] >= 3 ** j and u[j] <= 3 * j + 27 for j in range(a))
    return u


def follow(x, d, n):
    seen, y = [], x
    for _ in range(n):
        y, v_ = step(y, d); seen.append((y, v_))
    return seen


def theorem3_end_to_end():
    rng = random.Random(333)
    total = 0
    for d, rows, ratio_exp, K in ((7, [(1, 3)], 73, 24), (23, [(1, 16), (5, 11)], 512, 333)):
        p, h, g, N, K_, _, _ = sharp(d)
        assert K_ == K
        for A1, A2 in rows:
            assert A2 == 2 * pow(3, -1, d) * A1 % d
            coset = {A1 * pow(2, i, d) * pow(3, j, d) % d for i in range(p) for j in range(2 * d)}
            worst_k = 0
            for trial in range(60):
                r = rng.randrange(1, 10 ** 6)
                while r % 2 == 0 or r % 3 == 0 or r % d not in coset:
                    r += 1
                extra = 0 if trial < 20 else rng.randrange(0, 40)
                Y = (r << (ratio_exp + extra)) + rng.randrange(0, r << (ratio_exp + extra))   # Y/r in [2^e, 2^(e+1))
                # candidate first clocks: depth 3..K with s solving (1) for A1, the greatest W = 2^s r/3^k <= Y
                best = None
                for k in range(3, K + 1):
                    ss = [s for s in range(p) if (pow(3, k, d) * A1 - pow(2, s, d) * r) % d == 0]
                    if not ss:
                        continue
                    s_hi = (Y * 3 ** k // r).bit_length() - 1
                    s = s_hi - ((s_hi - ss[0]) % p)
                    if best is None or (2 ** s) * 3 ** best[0] > (2 ** best[1]) * 3 ** k:
                        best = (k, s)
                k, s = best
                assert 2 ** s * r <= Y * 3 ** k and 4 * 2 ** s * r >= 3 * Y * 3 ** k     # Y >= W >= 3Y/4
                worst_k = max(worst_k, k)
                starts = []
                for (a, b, v, A) in ((k, s, 4, A1), (k + 1, s + 1, 6, A2)):
                    u = branch_dates(d, r, a, b, v)
                    c = sum(3 ** (a - 1 - j) * 2 ** u[j] for j in range(a))
                    num = 2 ** b * r - d * c
                    assert num % 3 ** a == 0
                    x = num // 3 ** a
                    assert x % d == A and Y < 2 * x <= 2 * Y
                    path = follow(x, d, a)
                    assert path[-1][0] == r and path[0][1] == v
                    assert sum(v_ for _, v_ in path) == b
                    assert all(r < z <= Y for z, _ in path[:-1])
                    starts.append(x)
                assert starts[0] != starts[1]
                total += 1
            print(f"  d={d} residues ({A1},{A2}): 60 targets, Y/r from 2^{ratio_exp} up to 2^{ratio_exp + 40}: "
                  f"a valid pair every time, first depth <= {worst_k} <= K = {K}")
    print(f"Theorem 3 upper bound end to end: {total} pairs built and followed forward at the stated cap ratios")


def misc():
    # S_5 fixes 1 and has the cycle 19 -> 31 -> 49 -> 19
    assert step(1, 5)[0] == 1
    assert [step(x, 5)[0] for x in (19, 31, 49)] == [31, 49, 19]
    # H_5 is every unit
    assert {pow(2, a, 5) for a in range(4)} == {1, 2, 3, 4}
    # Consequence for d = 1: a single first valuation v >= 2 has peak factor 1
    assert all(max(1, Fraction(3, 2 ** v)) == 1 for v in range(2, 20))
    # replacement root r = 4u + d: 3r + d = 4(3u + d) and S_d(r) = S_d(u)
    for d in (1, 5, 7, 11, 23):
        for u in range(3, 3000, 6):        # u odd, divisible by 3
            if math.gcd(u, d) != 1:
                continue
            r = 4 * u + d
            assert 3 * r + d == 4 * (3 * u + d) and step(r, d)[0] == step(u, d)[0] and r % 3 == d % 3
    print("misc: S_5 cycles, H_5, peak factors, replacement roots OK")


if __name__ == "__main__":
    example()
    theorem3_table()
    section32()
    test_construction()
    misc()
    brute_force_d1()
    theorem3_end_to_end()
    print("all checks passed")
