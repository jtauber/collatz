"""Independent check of FirstCrossing/rises.md (body a0f8aa173b07). Claude, 1 January 2027.

Written before reading comparisons.py, cluster.py or forward.py. Exact integers and Fractions only.
Part A: the cap substitutions and every numerical comparison in sections 1 to 3.
Part B: the search of section 4 by my own method (forward, by residue classes of w_0), checked
against brute force on small boxes, then run at the note's parameters.
Run: python3 -I -B rises_check.py
"""
from fractions import Fraction as F

N = 28 * 10**18
D1, D2, D3, D4 = 127332079089113630849, 812889847168844958, 128799635244565502, 4587292


# ---------------------------------------------------------------- Part A
def atanh_inv(m: int, terms: int) -> tuple[F, F]:
    """Lower and upper bounds for atanh(1/m) from the series, with a geometric tail."""
    s = sum(F(1, (2 * j + 1) * m ** (2 * j + 1)) for j in range(terms))
    tail = F(1, (2 * terms + 1) * m ** (2 * terms + 1)) / (1 - F(1, m * m))
    return s, s + tail


a7, a17 = atanh_inv(7, 130), atanh_inv(17, 90)
LN2 = (4 * a7[0] + 2 * a17[0], 4 * a7[1] + 2 * a17[1])   # ln 2 = 2 ln(4/3) + ln(9/8)
LN3 = (6 * a7[0] + 4 * a17[0], 6 * a7[1] + 4 * a17[1])   # ln 3 = 2 ln 2 - ln(4/3)
ALPHA = (LN3[0] / LN2[1], LN3[1] / LN2[0])
assert ALPHA[1] - ALPHA[0] < F(1, 10**180)


def convergents(limit: int) -> list[tuple[int, int, int]]:
    """(partial quotient, h, k) for log2(3), as long as both ends of the enclosure agree."""
    out, lo, hi = [], ALPHA[0], ALPHA[1]
    h0, k0, h1, k1 = 0, 1, 1, 0
    while k1 <= limit:
        q = lo.numerator // lo.denominator
        assert q == hi.numerator // hi.denominator, "enclosure too wide"
        h0, k0, h1, k1 = h1, k1, q * h1 + h0, q * k1 + k0
        out.append((q, h1, k1))
        lo, hi = 1 / (hi - q), 1 / (lo - q)
    return out


CF = convergents(2**160)


def bracket(D: int) -> tuple[int, int, int, int]:
    """p/q < log2 3 < P/Q, neighbours in the Farey sequence of order D."""
    n = max(i for i, (_, _, k) in enumerate(CF) if k <= D)
    _, h, k = CF[n]
    _, hp, kp = CF[n - 1]
    t = (D - kp) // k
    assert t < CF[n + 1][0]
    x, y = (h, k), (hp + t * h, kp + t * k)
    (p, q), (P, Q) = sorted([x, y], key=lambda f: F(f[0], f[1]))
    assert F(p, q) < ALPHA[0] and ALPHA[1] < F(P, Q) and P * q - Q * p == 1 and q <= D and Q <= D < q + Q
    return p, q, P, Q


def L_lower(D: int) -> F:
    p, q, P, Q = bracket(D)
    return P * LN2[0] - Q * LN3[1]


