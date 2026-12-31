"""Claude's independent check of Astra's universal two-bit claim (first-drop/paper5/universal.py, 31 Dec 2026):
"for every tie n >= 110000, every odd w, h = 3, 4: at least 32 * 16^p wins per period, p >= 283".
Logic written afresh. Data: U from fourteen.hex; the 16 returns and nine endings via my own loaders
(they equal blocks.txt, which is compared, not used).

  V1  isolation: of U+j, -32 <= j <= 1540, exactly the 14 offsets survive through H (step by step);
  V2  every one of the 16 returns, at every offset of J, is positive right after the prefix:
      3^(F + A_l) >= 2^(H + l), l = 1..187 (so every slot, the first included, may be any of the 16);
  V3  forward bridge after the prefix and 283 copies; the §4 endings and post-bridge suffix bound (my E1/E2);
  V4  onset: at EVERY tie 60231 <= n <= NMAX, p and q of the shifted construction; the last tie with p < 283
      or q < 8; and an exact-rational proof that p >= 283 and q >= 8 at every tie n >= 110000, by my own
      derivation (k = (n + theta)/gamma, 1 < theta < 3 - gamma, rational bounds on gamma);
  V5  stage sizes for the window [-32, 1540]: 33, gaps, 33; dropping stage 13 every stage has >= 32;
      forced-win certificates WITHOUT stage 13 for the 14 marks (Y - 21 permuted by pi^q, q = 0, 1, 2)
      at sigma = 1, 3, 5, 7; ties have labels (+,-,+,-,+,+,-,-) for h = 3 and no new drop at h = 4;
  V6  end to end at real ties n >= 110000: the first tie in each shifted class r where k is odd and all four
      populations are even (open before), plus the first ties of each (phase, k parity); EVERY slot drawn at
      random from the 16 returns; all 14 starts positive through m with weight k-1; my certificate on the
      ACTUAL marks (stage 13 dropped) for w = 1, 3, 5, 7; and two sequences differing only in the FIRST slot
      give starts equal mod 2^H, different mod 2^m.
Usage: python3 -B check5_universal.py [NMAX]
"""
import random
import sys
import time
from fractions import Fraction
from pathlib import Path

from check5_census import parity_rows
from check5_endings import e1, e2
from check5_fourteen import F, H, OFFS, R, U, survive, thresholds, ties
from p5data import END, P5, TWO, c8
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "paper4_review" / "pair"))
from check_pair_signs import certificate  # noqa: E402

J8, Y8 = c8.J, (0, 3, 11, 54, 57, 24, 21, 14)
STAGES = [s for s in range(15) if s != 13]
OUT = {u: c8.run(u, 187)[0] for u in TWO}


def v1():
    cb = thresholds(H)
    live = [j for j in range(-32, 1541) if survive(U + j, H, cb) is not None]
    assert tuple(live) == OFFS, live
    print(f"V1 ok: of U+j, -32 <= j <= 1540 ({1573} starts), exactly the 14 offsets survive through H")


def positive_after(bits, t0, a0):
    p, q = 3 ** a0, 1 << t0
    for b in bits:
        p *= 3 if b else 1
        q <<= 1
        if p < q:
            return False
    return True


def v2_v3():
    blocks = [int(x) for x in (P5 / "blocks.txt").read_text().split()]
    assert tuple(blocks[:16]) == TWO
    assert [tuple(blocks[16 + 3 * r:19 + 3 * r]) for r in range(9)] == [tuple(END[r]) for r in range(9)]
    for u in TWO:
        for j in J8:
            _, w = c8.run(u + j, 187)
            assert positive_after(w, H, F), ("barrier after prefix", u, j)
    C0 = Fraction(196675, 1053)
    for a in range(8):
        _, w = c8.run(C0 + J8[a], 64)
        assert positive_after(w, H + 283 * 187, F + 283 * 118), ("bridge", a)
    print("V2 ok: blocks.txt equals the 16 returns and nine endings already checked; all 16 returns positive at all"
          " eight offsets straight after the prefix (3^(F+A_l) >= 2^(H+l))")
    print("V3 ok: forward bridge positive after the prefix and 283 copies")
    e1()
    e2(40)


def shifted(n, k):
    m, i = n - 2, k - 2
    r = (118 * (m - H) - 187 * (i + 4 - F)) % 9
    t, f, V = END[r]
    A, C = m - H - t, i + 4 - F - f
    p, q = (8 * C - 5 * A) // 9, (118 * A - 187 * C) // 9
    assert 9 * p == 8 * C - 5 * A and 9 * q == 118 * A - 187 * C and 187 * p + 8 * q == A
    assert 9 * p == 8 * k - 5 * n - 2628 - (8 * f - 5 * t) and 9 * q == 118 * n - 187 * k - 1368 - (118 * t - 187 * f)
    return r, p, q, V


