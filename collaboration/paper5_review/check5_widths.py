"""Claude's independent check of Paper 5 release candidate, Section 8 (sharp width thresholds).

Written without reusing widths.py. Four parts:

W1  Barrier rows. For dates 2..20000, the increments c_{n+j}-c_n (j=1..4), computed from exact powers,
    take only the five patterns of Section 7, and the tied pattern (0,1,2,2) is the only one with a fair tie.
W2  Residue core. For every untied pattern, count excess 0..3 and h in {3,4}: the minority residues
    (outcome against the strict fair majority) are computed by running T on the residues themselves.
    Checks: at most 3b of 8b; the 3b-sets are exactly those listed; each contains a full class mod 4.
    Then, for EVERY odd step u mod 2^h (not only powers of 3), every start and every odd w < 3*2^h:
    no reversal for w >= 7 (h=3) or w >= 11 (h=4). Complete periods add the fixed positive margin
    2^h - 2|M|, so w < 3*2^h covers all w by induction (w and w - 2^h have the same start).
W3  Actual integers at small dates. For n = 6..14 and h = 3, 4, walk every integer in [L, L + 3P),
    P = 2^(n+h), L a multiple of P above the cutoff, comparing T^t(x) with x directly. Slide an interval
    of w*2^n starts across P placements, maintaining the full-history and two-bit votes. At every untied
    date the full-history gain must be zero for all odd w >= threshold (checked up to w = 33).
    Also checks that labels repeat with period P on this range.
W4  Sharpness witnesses at dates 81 (h=4, w=1..9) and 82 (h=3, w=1..5): rebuild the two histories
    1^k 0^(n-k) and 1^(k-1) 0 1 0^(n-k-1) from scratch and search placements for opposite strict votes,
    walking actual integers.
"""
import sys
from math import ceil

FAIL = []


def check(ok, msg):
    if not ok:
        FAIL.append(msg)
        print("FAIL", msg)


def T(x):
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def c(t):
    """least c with 3^c >= 2^t (exact)"""
    a = 0
    while 3 ** a < 2 ** t:
        a += 1
    return a


# ---------------------------------------------------------------- W1
CT = [0]
p3 = 1
a = 0
for t in range(1, 20010):
    while p3 < 2 ** t:
        p3 *= 3
        a += 1
    CT.append(a)
pats = {}
for n in range(2, 20001):
    inc = tuple(CT[n + j] - CT[n] for j in range(1, 5))
    pats.setdefault(inc, []).append(n)
ROWS = [(1, 2, 2, 3), (1, 1, 2, 3), (1, 1, 2, 2), (0, 1, 2, 2), (0, 1, 1, 2)]
check(set(pats) == set(ROWS), f"W1 patterns {sorted(pats)}")
TIED = (0, 1, 2, 2)


def outcome(y, e, row, h):
    """True if a state with residue y (mod 2^h), count excess e over k, drops within h steps."""
    ones = 0
    for j in range(1, h + 1):
        ones += y % 2
        y = T(y)
        if e + ones < row[j - 1]:
            return True
    return False


def minority(e, row, h):
    P = 2 ** h
    lab = [outcome(y, e, row, h) for y in range(P)]
    d = sum(lab)
    if 2 * d == P:
        return None
    maj = 2 * d > P
    return frozenset(y for y in range(P) if lab[y] != maj)


fair_ties = [(row, e, h) for row in ROWS for e in range(4) for h in (3, 4) if minority(e, row, h) is None]
check(all(r == TIED for r, _, _ in fair_ties) and fair_ties, f"W1 fair ties only in tied row: {fair_ties}")
print("W1 patterns", {p: len(v) for p, v in sorted(pats.items())}, "fair ties at", fair_ties)

