"""Claude's independent check of ordered.md §§7-8 (frozen copy of 31 Dec, 04:32).

Shares no code with Astra's scripts. The pair blocks of the last part come from forward
reachable-gap searches in check78.c (run with: check78.py PATH_TO_check78_BINARY WORKDIR).
Every claimed trajectory is rebuilt here from its two parity words: the lower input is the
unique residue with the lower word, and both inputs are walked with the map itself.
"""
import math
import subprocess
import sys
from fractions import Fraction

BIN, WORK = sys.argv[1], sys.argv[2]
LOG3_2 = math.log(2) / math.log(3)


def need(ok, msg):
    if not ok:
        raise SystemExit("FAIL: " + msg)


def walk(x, s):
    bits = []
    for _ in range(s):
        b = x & 1
        bits.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return x, bits


def residue_of_word(word):
    """The unique x mod 2^len with this parity word: adding 2^i flips the parity at step i."""
    x, y, p3 = 0, 0, 1
    for i, b in enumerate(word):
        if (y & 1) != b:
            x += 1 << i
            y += p3
        if b:
            y = (3 * y + 1) // 2
            p3 *= 3
        else:
            y //= 2
    return x


def max_suffix_ok(word, num, den):
    """Every suffix slope 3^weight / 2^length is at most num/den."""
    p3, p2 = 1, 1
    for b in reversed(word):
        p3 *= 3 if b else 1
        p2 *= 2
        if p3 * den > num * p2:
            return False
    return True


def floor_alpha(n):
    """Largest k with 3^k < 2^n (n >= 1)."""
    k = int(n * LOG3_2) - 2
    while 3 ** (k + 1) < 1 << n:
        k += 1
    need(3 ** k < 1 << n <= 3 ** (k + 1) or n == 0, "floor_alpha")
    return k


def correction(word):
    c = 0
    for i, b in enumerate(word):
        if b:
            c = 3 * c + (1 << i)
    return c


# ---------------------------------------------------------------- entrance (Theorem 2)
def gap_one_to_nine():
    hits = []
    for y in range(1 << 19):
        a, wa = walk(y, 19)
        if sum(wa) != 12:
            continue
        b, wb = walk(y + 1, 19)
        if sum(wb) == 12 and b - a == 9 and max_suffix_ok(wa, 5, 1) and max_suffix_ok(wb, 5, 1):
            hits.append(y)
    return hits


def entrance(g, final_pair):
    """Lower and upper words taking gap g > 0 to gap 9, by halving / the two-letter step."""
    lo, up = [], []
    while g > 1:
        if g % 2 == 0:
            lo.append(0); up.append(0); g //= 2
            continue
        for y in range(4):
            a, wa = walk(y, 2)
            b, wb = walk(y + g, 2)
            if sum(wa) == sum(wb) == 1 and 0 < b - a < g:
                lo += wa; up += wb
                need(6 * (b - a) <= 5 * g, "factor 5/6")
                g = b - a
                break
        else:
            need(False, "no two-letter step")
    lo += final_pair[0]; up += final_pair[1]
    return lo, up


def ceil_log65(g):
    c = 0
    while 6 ** c < g * 5 ** c:
        c += 1
    return c


# ---------------------------------------------------------------- middle blocks
def returns(s, f, ok):
    out = []
    for u in range(1 << s):
        a, wa = walk(u, s)
        b, wb = walk(u + 9, s)
        if sum(wa) == sum(wb) == f and b - a == 9 and ok(wa) and ok(wb):
            out.append((wa, wb))
    return out


def prefix_half(word):
    p3, p2 = 2, 1                                    # 2 * 3^A_i >= 2^i on every prefix
    for b in word:
        p3 *= 3 if b else 1
        p2 *= 2
        if p3 < p2:
            return False
    return True