def v4(nmax):
    T = ties(60231, nmax)
    bad = [(n, p, q) for n, k in T for _, p, q, _ in [shifted(n, k)] if p < 283 or q < 8]
    last = bad[-1]
    after = [n for n, _ in T if n >= 110000]
    assert last[0] < 110000
    # Exact proof for all n >= 110000. g_lo < gamma < g_hi with g_lo = 126797/80000, g_hi = 1539/971.
    g_lo, g_hi = Fraction(126797, 80000), Fraction(1539, 971)
    assert 3 ** 80000 > 1 << 126797 and 3 ** 971 < 1 << 1539
    em = max(8 * f - 5 * t for t, f, _ in END.values())          # 50
    dm = max(118 * t - 187 * f for t, f, _ in END.values())      # 79
    # 9p = 8k - 5n - 2628 - (8f-5t), k = (n + theta)/gamma, theta > 1:
    #   8k - 5n = n (8 - 5 gamma)/gamma + 8 theta/gamma > n (8 - 5 g_hi)/g_hi + 8/g_hi   (8 - 5 gamma > 0)
    n0 = 110000
    p_lo = n0 * (8 - 5 * g_hi) / g_hi + 8 / g_hi - 2628 - em
    assert p_lo > 9 * 282, float(p_lo)
    # 9q = 118n - 187k - 1368 - D = (n (118 gamma - 187) - 187 theta)/gamma - 1368 - D, theta < 3 - gamma:
    #   > (n (118 g_lo - 187) - 187 (3 - g_lo))/g_hi - 1368 - D          (numerator positive at n0)
    num = n0 * (118 * g_lo - 187) - 187 * (3 - g_lo)
    assert num > 0
    q_lo = num / g_hi - 1368 - dm
    assert q_lo > 9 * 7, float(q_lo)
    print(f"V4 ok: {len(T)} ties in [60231, {nmax}]; last tie with p < 283 or q < 8 is n={last[0]} (p={last[1]}, q={last[2]});"
          f" all {len(after)} ties in [110000, {nmax}] have p >= 283, q >= 8; for every n >= 110000:"
          f" 9p > {float(p_lo):.1f} > 9*282 and 9q > {float(q_lo):.1f} > 9*7 (both increase with n)")


def labels_ok():
    """theta = gamma k - n ranges over the OPEN interval (1, 3 - gamma). The start first drops at step n+j iff
    theta + gamma a_j < j (a_j = ones among its first j future bits). For each (j, a_j) the label must not
    depend on theta: either inf (theta + gamma a) = 1 + gamma a >= j, or sup = 3 + gamma (a - 1) <= j.
    Endpoints with no gamma term (a = 0, resp. a = 1) are compared exactly; otherwise gamma is irrational and
    rational bounds g_lo < gamma < g_hi decide strictly. (Astra caught the exact endpoints in my first draft.)"""
    g_lo, g_hi = Fraction(126797, 80000), Fraction(1539, 971)

    def at_least(c0, cg, j):        # c0 + cg gamma >= j, certainly
        if cg == 0:
            return c0 >= j
        return c0 + cg * (g_lo if cg > 0 else g_hi) > j

    def at_most(c0, cg, j):         # c0 + cg gamma <= j, certainly
        if cg == 0:
            return c0 <= j
        return c0 + cg * (g_hi if cg > 0 else g_lo) < j

    lab = []
    for x in range(8):
        bits, y = [], x
        for _ in range(4):
            bits.append(y & 1)
            y = (3 * y + 1) >> 1 if y & 1 else y >> 1
        first = None
        for j in range(1, 5):
            a = sum(bits[:j])
            never, always = at_least(1, a, j), at_most(3, a - 1, j)
            assert never != always, (x, j, a)
            if always:
                first = j
                break
        assert first != 4
        lab.append(1 if first is not None else -1)
    assert lab == [1, -1, 1, -1, 1, 1, -1, -1]
    return lab


def v5():
    sizes = [33] + [b - a for a, b in zip(OFFS, OFFS[1:])] + [33]
    assert [i for i, s in enumerate(sizes) if s < 32] == [13]
    labels_ok()
    res = tuple((y - 21) % 32 for y in Y8)
    out = []
    for q in range(3):
        marks = tuple(res[c8.pi_pow(a, q)] for a in R)
        for sigma in (1, 3, 5, 7):
            cert = certificate(marks, sigma, stages=STAGES)
            assert cert is not None, (q, sigma)
            out.append((q, sigma, cert[:2]))
    print(f"V5 ok: stage sizes {sizes}; dropping stage 13 every stage has >= 32 placements; labels (+,-,+,-,+,+,-,-)"
          f" at every tie for h = 3 and no first drop at step n+4; certificates without stage 13: {out}")


