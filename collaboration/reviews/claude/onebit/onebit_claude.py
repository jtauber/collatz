"""Claude's independent checks of onebit.md (copy SHA-256 ac7f9936b506836a...).

Shares no code with check.py, mask.py or split.cpp.  Written from the note's definitions.
Run from this folder:  python3 -B onebit_claude.py  (needs clang; about two minutes).
It reads the note's transcripts (split.txt, alternate.txt, check.txt) only to compare with them,
and reads bins_claude_output.txt, written by run_bins.sh, for the large dates.

  1. barrier, tied dates, tie identities, the date-2 tie;
  2. populations P_{n-1,k}, P_{n-1,k-1} at every tie through 70, their parities, the 2^59 bound;
  3. labels from walking residues mod 8;
  4. actual integers (bf_claude.c) at n = 5..24: every endpoint, all odd widths mod 8, the
     transport identity (1), the perturbed theorem of §3, transcript rows and neighbourhoods;
  5. histograms (bins_claude.cpp) at every tie 5..70 against split.txt and alternate.txt;
     votes and wins recomputed from them on the half-block grid; equality with actual integers
     at n <= 24 for all 16 grid placements and all four widths;
  6. neighbourhood radii recomputed from U_r and the votes;
  7. §3.1: odd populations at f_i - 1, and the quantitative range for small record denominators;
  8. the scale constants in §4.
"""
import math
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTE = HERE.parents[2] / "first-drop" / "onebit"
OUT = []


def say(*a):
    line = " ".join(str(x) for x in a)
    OUT.append(line)
    print(line, flush=True)


def need(cond, msg):
    if not cond:
        raise SystemExit("FAIL: " + msg)


# ---------- 1. barrier and ties ----------
def barrier(j):
    """c_j = ceil(alpha j): least a with 3^a >= 2^j (equality only at j = 0)"""
    a = 0
    while 3 ** a < 2 ** j:
        a += 1
    return a


C = [barrier(j) for j in range(3100)]


def tied(n):
    k = C[n]
    return 2 ** (n + 1) < 3 ** k and 3 ** (k + 1) < 2 ** (n + 3)


ties = [n for n in range(1, 3001) if tied(n)]
ties70 = [n for n in ties if n <= 70]
say("1. ties through 70:", ties70)
need(ties70 == [2, 5, 10, 13, 18, 21, 24, 29, 32, 37, 40, 43, 48, 51, 56, 59, 62, 67, 70], "tie list")
need(len([n for n in ties70 if n >= 5]) == 18, "18 dates")
for n in ties:
    k = C[n]
    need(C[n - 1] == k - 1, "c_{n-1} = k-1")
    need(k <= n - 1 or n == 2, "k <= n-1")
    # theta = k log2 3 - n in (1, 3 - log2 3) is the same condition
    th = k * math.log2(3) - n
    need(1 < th < 3 - math.log2(3), "theta form")
say("   c_{n-1} = k-1 and the theta form hold at all", len(ties), "ties up to 3000")
# date 2: only the word 11 is positive with A_2 = 2
pos2 = [w for w in [(a, b) for a in (0, 1) for b in (0, 1)] if w[0] >= C[1] and sum(w) >= C[2]]
need(pos2 == [(1, 1)], "date-2 tie")
say("   date 2: the single positive word is 11, so only one last-bit cell is populated")

# ---------- 2. populations ----------
NMAX = 72
P = [[0] * (NMAX + 2) for _ in range(NMAX + 1)]
P[0][0] = 1
for i in range(1, NMAX + 1):
    for a in range(C[i], i + 1):
        P[i][a] = P[i - 1][a] + (P[i - 1][a - 1] if a >= 1 else 0)
need(max(max(row) for row in P[:71]) < 2 ** 59, "2^59 bound")
date_rows = {}
for line in (NOTE / "split.txt").read_text().splitlines():
    f = line.split()
    if f[0] == "date":
        date_rows[int(f[1])] = list(map(int, f[2:]))
say("2. populations per block (last bit 0, last bit 1) and parities:")
for n in ties70[1:]:
    k = C[n]
    p0, p1 = P[n - 1][k], P[n - 1][k - 1]
    need(date_rows[n][0] == k and date_rows[n][3:] == [p0, p1], "transcript populations")
    par = "both odd" if p0 % 2 and p1 % 2 else ("both even" if not (p0 % 2 or p1 % 2) else "one odd")
    say(f"   n={n} k={k} P0={p0} P1={p1} ({par})")