# ---------------------------------------------------------------- W2
THRESH = {3: 7, 4: 11}
for h in (3, 4):
    P, b = 2 ** h, 2 ** (h - 3)
    big = set()
    reversing_w = set()
    for row in ROWS:
        if row == TIED:
            continue
        for e in range(4):
            M = minority(e, row, h)
            check(M is not None, f"W2 untied fair tie {row} {e} {h}")
            check(len(M) <= 3 * b, f"W2 size {row} {e} {h} {len(M)}")
            if len(M) == 3 * b:
                big.add(tuple(sorted(M)))
                classes = [cl for cl in range(4) if all(y in M for y in range(cl, P, 4))]
                check(len(classes) == 1 and len(M) - P // 4 == b, f"W2 class structure {sorted(M)}")
            for u in range(1, P, 2):
                for y0 in range(P):
                    mcount = 0
                    for w in range(1, 3 * P):
                        mcount += ((y0 + (w - 1) * u) % P) in M
                        if w % 2 == 1 and 2 * mcount > w:
                            reversing_w.add(w)
    want = {3: {(1, 3, 7)}, 4: {(0, 4, 5, 8, 10, 12), (1, 3, 7, 9, 11, 15)}}[h]
    check(big == want, f"W2 3b-sets h={h}: {sorted(big)}")
    check(reversing_w == set(range(1, THRESH[h], 2)), f"W2 reversing widths h={h}: {sorted(reversing_w)}")
    print(f"W2 h={h}: 3b-sets {sorted(big)}; widths admitting a reversal (any odd step) {sorted(reversing_w)}")
# the sets used in the sharpness construction
check(minority(0, (0, 1, 1, 2), 4) == frozenset({0, 4, 5, 8, 10, 12}), "W2 row5 count k h=4 set")
check(minority(0, (1, 1, 2, 3), 3) == frozenset({1, 3, 7}), "W2 row2 count k h=3 set")
seq4 = [(4 + j) % 16 for j in range(9)]
check(all(2 * sum(s in {0, 4, 5, 8, 10, 12} for s in seq4[:L]) > L for L in (1, 3, 5, 7, 9)), "W2 residue 4 prefixes")
seq3 = [(7 + j) % 8 for j in range(5)]
check(all(2 * sum(s in {1, 3, 7} for s in seq3[:L]) > L for L in (1, 3, 5)), "W2 residue 7 prefixes")


# ---------------------------------------------------------------- W3
def H(s):
    best = 0
    for t in range(1, s + 1):
        ct = c(t)
        best = max(best, (t * 3 ** (ct - 1)) // (3 * (2 ** t - 3 ** (ct - 1))))
    return best


def run_date(n, max_w=33):
    B = 2 ** n
    k = CT[n]
    row = tuple(CT[n + j] - k for j in range(1, 5))
    tied = row == TIED
    res = {}
    for h in (3, 4):
        P = 2 ** (n + h)
        L = P * (H(n + h) // P + 1)
        span = 3 * P
        # label: None if T^t(x) < x for some 1<=t<=n; else (count, last two bits, drop within h)
        lab = []
        for i in range(span):
            x = L + i
            y, cnt, bits, alive = x, 0, [], True
            for t in range(n):
                bits.append(y % 2)
                cnt += y % 2
                y = T(y)
                if y < x:
                    alive = False
                    break
            if not alive:
                lab.append(None)
                continue
            dropped = False
            for t in range(h):
                y = T(y)
                if y < x:
                    dropped = True
                    break
            lab.append((cnt, bits[-2] * 2 + bits[-1], 1 if dropped else -1))
        check(all(lab[i] == lab[i + P] for i in range(2 * P)), f"W3 periodicity n={n} h={h}")
        full_gain_ws, two_gain_ws = set(), set()
        for w in range(1, max_w + 1, 2):
            if w * B > 2 * P:
                break
            V = {}      # history residue r -> vote
            cellsum = {}   # count -> sum of votes
            cellabs = {}   # count -> sum of |votes|
            two = {}    # (count, suffix) -> vote
            def add(i, sgn):
                l = lab[i]
                if l is None:
                    return
                cnt, suf, v = l
                r = i % B
                old = V.get(r, 0)
                new = old + sgn * v
                V[r] = new
                cellsum[cnt] = cellsum.get(cnt, 0) + sgn * v
                cellabs[cnt] = cellabs.get(cnt, 0) - abs(old) + abs(new)
                two[(cnt, suf)] = two.get((cnt, suf), 0) + sgn * v
            for i in range(w * B):
                add(i, 1)
            fg = tg = False
            for x in range(P):
                if x:
                    add(x - 1, -1)
                    add(x - 1 + w * B, 1)
                if any(cellabs[a] != abs(cellsum[a]) for a in cellsum):
                    fg = True
                    cnts = {a for a, _ in two}
                    if any(sum(abs(two.get((a, s), 0)) for s in range(4)) != abs(cellsum[a]) for a in cnts):
                        tg = True
            if fg:
                full_gain_ws.add(w)
            if tg:
                two_gain_ws.add(w)
        res[h] = (sorted(full_gain_ws), sorted(two_gain_ws))
        if not tied:
            check(all(w < THRESH[h] for w in full_gain_ws), f"W3 n={n} h={h} full-history gain at {sorted(full_gain_ws)}")
    return row, tied, res


print("W3 actual integers: date, row, tied, h -> (odd w with a full-history gain somewhere, odd w with a two-bit gain)")
for n in range(6, 15):
    row, tied, res = run_date(n)
    print(f"  n={n:2d} row={row} {'TIED ' if tied else 'untied'} h3={res[3]} h4={res[4]}")
    sys.stdout.flush()


# ---------------------------------------------------------------- W4
def start_of(word):
    """least nonnegative start mod 2^len(word) with this parity word, built bit by bit"""
    r = 0
    for i, bit in enumerate(word):
        y = r
        for _ in range(i):
            y = T(y)
        if y % 2 != bit:
            r += 2 ** i
    return r


def vote(start, word, h, w):
    """sum of labels (+1 drop within h after len(word), -1 survive) over the w representatives in
    [start, start + w*2^n); every representative must follow `word` and stay >= itself."""
    n = len(word)
    B = 2 ** n
    r = start_of(word)
    first = start + ((r - start) % B)
    total = 0
    for j in range(w):
        x = first + j * B
        y = x
        for bit in word:
            if y % 2 != bit or (y := T(y)) < x:
                raise AssertionError("history not followed or not positive")
        d = -1
        for _ in range(h):
            y = T(y)
            if y < x:
                d = 1
                break
        total += d
    return total


for n, h, ws, want_row in ((81, 4, range(1, 10, 2), (0, 1, 1, 2)), (82, 3, range(1, 6, 2), (1, 1, 2, 3))):
    k = c(n)
    row = tuple(c(n + j) - k for j in range(1, 5))
    check(k == 52 and row == want_row, f"W4 date {n}: k={k} row={row}")
    A = [1] * k + [0] * (n - k)
    Bw = [1] * (k - 1) + [0, 1] + [0] * (n - k - 1)
    B = 2 ** n
    P = 2 ** (n + h)
    L = P * (2 ** 12)   # H_{n+h} <= (n+h) 2^(n+h) < 2^12 * P
    check(H(n + h) < L, f"W4 cutoff {n}")
    ra, rb = start_of(A), start_of(Bw)
    for w in ws:
        found = None
        for m in range(2 * 2 ** h):
            for off in sorted({0, ra, ra + 1, rb, rb + 1}):
                x = L + m * B + off
                p, q = vote(x, A, h, w), vote(x, Bw, h, w)
                if p * q < 0:
                    found = (m, off, p, q)
                    break
            if found:
                break
        check(found is not None, f"W4 no opposite votes n={n} h={h} w={w}")
        print(f"W4 n={n} h={h} w={w}: opposite votes {found[2]:+d} / {found[3]:+d} at block {found[0]}, offset {found[1]}")

print("ALL §8 CHECKS PASSED" if not FAIL else f"{len(FAIL)} FAILURES")