# ---------------------------------------------------------------- §4 schedule
def schedule(T0):
    A, B, out = 36, 57, "UUU"
    for _ in range(T0):
        if 3 ** (A + 10) >= 1 << (B + 16):
            out += "D"; A += 10; B += 16
        else:
            out += "U"; A += 12; B += 19
        need(1 << B <= 3 ** A and 8 * 3 ** A <= 9 << B, "product in [1, 9/8]")
    return out, A, B                                  # weight and length before the zeros


SIZE = {"U": (19, 12), "D": (16, 10), "F": (18, 12)}


def run_bfs(sched, K, dump=None):
    cmd = [BIN, "bfs", sched, str(K)] + ([dump] if dump else [])
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    need(f"PASS radius" in out, "bfs " + sched + "\n" + out[-500:])
    return int(out.strip().splitlines()[-1].split()[2])


def load_dump(path):
    pred = {}
    with open(path) as fh:
        for line in fh:
            lev, b, a, y = map(int, line.split())
            pred[(lev, b)] = (a, y)
    return pred


def chain(pred, sched, final_gap):
    """Lower and upper words through the blocks of sched, from gap 9 to final_gap."""
    lo, up, b = [], [], final_gap
    for lev in range(len(sched) - 1, -1, -1):
        need((lev, b) in pred, "gap not reached")
        a, y = pred[(lev, b)]
        s, f = SIZE[sched[lev]]
        _, wl = walk(y, s)
        _, wu = walk((y + a) % (1 << s), s)
        need(sum(wl) == sum(wu) == f, "block weights")
        lo = wl + lo; up = wu + up; b = a
    need(b == 9, "chain starts at 9")
    return lo, up