need(P[69][45] + P[69][44] == 315356241137505268 and P[69][45] % 2 == 0 and P[69][44] % 2 == 0, "date-70 sum")
say("   date 70: sum 315,356,241,137,505,268, both even; every forward count through 70 is below 2^59")

# ---------- 3. labels ----------
def walk_mod8(y):
    ones = 0
    for _ in range(3):
        b = y & 1
        ones += b
        y = (3 * y + 1) // 2 if b else y // 2
    return ones


LAB = [1 if walk_mod8(y) < 2 else -1 for y in range(8)]
need(LAB == [1, -1, 1, -1, 1, 1, -1, -1], "label table")
say("3. labels from the next three parities of y mod 8:", LAB)


# ---------- 4. actual integers ----------
def rows(name, kind):
    out = []
    for line in (NOTE / name).read_text().splitlines():
        f = line.split()
        if f[0] == kind:
            out.append(list(map(int, f[1:])))
    return out


win_rows = rows("split.txt", "win")
block_rows = rows("check.txt", "block")
work = Path(tempfile.mkdtemp())
subprocess.run(["clang", "-O2", str(HERE / "bf_claude.c"), "-o", str(work / "bf")], check=True)
bf_votes = {}
bf_text = []
say("4. actual integers (bf_claude.c, starts 2^60 + r):")
for n in [5, 10, 13, 18, 21, 24]:
    B = 2 ** n
    q = []
    for r in win_rows:
        if r[0] == n:
            q.append(f"win {r[1]} {r[2]} {r[3]} {r[4]}")
    for r in block_rows:
        if r[0] == n:
            q.append(f"block {r[1]} {r[2]} {r[3]} {r[4]} {r[5]}")
    for w in (1, 3, 5, 7):
        for c in range(16):
            q.append(f"vote {w} {c * B // 2}")
    res = subprocess.run(["nice", "-n", "10", str(work / "bf"), str(n)], input="\n".join(q) + "\n",
                         capture_output=True, text=True)
    need(res.returncode == 0 and res.stdout.strip().endswith(f"PASS n={n}"), f"bf {n}: {res.stderr}")
    bf_text.append(res.stdout)
    for line in res.stdout.splitlines():
        f = line.split()
        if f[0] == "vote":
            bf_votes[n, int(f[1][2:]), int(f[2][2:])] = (int(f[3]), int(f[4]))
        elif not line.startswith("vote"):
            say("   " + line)
(HERE / "bf_claude_output.txt").write_text("".join(bf_text))
shutil.rmtree(work)

# ---------- 5. histograms ----------
hist = {}
timing = []
for line in (HERE / "bins_claude_output.txt").read_text().splitlines():
    f = line.split()
    if f[0] == "hist":
        n, k, method, m = int(f[1]), int(f[2]), f[3], int(f[4])
        h = list(map(int, f[5:]))
        hist.setdefault(n, {})[method] = (m, h[:16], h[16:])
    elif f[0] == "time":
        timing.append(line)
say("5. histograms of the top four source bits (bins_claude.cpp):")
for n in ties70[1:]:
    need("mitm" in hist[n], f"missing {n}")
    m, h0, h1 = hist[n]["mitm"]
    k = C[n]
    need(m != date_rows[n][1], "my cut must differ from split.cpp's fixed cut")
    if "dfs" in hist[n]:
        need(hist[n]["dfs"][1:] == (h0, h1), f"dfs and mitm differ at {n}")
    need(sum(h0) == P[n - 1][k] and sum(h1) == P[n - 1][k - 1], "histogram totals")