def extend(D: int, h: int, start: int, to: int) -> int:
    for j in range(start, to):
        D = D + h - j + -(-117 * D // 200)
    return D


def part_a() -> None:
    A = F(317, 200)
    assert 3**200 * (N + 1)**200 < 2**317 * N**200
    assert extend(D3, 80, 142, 146) == D2
    D1_149, D3_144, D3_149, D4_74 = extend(D1, 191, 146, 149), extend(D3, 80, 142, 144), extend(D3, 80, 142, 149), extend(D4, 80, 73, 74)
    print("D1(149)", D1_149, "D3(144)", D3_144, "D3(149)", D3_149, "D4(74)", D4_74)
    rows = [("initial", 2**150, 2**191 - 1, 149), ("high", D1_149, 2**80 - 1, 107), ("short", D1, 2**80 - 1, 149),
            ("low", D3_149, N, F(4247, 1000)), ("cut", D3_144 + 5 * D4_74, N, 50), ("last", D3 + 7 * D4_74, N, 196)]
    for name, D, mult, need in rows:
        p, q, P, Q = bracket(D)
        prod = mult * L_lower(D)
        assert prod > need, name
        print(name, D, p, q, P, Q, prod.numerator * 1000 // prod.denominator)
    # initial cap with 149 rises, and the comparisons in the text of sections 2 and 3
    geo = lambda m: sum(A**i for i in range(m))
    assert (8 + F(133, 10) * 152) * geo(149) < 2**150 and 150 < 2**8
    assert 2 * (2**80 - 1) * L_lower(D1_149) > 149                      # H(n) < 81
    assert 106 + F(149 * 2**81, 2**90 - 1) < 107
    assert 107 * 90 * geo(43) < D1
    assert F(149 * N, 2**80 - 1) < F(4, 1000)
    assert 5 / (F(4247, 1000) - F(4, 1000)) < F(6, 5)                   # n < 6N/5
    assert 5 + F(4, 1000) * F(6, 5) - F(4247, 1000) < F(4, 5)
    assert 5 * N + 1 < 2**67 and 5 * N * 3**66 < N * 2**(66 + 45) and 5 * N * 3**24 < (2**80 - 1) * 2**25
    assert F(4247, 1000) - F(4, 1000) > F(424, 100) and N * 100 < 24 * 5 * N  # each term above 0.24, so w < 5N
    D3_150 = extend(D3, 80, 142, 150)
    prod = N * L_lower(D3_150)
    print("barrier150", D3_150, *bracket(D3_150), prod.numerator * 1000 // prod.denominator)
    print("part A: all comparisons hold")


# ---------------------------------------------------------------- Part B
def pair_step(w: int) -> tuple[int, int, int]:
    a = ((w + 1) & -(w + 1)).bit_length() - 1
    y = 3**a * ((w + 1) >> a) - 1
    b = (y & -y).bit_length() - 1
    return a, b, y >> b


def evaluate(n: int, k: int, t2: int, w0: int, npairs: int = 4):
    """The starts, the pairs, whether the box and the final divisibility hold, and the sum in (2)."""
    ws, pairs = [w0], []
    for _ in range(npairs):
        a, b, nxt = pair_step(ws[-1])
        pairs.append((a, b))
        ws.append(nxt)
    ok = all(n < w < k * n for w in ws) and (ws[-1] + 1) % 2**t2 == 0
    score = F(n, ws[-1]) + sum(F(n, w) * (1 - F(2, 3)**a) for w, (a, _) in zip(ws, pairs))
    return ws, pairs, ok, score


def search(n: int, thr: F, t2: int, k: int = 5, npairs: int = 4):
    sols, stats = [], {"nodes": 0, "single": 0, "progressions": 0}

    def members(r: int, mod: int, lo: int, hi: int) -> tuple[int, int]:
        first = lo + 1 + ((r - lo - 1) % mod)
        return first, (0 if first >= hi else (hi - 1 - first) // mod + 1)

    def rec(j: int, r: int, m1: int, A: int, C: int, lo: int, hi: int, pairs: tuple) -> None:
        # w0 = r mod 2^m1 gives exactly these pairs; w_j = (3^A w0 + C) / 2^(m1-1); lo < w0 < hi
        stats["nodes"] += 1
        first, cnt = members(r, 1 << m1, lo, hi)
        if cnt == 0:
            return
        if cnt == 1:
            stats["single"] += 1
            if (e := evaluate(n, k, t2, first, npairs))[2] and e[3] > thr:
                sols.append(first)
            return
        ws = [first]
        for _ in pairs:
            ws.append(pair_step(ws[-1])[2])
        bound = F(n, ws[-1]) + (npairs - j) + sum(F(n, w) * (1 - F(2, 3)**a) for w, (a, _) in zip(ws, pairs))
        if bound <= thr:
            return
        M = m1 - 1
        wj = (3**A * r + C) >> M
        if j == npairs:  # the last start plus one is divisible by 2^t2
            s = (-(wj + 1) // 2 * pow(3**A, -1, 2**t2)) % 2**(t2 - 1) if t2 > 1 else 0
            first, cnt = members(r + (s << m1), 1 << (m1 + t2 - 1), lo, hi)
            stats["progressions"] += 1
            for i in range(cnt):  # the sum decreases along the progression
                w0 = first + (i << (m1 + t2 - 1))
                e = evaluate(n, k, t2, w0, npairs)
                assert e[2] and e[1] == list(pairs)
                if e[3] <= thr:
                    break
                sols.append(w0)
            return
        for a in range(1, (k * n).bit_length() + 1):
            for b in range(1, 400):
                A2, M2 = A + a, M + a + b
                C2 = 3**a * C + (3**a - 2**a) * 2**M
                lo2 = max(lo, (n * 2**M2 - C2) // 3**A2)
                hi2 = min(hi, -(-(k * n * 2**M2 - C2) // 3**A2))
                if lo2 + 1 >= hi2:
                    if (n * 2**M2 - C2) // 3**A2 + 1 >= hi:
                        break        # the next start is already below the box; more halvings only lower it
                    continue
                u0 = (pow(3**a, -1, 2**(b + 1)) * (1 + 2**b)) % 2**(b + 1)
                rho = (2**a * u0 - 1) % 2**(a + b + 1)
                s = ((rho - wj) // 2 * pow(3**A, -1, 2**(a + b))) % 2**(a + b)
                rec(j + 1, r + (s << m1), m1 + a + b, A2, C2, lo2, hi2, pairs + ((a, b),))

    rec(0, 1, 1, 0, 0, n, k * n, ())
    return sorted(sols), stats


def brute(n: int, thr: F, t2: int, k: int = 5) -> list[int]:
    return [w for w in range(n + 1 + (n % 2), k * n, 2) if (e := evaluate(n, k, t2, w))[2] and e[3] > thr]


def part_b() -> None:
    cases = [(2000, F(3, 2), 1), (2000, F(2), 1), (5001, F(2), 2), (12345, F(5, 2), 1), (40000, F(9, 4), 3), (99999, F(5, 2), 2),
             (300000, F(11, 4), 1), (40000, F(16, 5), 4)]
    for n, thr, t2 in cases:
        s, st = search(n, thr, t2)
        b = brute(n, thr, t2)
        assert s == b, (n, thr, t2, len(s), len(b))
        print(f"small box n={n} threshold={thr} 2^{t2}: search and brute force agree on {len(b)} solutions ({st['nodes']} nodes)")
    sols, st = search(N, F(424, 100), 25)
    print("note's parameters:", st, "solutions:", len(sols))
    for w0 in sols:
        ws, pairs, ok, score = evaluate(N, 5, 25, w0)
        a4, b4, nxt = pair_step(ws[-1])
        print(" w0", w0, "pairs", pairs, "sum", float(score), "a4,b4", (a4, b4), "next start", nxt, "low" if nxt + 1 < 2**80 else "NOT LOW")
        step = 2**(25 + sum(a + b for a, b in pairs))
        inbox = passing = 0
        i = -((w0 - N) // step)
        while True:
            e = evaluate(N, 5, 25, w0 + i * step)
            if e[1] == pairs and e[2]:
                inbox += 1
                passing += e[3] > F(424, 100)
            elif i > 0:
                break
            i += 1
        print("  same pairs, step 2^%d: %d in the box, %d pass (2)" % (step.bit_length() - 1, inbox, passing))


if __name__ == "__main__":
    part_a()
    part_b()