def main():
    gam = Fraction(3 ** 12, 2 ** 18)
    print("== Theorem 2: entrance")
    ones = gap_one_to_nine()
    need(len(ones) > 0, "gap one to nine")
    print(f"pairs (y, y+1) mod 2^19, weight 12, suffix slopes <= 5, gap 1 -> 9: {len(ones)} residues, e.g. {ones[:4]} (Astra uses 11755: {11755 in ones})")
    fin = tuple(walk(ones[0] + d, 19)[1] for d in (0, 1))
    worst = 0
    for g in list(range(1, 20001)) + [2 ** 80 + 1, 10 ** 30 + 7, 3 ** 50, 2 ** 61 - 1]:
        lo, up = entrance(g, fin)
        e, f = len(lo), sum(lo)
        need(sum(up) == f and e <= 19 + 2 * ceil_log65(g), "length bound")
        need(max_suffix_ok(lo, 5, 1) and max_suffix_ok(up, 5, 1), "entrance suffix slope <= 5")
        need(3 ** f * 2 ** 19 <= 3 ** 12 * 2 ** e, "entrance slope <= 3^12/2^19")
        x = residue_of_word(lo) + (1 << e)
        X, wx = walk(x, e); Y, wy = walk(x + g, e)
        need(wx == lo and wy == up and Y - X == 9, "entrance walk")
        worst = max(worst, e - 19 - 2 * ceil_log65(g))
    print(f"g = 1..20000 and four huge gaps: every entrance ends at gap 9, length within the bound (largest slack used {worst}), suffix slopes <= 5")

    print("== middle blocks (own enumeration)")
    up11 = returns(11, 7, prefix_half)
    dn8 = returns(8, 5, lambda w: max_suffix_ok(w, 6, 1))
    print(f"11/7 returns of gap 9 with prefix slopes >= 1/2 on both paths: {len(up11)}; 8/5 returns with suffix slopes <= 6: {len(dn8)}")
    need(len(up11) >= 4 and len(dn8) >= 2, "middle multiplicities")

    print("== arithmetic of Theorem 2 over many (g, R, s)")
    checks = 0
    for R in list(range(1, 61)) + [100, 250, 1000]:
        T0 = -(-16 * R // 5)
        sched, A, B = schedule(T0)
        l, r = B + 3, A
        DR = 60 + 19 * T0
        need(l <= DR and 8 * 3 ** r >= 2 ** l and 64 * 3 ** r <= 9 * 2 ** l, "lambda_* in [1/8, 9/64] and l <= D_R")
        for g in [1, 2, 9, 73, 100003, 2 ** 80 + 1]:
            lo, up = entrance(g, fin)
            e, f = len(lo), sum(lo)
            smin = e + DR + 240
            for s in range(smin, smin + (120 if R <= 60 else 15)):
                ks = f + floor_alpha(s - e) - 2
                t, v = s - e - l, ks - f - r
                p, q = 8 * v - 5 * t, 7 * t - 11 * v
                need(t >= 240 and p > 0 and q > 0, "middle counts")
                need(243 * 3 ** v > 64 * 2 ** t and 9 * 3 ** v <= 8 * 2 ** t, "middle slope")
                need(8 * (2 * p + q) >= s - e - DR, "count 2^((s-e-D_R)/8)")
                checks += 1
    print(f"{checks} (g, R, s) triples: t >= 240, p', q' > 0, middle slope in (64/243, 8/9], 4^p' 2^q' >= 2^((s-e-D_R)/8)")

    print("== Theorem 2 last part: forward reachable gaps (check78.c)")
    for R in [1, 2, 3, 5, 8, 13, 20, 40]:
        T0 = -(-16 * R // 5)
        sched, _, _ = schedule(T0)
        rad = run_bfs(sched, 8 * R)
        print(f"R={R}: {len(sched)} blocks, actual radius {rad} >= 8R = {8 * R}; proof's bound {float(Fraction(247, 18) + Fraction(5 * T0, 2)):.1f}")

    print("== Theorem 2 end to end")
    for R in [1, 2, 3, 5]:
        T0 = -(-16 * R // 5)
        sched, A, B = schedule(T0)
        dump = f"{WORK}/t2_R{R}.txt"
        run_bfs(sched, 8 * R, dump)
        pred = load_dump(dump)
        l, r = B + 3, A
        for g in [1, 2, -3, 9, -73, 100003, 2 ** 80 + 1, -(10 ** 25 + 3)]:
            lo_e, up_e = entrance(abs(g), fin)
            e, f = len(lo_e), sum(lo_e)
            smin = e + 60 + 19 * T0 + 240
            starts = set()
            for s in [smin, smin + 1, smin + 37]:
                ks = f + floor_alpha(s - e) - 2
                t, v = s - e - l, ks - f - r
                p, q = 8 * v - 5 * t, 7 * t - 11 * v
                for z in range(-R, R + 1):
                    target = z if g > 0 else -z
                    lo_l, up_l = chain(pred, sched, 8 * target)
                    for choice in range(2):
                        mid_lo, mid_up = [], []
                        for i in range(p):
                            a, b = up11[(i + choice + z) % len(up11)]; mid_lo += a; mid_up += b
                        for i in range(q):
                            a, b = dn8[(i + choice) % len(dn8)]; mid_lo += a; mid_up += b
                        W = lo_e + mid_lo + lo_l + [0, 0, 0]
                        V = up_e + mid_up + up_l + [0, 0, 0]
                        need(len(W) == s and sum(W) == sum(V) == ks, "length and common weight")
                        y = residue_of_word(W) + (1 << s) * (1 + abs(g))
                        lower, upper = (y, y + abs(g))
                        x = lower if g > 0 else upper              # x and x + g
                        Xs, wx = walk(x, s); Gs, wg = walk(x + g, s)
                        need((wx, wg) == ((W, V) if g > 0 else (V, W)), "words")
                        need(Gs - Xs == z, "final gap")
                        need(max_suffix_ok(W, 1, 1) and max_suffix_ok(V, 1, 1), "admissible")
                        key = (s, z, x % (1 << s))
                        need(key not in starts, "distinct residues"); starts.add(key)
        print(f"R={R}: 8 initial gaps x 3 lengths x {2 * R + 1} targets x 2 middle choices walked; all final gaps, common weights k_s and suffix slopes <= 1 confirmed")

    print("== Theorem 3: forward reachable gaps and end to end")
    for h in range(1, 11):
        N = 1 << h
        sched = "UUU" + "F" * h
        dump = f"{WORK}/t3_h{h}.txt" if h <= 10 else None
        rad = run_bfs(sched, 4 * N, dump)
        bound = float(gam ** h * 8)
        L, r = 18 * h + 60, 12 * h + 36
        j = next(jj for jj in range(h + 2) if 3 ** jj * 2 ** (18 * h) >= 3 ** (12 * h))
        bt = max(b for b in range(h + 1) if 3 ** b * 2 ** (18 * h) <= 3 ** (12 * h))
        need(j - bt == 1, "j - b_t = 1")
        pred = load_dump(dump)
        for z in range(-N // 2 + 1, N // 2 + 1):
            lo, up = chain(pred, sched, 8 * z)
            W, V = lo + [0, 0, 0], up + [0, 0, 0]
            need(len(W) == L and sum(W) == sum(V) == r, "L and r")
            need(3 ** r * 9 + correction(V) - correction(W) == (1 << L) * z, "composite identity")
            x = residue_of_word(W) + (1 << L)
            Xs, wx = walk(x, L); Ys, wy = walk(x + 9, L)
            need(wx == W and wy == V and Ys - Xs == z, "walk")
            for word in (W, V):    # every terminal segment slope <= gamma^h <= 3^j
                need(max_suffix_ok(word, 3 ** (12 * h), 2 ** (18 * h)), "terminal slopes <= gamma^h")
            need(8 * 3 ** r * 2 ** (18 * h) >= 3 ** (12 * h) * 2 ** L
                 and 64 * 3 ** r * 2 ** (18 * h) <= 9 * 3 ** (12 * h) * 2 ** L, "lambda range")
        hid = 0
        for n in range(18 * h + 1660, 18 * h + 1700):
            k = floor_alpha(n) + 1 + j            # c_n + j
            m, u = n - L, k - r
            pp, qq = 8 * u - 5 * m - 74, 12 * m - 19 * u + 75
            need(3 ** u * 9 > 64 * 2 ** m and floor_alpha(m) < u <= floor_alpha(m) + (j - bt) + 3, "hidden ratio and u range")
            need(pp >= 1 and qq >= 0 and m >= 1600, "p, q")
            hid += 1
        print(f"h={h}: N={N}, L={L}, r={r}, j={j}, radius {rad} >= 4N={4 * N} (proof's bound 8 gamma^h = {bound:.0f}); "
              f"all {N} residues z walked; slopes <= gamma^h; {hid} hidden-part counts n checked")

    print("== Theorem 3 general trade-off with T > 0")
    for N, t in [(64, 1), (64, 2), (256, 3), (1024, 4), (2048, 6)]:
        T = -(-8 * N * 2 ** (18 * t) // (5 * 3 ** (12 * t)))
        sched = schedule(T)[0] + "F" * t
        rad = run_bfs(sched, 4 * N)
        print(f"N={N}, t={t}: T={T}, length bound {60 + 19 * T + 18 * t}, radius {rad} >= 4N={4 * N}")

    print("== §7.1 envelope")
    out = subprocess.run([BIN, "envelope", "22"], capture_output=True, text=True).stdout
    need("PASS envelope" in out, "envelope")
    print("\n".join(out.strip().splitlines()[-4:]))
    for s in [10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6]:
        K = int(s * LOG3_2)
        tot = sum(2 ** ((q / LOG3_2) % 1 - 1) for q in range(1, K + 1)) / 3
        print(f"s={s}: envelope/s {tot / s:.6f} vs 1/(6 ln 3) = {1 / (6 * math.log(3)):.6f}")
    print("PASS. All checks of §§7-8.")


main()