for name in ("split.txt", "alternate.txt"):
    cnt = 0
    for r in rows(name, "bins"):
        n, k, cut, d, sh = r[:5]
        v = r[5:]
        _, h0, h1 = hist[n]["mitm"]
        need(d in (0, 1), "grid depth")
        c = sh << (1 - d)                       # placement in units of B/2
        mine = []
        for h in (h0, h1):
            bins = [0] * 8
            for t in range(16):
                bins[((t - c) % 16) // 2] += h[t]
            mine += bins
        need(mine == v, f"{name} bins row {n} {d} {sh}")
        cnt += 1
    say(f"   all {cnt} bins rows of {name} reproduced exactly")
say("   dfs (all words) = mitm at every date through 43; cuts differ from split.cpp's at every date")


def votes(n, w, c):
    """the two votes at left endpoint c*B/2 for width wB, from my histograms"""
    k = C[n]
    g = pow(3, k, 8)
    _, h0, h1 = hist[n]["mitm"]
    out = []
    for h in (h0, h1):
        tot = 0
        for t in range(16):
            q = ((t - c) % 16) // 2              # block of the zero-state source
            tot += h[t] * sum(LAB[(g * (i - q)) % 8] for i in range(w))
        out.append(tot)
    return tuple(out)


# compare with actual integers on the grid
cmp = 0
for (n, w, x), v in bf_votes.items():
    c = x // (2 ** n // 2)
    need(votes(n, w, c) == v, f"grid vote {n} {w} {x}")
    cmp += 1
say(f"   grid votes from histograms equal actual-integer votes at all {cmp} (date, width, endpoint) cases, n <= 24")
# transcript win rows
for n, w, x, a, b in win_rows:
    B = 2 ** n
    need(x % (B // 2) == 0, "grid")
    c = (x // (B // 2)) % 16
    need(votes(n, w, c) == (a, b) and a * b < 0, f"win row {n} {w}")
    # complement
    need(votes(n, 8 - w, (c + 2 * w) % 16) == (-a, -b), "complement")
say(f"   all {len(win_rows)} win rows of split.txt reproduced; complements negate both votes")
say("   winning placements on the half-block grid (of 16) for w = 1, 3, 5, 7, and the first win for w = 1, 3:")
for n in ties70[1:]:
    counts = []
    first = []
    for w in (1, 3, 5, 7):
        ws = [c for c in range(16) if votes(n, w, c)[0] * votes(n, w, c)[1] < 0]
        need(ws, f"no grid win at {n} {w}")
        counts.append(len(ws))
        if w in (1, 3):
            c = ws[0]
            first.append(f"x={c}/2 B: {votes(n, w, c)}")
    say(f"   n={n}: {counts}; " + "; ".join(first))
say("   every tied date 5..70 has a win for each of w = 1, 3, 5, 7 on this grid")

# ---------- 6. neighbourhoods ----------
say("6. neighbourhood radii from U_r and the votes:")
for n0, w, length, x, a, b in block_rows:
    n = n0
    k = C[n]
    B = 2 ** n
    U = []
    for r in range(n + 1):
        lo, hi = max(C[r], k - n + r), min(k, r)
        U.append(sum(P[r][a2] for a2 in range(lo, hi + 1)) if r <= NMAX else None)
    c = (x // (B // 2)) % 16
    need(x % 4 == 0 and votes(n, w, c) == (a, b) and a * b < 0, "block centre")
    v = min(abs(a), abs(b))
    budget = (v - 1) // 2
    R = 0
    for r in range(n, -1, -1):
        qn, budget = divmod(budget, U[r])
        R += qn << r
    need(2 * R + 4 == length, f"block length {n} {w}")
    if n in (67, 70):
        say(f"   n={n} w={w} centre {x // B}B: radius {R:,}, block {length:,}")
need(min(r[2] for r in block_rows if r[0] == 70) == 9512948420, "date-70 minimum")
say("   all", len(block_rows), "block lengths of check.txt recomputed; at 70 the smaller is 9,512,948,420")
# the U_r tail bound used for Omega(v^(1/H2(alpha)))
alpha = math.log(2) / math.log(3)
H2 = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p)
for n in ties70[1:]:
    k = C[n]
    for r in range(n + 1):
        Ur = sum(P[r][a2] for a2 in range(max(C[r], k - n + r), min(k, r) + 1))
        need(Ur <= 2 ** (r * H2(alpha)) + 1e-9, "U_r <= 2^(r H2(alpha))")
say("   U_r <= 2^(r H2(alpha)) at every r <= n for every tie through 70")

# ---------- 7. section 3.1 ----------
say("7. section 3.1:")
beta = math.log2(3) - 1
eta = 3 - 5 * beta
IMAX = 20000
# exact d_i = floor(beta i), x_i < eta test, and barrier, by integer comparisons
d_of, small = {}, {}
p3 = 1
for i in range(1, IMAX + 1):
    p3 *= 3
    d_of[i] = p3.bit_length() - 1 - i
    # 0 < x_i < eta  <=>  (i+5) beta < 3 + d_i  <=>  3^(i+5) < 2^(i+8+d_i)
    small[i] = p3 * 243 < 2 ** (i + 8 + d_of[i])
FMAX = IMAX + d_of[IMAX] + 2
cb = [0] * (FMAX + 2)
a, pa, pj = 0, 1, 1
for j in range(FMAX + 2):
    while pa < pj:
        pa *= 3
        a += 1
    cb[j] = a
    pj *= 2
need(cb[:len(C)] == C[:len(cb)], "barrier")
# parity rows of P via bitsets: bit a of row j is P_{j,a} mod 2
a_par = {}
f_needed = {}
for i in range(1, IMAX + 1):
    f_needed.setdefault(i + d_of[i], []).append(i)
row = 1
for j in range(1, FMAX + 1):
    row = (row ^ (row << 1)) >> cb[j] << cb[j]
    for i in f_needed.get(j, []):
        a_par[i] = (row >> i) & 1


def x_small(i):
    return small[i]


good = [i for i in range(1, IMAX + 1) if a_par[i] and x_small(i)]
say(f"   i <= {IMAX} with a_i = 1 and 0 < x_i < eta:", len(good), "first ten", good[:10])
for i in good:
    n = i + d_of[i] - 1
    if n > 3000:
        continue
    need(tied(n) and C[n] == i, "n = f_i - 1 is a tie with k = i")
both = one = none = 0
PP = {}
prev = [1] + [0] * 3100
for j in range(1, 1201):
    cur = [0] * 3101
    for a in range(C[j], j + 1):
        cur[a] = prev[a] + (prev[a - 1] if a else 0)
    PP[j] = cur
    prev = cur
for i in good:
    n = i + d_of[i] - 1
    if n > 1200:
        continue
    k = i
    need(PP[n][k] % 2 == 1, "P_{n,k} odd")
    need(PP[n + 1][k] == PP[n][k], "deleting the final zero")
    need((PP[n - 1][k] % 2) + (PP[n - 1][k - 1] % 2) == 1, "exactly one odd cell")
for n in ties:
    if 5 <= n <= 1200:
        p0, p1 = PP[n - 1][C[n]] % 2, PP[n - 1][C[n] - 1] % 2
        both += p0 and p1
        none += not (p0 or p1)
        one += p0 ^ p1
say(f"   at those n <= 1200: P_(n,k) odd and exactly one cell odd; all ties 5..1200: both odd {both}, one odd {one}, both even {none}")
# quantitative version for small record denominators q of beta
for q in (12, 41, 53, 306, 665):
    hi = 40 * eta * q * q + 512
    cand = [i for i in range(q, min(IMAX, int(hi)) + 1) if a_par[i] and small[i]]
    need(cand, f"no i for q={q}")
    nearest = min(abs(beta * i - round(beta * i)) for i in range(1, q))
    need(nearest > 1 / (2 * q), "record bound")
    say(f"   q={q}: ||i beta|| > 1/(2q) for 0<i<q; first i in [q, {hi:.0f}] with a_i=1, 0<x_i<eta: {cand[0]}")

# ---------- 8. scale ----------
say("8. scale constants:")
say(f"   H2(alpha) = {H2(alpha):.6f}")
lam = 0.25
val = (1 - lam) * H2(alpha / (1 - lam))
need(val > 0.47 and lam < val, "L ~ n/4 allows rho = 0.47")
say(f"   lambda = 1/4: (1-lambda) H2(alpha/(1-lambda)) = {val:.5f} > 0.47")
lo, hi = 0.0, 1 - alpha
for _ in range(100):
    mid = (lo + hi) / 2
    if mid < (1 - mid) * H2(alpha / (1 - mid)):
        lo = mid
    else:
        hi = mid
say(f"   the depth condition lambda < (1-lambda) H2(alpha/(1-lambda)) holds for lambda < {lo:.5f}")
for t in timing:
    say("   " + t)
say("PASS")
(HERE / "onebit_claude_output.txt").write_text("\n".join(OUT) + "\n")
