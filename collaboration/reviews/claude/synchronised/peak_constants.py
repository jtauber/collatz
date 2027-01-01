"""Independent rigorous enclosures of b_v = P(U_v * M_odd <= 1) for synchronised.md section 8.

Claude review, 1 Jan 2027. Shares no code with verify_exits.py. Exact integer and
rational arithmetic only. Standard library.

Model: e_1, e_2, ... iid with P(e = j) = 2^-j, s_j = e_1 + ... + e_j, G_j = 3^j 2^-s_j,
M_odd = sup_{j>=0} G_j (G_0 = 1). For u in (0,1), P(u) = P(u G_j <= 1 for all j).
b_v = average of P(u) over u uniform on [lo, hi].

Method (different from the note's): cut [lo, hi] at EVERY point 2^s/3^j (any integer s,
1 <= j <= n), so on each open cell the survival thresholds c_j = floor(log2(u 3^j)) + 1
are constant for j <= n. Survival at date j means s_j >= c_j. Track integer counts
N_j(s) of surviving compositions for c_j <= s <= c_j + K. Mass leaving above the cap is
recorded exactly; by the maximal inequality its later crossing probability is below
2^-(K+1). For tracked states at date n, the later crossing probability is at most
min(1, u 3^n 2^-s) (Doob), evaluated at the right end of the cell. This state-based
truncation bound replaces the global (948/1000)^n bound of the note.
Run: python3 -I -B peak_constants.py [n] [K]
"""
import sys
from fractions import Fraction as F


def floor_log2(x: F) -> int:
    """Largest k with 2^k <= x, for rational x > 0."""
    p, q = x.numerator, x.denominator
    if p >= q:
        k = (p // q).bit_length() - 1
    else:
        k = -((q - 1) // p).bit_length()  # candidate, then fix
        while F(2) ** k > x:
            k -= 1
        while F(2) ** (k + 1) <= x:
            k += 1
    assert F(2) ** k <= x < F(2) ** (k + 1)
    return k


def cells(lo: F, hi: F, n: int):
    pts = {lo, hi}
    for j in range(1, n + 1):
        p3 = 3 ** j
        # all s with lo < 2^s/3^j < hi
        s = floor_log2(lo * p3)
        while True:
            b = F(2) ** s / p3
            if b >= hi:
                break
            if b > lo:
                pts.add(b)
            s += 1
    pts = sorted(pts)
    return list(zip(pts, pts[1:]))


def cell_bounds(a: F, b: F, n: int, K: int):
    """Return (lower, upper) for P(u), valid for every u in the open cell (a, b)."""
    mid = (a + b) / 2
    c = [None] + [floor_log2(mid * 3 ** j) + 1 for j in range(1, n + 1)]
    # sanity: no breakpoint inside the cell for j <= n
    for j in range(1, n + 1):
        assert floor_log2(a * 3 ** j) + 1 >= c[j] - 1
    lo_s, hi_s = 0, 0           # tracked range at date 0: s_0 = 0
    counts = [1]                # counts[i] = N_j(lo_s + i)
    escaped_num = 0             # escaped mass * 2^Stop, accumulated with common denominators
    escaped = F(0)
    for j in range(1, n + 1):
        new_lo = max(c[j], j)
        new_hi = c[j] + K
        assert new_hi > hi_s
        # escaped at date j: sum over tracked s' of N(s') 2^-s' * 2^-(new_hi - s') = (sum N) / 2^new_hi
        escaped += F(sum(counts), 2 ** new_hi)
        # N_j(s) = sum_{s' < s, s' tracked} N_{j-1}(s') for new_lo <= s <= new_hi
        new = []
        prefix = 0
        idx = 0  # number of old states with s' < s
        # old states occupy lo_s..hi_s
        for s in range(new_lo, new_hi + 1):
            while idx < len(counts) and lo_s + idx < s:
                prefix += counts[idx]
                idx += 1
            new.append(prefix)
        counts, lo_s, hi_s = new, new_lo, new_hi
    tracked = F(sum(N * 2 ** (hi_s - (lo_s + i)) for i, N in enumerate(counts)), 2 ** hi_s)
    # later crossing for tracked states, at most min(1, u 3^n 2^-s) with u <= b
    trunc = F(0)
    p3n = 3 ** n
    for i, N in enumerate(counts):
        s = lo_s + i
        trunc += F(N, 2 ** s) * min(F(1), b * p3n / F(2) ** s)
    eps = F(1, 2 ** (K + 1))
    lower = tracked - trunc + escaped * (1 - eps)
    upper = tracked + escaped
    return lower, upper, trunc


def enclosure(lo: F, hi: F, n: int, K: int):
    lower = upper = F(0)
    worst_trunc = F(0)
    cs = cells(lo, hi, n)
    for a, b in cs:
        l, u, t = cell_bounds(a, b, n, K)
        assert 0 <= l <= u <= 1
        lower += (b - a) * l
        upper += (b - a) * u
        worst_trunc = max(worst_trunc, t)
    w = hi - lo
    return lower / w, upper / w, len(cs), worst_trunc


def show(x: F, digits=15):
    return f"{float(x):.{digits}f}"


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 320
    K = int(sys.argv[2]) if len(sys.argv) > 2 else 64
    note = {
        "b0": (F(1, 250), F(1, 160), F("0.995736411854"), F("0.995736415013")),
        "b4": (F(3, 32), F(3, 16), F("0.883422856683"), F("0.883422875635")),
        "b6": (F(3, 128), F(3, 64), F("0.970739673941"), F("0.970739683417")),
    }
    print(f"n = {n} odd dates, cap K = {K} levels above each threshold")
    res = {}
    for tag, (lo, hi, nlo, nhi) in note.items():
        l, u, ncells, wt = enclosure(lo, hi, n, K)
        res[tag] = (l, u)
        inside = nlo <= l and u <= nhi
        overlap = not (u < nlo or l > nhi)
        print(f"  {tag}: U on [{lo}, {hi}], {ncells} cells, worst cell truncation {float(wt):.2e}")
        print(f"      mine  [{show(l)}, {show(u)}]  width {float(u-l):.2e}")
        print(f"      note  [{show(nlo)}, {show(nhi)}]  width {float(nhi-nlo):.2e}")
        print(f"      mine inside note: {inside};  overlap: {overlap}")
        assert overlap
    (l4, u4), (l6, u6), (l0, u0) = res["b4"], res["b6"], res["b0"]
    print(f"  b4*b6 in [{show(l4*l6, 11)}, {show(u4*u6, 11)}]; note claims (0.85757361, 0.85757365): "
          f"{F('0.85757361') < l4*l6 and u4*u6 < F('0.85757365')}")
    print(f"  1-b0 in [{show(1-u0, 13)}, {show(1-l0, 13)}]; note (10) interval [0.004263584987, 0.004263588146]")


if __name__ == "__main__":
    main()