def start(n, k, seq):
    m = n - 2
    r, p, q, V = shifted(n, k)
    N8 = 1 << (m - H + 5)
    inv = lambda v: pow(v, -1, N8)
    X8 = (196675 * inv(1053) + pow(2, 8 * q, N8) * inv(pow(3, 5 * q - 3, N8)) * (V - 203 * inv(13))) % N8
    step = ((1 << 187) * inv(3 ** 118)) % N8
    assert len(seq) == p
    for u in reversed(seq):
        X8 = (u + step * (X8 - OUT[u])) % N8
    z = (inv(3 ** F) * (X8 - (BASE - 84))) % N8
    return U + (z << H), r, p, q


def v6(rng, extra_per=1):
    T = ties(110000, 125000)
    rows = parity_rows(125000 - 2, keep={n - 2 for n, _ in T})
    picks = {}
    for n, k in T:
        m = n - 2
        Nb = lambda w: (rows[m] >> w) & 1
        r = shifted(n, k)[0]
        if k % 2 and not (Nb(k) or Nb(k - 1) or Nb(k - 2)):
            picks.setdefault(("open", r), (n, k))
        key = ("phase", 3 ** (k - 2) < 1 << m, k % 2)
        picks.setdefault(key, (n, k))
    assert sum(1 for key in picks if key[0] == "open") == 9
    first_pair = True
    for key, (n, k) in sorted(picks.items(), key=lambda kv: kv[1]):
        t0 = time.time()
        m = n - 2
        p = shifted(n, k)[1]
        seq = [rng.choice(TWO) for _ in range(p)]
        X, r, p, q = start(n, k, seq)
        cb = thresholds(m)
        marks = []
        for j in OFFS:
            res = fast_survive(X + j, m, cb)
            assert res is not None and res[1] == k - 1, ("full word", n, j)
            marks.append(res[0] % 32)
        certs = []
        for w in (1, 3, 5, 7):
            sigma = (pow(3, k, 8) * w) % 8
            assert certificate(tuple(marks), sigma, stages=STAGES) is not None, (n, w)
            certs.append(sigma)
        note = ""
        if first_pair:
            seq2 = [next(u for u in TWO if u != seq[0])] + seq[1:]
            X2 = start(n, k, seq2)[0]
            for j in OFFS:
                res = fast_survive(X2 + j, m, cb)
                assert res is not None and res[1] == k - 1
            d = X2 - X
            v = (d & -d).bit_length() - 1
            assert X2 % (1 << H) == X % (1 << H) and H <= v < H + 187 < m
            note = f"; a sequence differing only in slot 1 is valid too, starts differ first at bit {v} (in [H, H+187))"
            first_pair = False
        print(f"V6 ok: {key[0]} {key[1:]} n={n} k={k} r={r} p={p} q={q}: random returns in all {p} slots"
              f" ({len(set(seq))} of 16 used); 14 starts positive through m, weight k-1, marks {marks};"
              f" certificate without stage 13 at sigma {certs}{note} ({time.time() - t0:.0f} s)", flush=True)


def fast_survive(x, steps, cb, chunk=512):
    """Same result as survive(): the next s parities of x depend only on x mod 2^s, and with a of them odd,
    T^s(high 2^s + low) = 3^a high + T^s(low). Every step's positivity test is still made."""
    A, t = 0, 0
    while t < steps:
        s = min(chunk, steps - t)
        high, low, a0 = x >> s, x & ((1 << s) - 1), A
        for _ in range(s):
            t += 1
            if low & 1:
                A += 1
                low = (3 * low + 1) >> 1
            else:
                low >>= 1
            if A < cb[t]:
                return None
        x = low + high * 3 ** (A - a0)
    return x, A


def validate_fast(rng):
    cb = thresholds(3000)
    for _ in range(300):
        x = rng.randrange(1, 1 << 4000)
        steps = rng.randint(1, 3000)
        assert fast_survive(x, steps, cb, rng.choice((7, 64, 512))) == survive(x, steps, cb)
    cbH = thresholds(H)
    for j in OFFS[:3] + (1, 2, 101):
        assert fast_survive(U + j, H, cbH) == survive(U + j, H, cbH)
    print("fast walker ok: equals the step-by-step walker on 300 random inputs and on six prefix starts")


BASE = None

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 600000
    cb = thresholds(H)
    BASE = survive(U, H, cb)[0]
    v1()
    v2_v3()
    v4(nmax)
    v5()
    validate_fast(random.Random(3))
    v6(random.Random(31))
    print("ALL UNIVERSAL CHECKS PASSED")
