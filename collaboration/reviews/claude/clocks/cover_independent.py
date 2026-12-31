"""Independent recomputation of the FiniteCover.md table, written from the note's text only.

* Binomial tails P_n(k) from math.comb, not Pascal addition.
* Restricted tails Q_n(k) by the note's recurrence (own code).
* Two cover rules: the note's rule (exact binary decomposition, or a prefix plus one
  rounded-up power of two, or w itself) and the optimal dyadic cover (see below).
* Halving count by a per-row cutoff found with exact Fractions, and again by subtracting
  first-failure cylinders; the number of nonempty boundary cells is reported.
Run: python3 -B cover_independent.py
"""
import math
import sys
import time
from fractions import Fraction

NS = (64, 128, 256, 512, 1024, 2048)
TABLE = {
    1: (3, 5, 10, 19, 37, 73),
    2: (3, 7, 13, 25, 48, 95),
    3: (4, 7, 14, 27, 52, 102),
    4: (4, 7, 14, 27, 53, 104),
    5: (4, 8, 14, 28, 54, 105),
    "half": (7, 12, 19, 34, 61, 113),
}
SCRIPT_512 = {  # printed by finite_cover.py (run in this review)
    "U5": 46940569664179126609297789295902888017820513825826817495862423250651112019032085697557625018773472190918162883997590148469600726618668549030484954,
    "half": 742223384432433511805915943637656167797813183069176771123928263268055914410642453293008285369089519702014482407844477475348396190954308753838141,
}
FAILS = []


def width(a):
    """Number of integers that can hold the n-step images of one odd-count class."""
    if a == 0:
        return 1
    return 3 ** a + (3 ** a >> a)  # 3^a + floor((3/2)^a)


def cover_note(w, V):
    """The note's rule: binary decomposition; or after each prefix of set bits, the rest
    rounded up to one power of two; or w."""
    bits = [b for b in range(w.bit_length() - 1, -1, -1) if (w >> b) & 1]
    best = w
    prefix = 0
    for idx, b in enumerate(bits):
        rest = w & ((1 << (b + 1)) - 1)
        if rest != 1 << b:  # remaining length is not itself a power of two
            best = min(best, prefix + V[b + 1])
        prefix += V[b]
    return min(best, prefix)


def cover_opt(w, V):
    """Optimal cover by translated dyadic pieces. Since V[b+1] <= 2V[b], two equal pieces
    can be merged, so sizes are distinct and their sum s >= w. If s != w, at the highest
    differing bit s has 1 and w has 0, and lower bits of s are best cleared."""
    best = w
    top = w.bit_length() - 1
    exact = sum(V[b] for b in range(top + 1) if (w >> b) & 1)
    best = min(best, exact)
    above = 0  # cost of set bits of w strictly above z
    for z in range(top + 1, -1, -1):
        if z <= top and (w >> z) & 1:
            above += V[z]
            continue
        if z == top + 1 and w == 1 << top:
            continue  # a single exact piece; rounding up could exceed the current size
        if w & ((1 << z) - 1):  # some set bit below z, so s = (w above z) + 2^z > w
            best = min(best, above + V[z])
    return best


def run(N, depth, rule):
    U = [[1 << n for n in range(N + 1)]]
    V = [[(1 << n) - (1 << n) // 3 for n in range(N + 1)]]
    for j in range(1, depth + 1):
        U.append([1] * (N + 1))
        V.append([1] * (N + 1))
    widths = []
    a = 0
    while width(a) <= 1 << N:
        widths.append(width(a))
        a += 1
    cost = {j: {} for j in range(1, depth + 1)}
    # rows of tails for size n, built on the fly
    Qrow = [1, 0]  # Q_0(0)=1, Q_0(1)=0
    for n in range(1, N + 1):
        cn = (1 << n) - (1 << n) // 3
        combs = [math.comb(n, i) for i in range(n + 1)]
        Prow = [0] * (n + 2)
        acc = 0
        for i in range(n, -1, -1):
            acc += combs[i]
            Prow[i] = acc
        newQ = [cn] + [min(cn, Qrow[k] + Qrow[k - 1]) for k in range(1, n + 1)] + [0]
        Qrow = newQ
        kmax = 0
        while kmax < len(widths) and widths[kmax] <= 1 << n:
            kmax += 1  # valid cutoffs k = 0..kmax
        for j in range(1, depth + 1):
            Vprev = V[j - 1]
            paid = 0
            bu = min(U[j - 1][n], 2 * U[j][n - 1], Prow[0])
            bv = min(V[j - 1][n], 2 * V[j][n - 1], Qrow[0])
            for k in range(1, kmax + 1):
                a = k - 1
                if a not in cost[j]:
                    cost[j][a] = 1 if a == 0 else rule(widths[a], Vprev)
                paid += cost[j][a]
                bu = min(bu, paid + (Prow[k] if k <= n else 0))
                bv = min(bv, paid + (Qrow[k] if k <= n else 0))
            U[j][n] = bu
            V[j][n] = bv
    return U, V


def half_cutoff(n):
    """Rows: keep (i,a) iff 3^a/2^i + ((3/2)^a - 1)/2^q >= 1/2, q = n//2. The test is
    increasing in a, so each row has a cutoff c_i; find it by bisection with Fractions."""
    q = n // 2
    tq = Fraction(1, 2 ** q)

    def keep(i, a):
        return Fraction(3 ** a, 2 ** i) + (Fraction(3, 2) ** a - 1) * tq >= Fraction(1, 2)

    cut = []
    for i in range(1, n + 1):
        lo, hi = 0, i + 1  # smallest a in [0, i] that is kept; i+1 if none
        while lo < hi:
            mid = (lo + hi) // 2
            if keep(i, mid):
                hi = mid
            else:
                lo = mid + 1
        cut.append(lo)
    # forward counts
    row = [1]
    for i in range(1, n + 1):
        row = [row[0]] + [row[k] + row[k - 1] for k in range(1, i)] + [row[i - 1]]
        for a in range(min(cut[i - 1], i + 1)):
            row[a] = 0
    surv = sum(row)
    # first-failure cylinders: count words that pass rows < i and fail at row i
    row = [1]
    lost = 0
    cells = 0
    for i in range(1, n + 1):
        row = [row[0]] + [row[k] + row[k - 1] for k in range(1, i)] + [row[i - 1]]
        for a in range(min(cut[i - 1], i + 1)):
            if row[a]:
                cells += 1
                lost += row[a] << (n - i)
                row[a] = 0
    if (1 << n) - lost != surv:
        FAILS.append(("cylinders", n))
    return min(1 << n, surv + (1 << q) - 1), cells


def main():
    T = time.time()
    N = 2048
    t0 = time.time()
    Un, Vn = run(N, 5, cover_note)
    t_note = time.time() - t0
    t0 = time.time()
    Uo, Vo = run(N, 5, cover_opt)
    t_opt = time.time() - t0
    print(f"recursion to n={N}, depth 5: note rule {t_note:.1f}s, optimal cover {t_opt:.1f}s")
    print("bits saved (largest b with bound < 2^(n-b)); table value in brackets")
    for j in range(1, 6):
        s_note = [n - Un[j][n].bit_length() for n in NS]
        s_opt = [n - Uo[j][n].bit_length() for n in NS]
        tab = TABLE[j]
        if any(s < t for s, t in zip(s_note, tab)):
            FAILS.append(("table", j))
        print(f"  clock {j}n: note rule {s_note}  optimal {s_opt}  [{list(tab)}]")
        diff = [n for n in range(1, N + 1) if Uo[j][n] != Un[j][n]]
        if any(Uo[j][n] > Un[j][n] for n in range(1, N + 1)):
            FAILS.append(("optimal worse", j))
        print(f"           optimal cover differs from note rule at {len(diff)} of {N} sizes"
              + (f" (first {diff[:5]})" if diff else ""))
    if Un[5][512] != SCRIPT_512["U5"]:
        FAILS.append("U5(512) differs from finite_cover.py")
    print("  U_5(512) equals finite_cover.py's printed value:", Un[5][512] == SCRIPT_512["U5"])
    r = Fraction(Un[5][512], 2 ** 512)
    print(f"  U_5(512)/2^512 = {float(r):.6e} < 3.501e-9: {r < Fraction(3501, 10**12)};"
          f"  2^-28 = {2**-28:.6e}")
    # restricted profile vs unrestricted
    print("  V_j(n) <= U_j(n) everywhere:", all(Vn[j][n] <= Un[j][n] for j in range(6) for n in range(N + 1)))
    # halving
    print("halving count through n (Fraction cutoffs; cylinder subtraction agrees unless FAIL)")
    hs = []
    for n, t in zip(NS, TABLE["half"]):
        t0 = time.time()
        h, cells = half_cutoff(n)
        s = n - h.bit_length()
        hs.append(s)
        if s < t:
            FAILS.append(("half table", n))
        extra = ""
        if n == 512:
            same = h == SCRIPT_512["half"]
            if not same:
                FAILS.append("half(512) differs from finite_cover.py")
            fr = Fraction(h, 2 ** 512)
            extra = f", equals script value: {same}, fraction {float(fr):.6e} < 5.5358e-11: {fr < Fraction(55358, 10**15)}"
        print(f"  n={n:5d}: bits saved {s} [{t}], nonempty first-failure cells {cells}{extra}  [{time.time()-t0:.1f}s]")
    # comparison with the closed-form bounds at the tabulated sizes
    p = math.log(2) / math.log(3)
    theta = -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
    lF = lambda n: theta * n - 1.5 * math.log2(1 + n)
    Jst = lambda n: math.ceil(math.log(max(1, n / 8)) / math.log(50 / 17))
    print("closed forms at the same sizes (bits saved, negative = vacuous):")
    for n, sh in zip(NS, hs):
        j = Jst(n)
        best_cover = n - Un[min(j, 5)][n].bit_length()
        print(f"  n={n:5d}: J_*={j}; HalfClock 512F saves {n - 9 - lF(n):7.2f} vs FiniteCover {sh}; "
              f"ShortClock 2^29F {n - 29 - lF(n):7.2f}, TightBarrier 2^22F {n - 22 - lF(n):7.2f} at clock {j}n "
              f"vs FiniteCover {best_cover} at clock {min(j,5)}n")
    print("FAILS:", FAILS if FAILS else "none", f"  total {time.time()-T:.1f}s")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
