"""Checks for the second review of Paper 14 revision 3 (a5649d54dae4): the numbers and the finite
combinatorial claims in Part III §8 (Theorem 3) and Part IV §9 (Theorem 5). Claude, 1 January 2027.

Exact tests set the final flag. Trends that a theorem only bounds are printed as data.
The transfer-operator facts behind III (20) and the terminal factor 2/3 are tested in
../splithorizon/check.py, and the cover, tilt and survival facts behind IV (27) in ../splitbarrier/."""
from math import log2, log, floor, sqrt

ok = True
def test(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(("PASS  " if cond else "FAIL  ") + name + (f"   {detail}" if detail else ""))

kappa = log2(3)
Hb = lambda y: y * log2(y) - (y - 1) * log2(y - 1)
lo, hi = kappa, 2.0                      # H_b is increasing; H_b(kappa) < kappa < H_b(2) = 2
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if Hb(mid) < kappa else (lo, mid)
a = (lo + hi) / 2
alpha, q = 2 * (a - kappa), log2(a / (a - 1))
Gamma = 3 / q
d = lambda v: v * a - kappa - log2(2 ** v - 1)
B = lambda x: alpha * x + Gamma * log2(x + 1)
print(f"y* = {a:.10f}  alpha = {alpha:.10f}  q* = {q:.10f}  Gamma = 3/q* = {Gamma:.6f}")

print("\n-- Part IV §9: constants")
test("d_2 = alpha and d_q = 0", abs(d(2) - alpha) < 1e-12 and abs(d(q)) < 1e-12, f"d_q = {d(q):.1e}")
test("abstract: 2.21 < 3/q*", 2.21 < Gamma)
test("1/2 < q*/2 < 1, so the interval 1/2 < s < q*/2 is not empty", 0.5 < q / 2 < 1, f"q*/2 = {q/2:.6f}")
test("gamma_2 = 3*2/(2q) equals Gamma", abs(3 * 2 / (2 * q) - Gamma) < 1e-15)
test("exponent in the retained sum: -3/2 - (v-q)*3/(2q) = -3v/(2q) at v = 2, 3, 5",
     all(abs(-1.5 - (v - q) * 3 / (2 * q) + 3 * v / (2 * q)) < 1e-12 for v in (2, 3, 5)))

print("\n-- Part IV §9: the count m_L and (26)")
mL = lambda L: sum(1 for l in range(1, int(L / alpha) + 2) if B(l) <= L)
test("B_60 < 20 < B_61, so m_20 = 60", B(60) < 20 < B(61) and mL(20) == 60, f"B_60 = {B(60):.4f}, B_61 = {B(61):.4f}")
first = (20 - Gamma * log2(20)) / alpha
test("the first expression in (26) at L = 20 is about 92", abs(first - 92) < 0.5, f"{first:.2f}")
const = Gamma * log2(alpha) / alpha
test("Gamma log2(alpha)/alpha is about -61.1", abs(const + 61.1) < 0.05, f"{const:.3f}")
def root(L):
    lo, hi = 0.0, L / alpha
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if B(mid) < L else (lo, mid)
    return (lo + hi) / 2
print("   L, m_L, root x of B_x = L, x - [(L - Gamma log2 L)/alpha + Gamma log2(alpha)/alpha]  (data; tends to 0)")
gaps = []
for L in (20, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
    x = root(L); m = mL(L); gaps.append(x - ((L - Gamma * log2(L)) / alpha + const))
    test(f"   m_L = floor(root) at L = {L}", m == floor(x), f"m_L = {m}, x = {x:.3f}, gap = {gaps[-1]:+.4f}")
test("the gap decreases in absolute value along these L", all(abs(gaps[k + 1]) < abs(gaps[k]) for k in range(len(gaps) - 1)))
test("successive B_l differ by at least alpha", all(B(l + 1) - B(l) >= alpha for l in range(0, 10 ** 5)))
print("   L, [sum_{l<=m_L}(L - B_l) - (L^2/(2 alpha) - (Gamma/alpha) L log2 L)] / L  (data; (26) says bounded)")
for L in (100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
    m = mL(L); S = sum(L - B(l) for l in range(1, m + 1))
    print(f"   {L:>8}  {(S - (L * L / (2 * alpha) - Gamma / alpha * L * log2(L))) / L:+.3f}")
print("   h, [sum_{l<=h} log2(l+1) - h log2(h+1)] / h  (data; tends to -1/ln 2 = -1.4427)")
s, marks = 0.0, {10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6}
vals = []
for l in range(1, 10 ** 6 + 1):
    s += log2(l + 1)
    if l in marks:
        vals.append((s - l * log2(l + 1)) / l); print(f"   {l:>8}  {vals[-1]:+.4f}")
test("that ratio stays in [-1.5, 0], so the sum is h log2(h+1) + O(h)", all(-1.5 <= v <= 0 for v in vals))
print("   j, (j+1)^1.5 * sum_{k=1}^{j} [(k+1)(j-k+1)]^-1.5  (data; the cover needs it bounded)")
cov = []
for j in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
    cov.append((j + 1) ** 1.5 * sum(((k + 1) * (j - k + 1)) ** -1.5 for k in range(1, j + 1))); print(f"   {j:>8}  {cov[-1]:.4f}")
test("the cover sum stays below 5 at these j", max(cov) < 5)

print("\n-- Part III §8: the start s = min(n-l, max(0, a0*floor(J/a0) - 2*a0))")
bad = worst_starts = 0; most = 0; cases = 0
for l in range(5, 61):
    a0 = l // 5
    for n in {l, l + 1, l + a0, 2 * l, 2 * l + 3, 3 * l + 7, 7 * l + 2}:
        starts = set()
        for K in range(n + 1):
            mine = set()
            for J in range(max(0, K - a0 + 1), min(n, K + a0 - 1) + 1):      # |J - K| < a0
                s = min(n - l, max(0, a0 * (J // a0) - 2 * a0)); cases += 1
                if not (s <= K <= s + l and (s == 0 or K >= s + a0)):
                    bad += 1
                mine.add(s)
            most = max(most, len(mine)); starts |= mine
        if len(starts) > n // a0 + 2:
            worst_starts += 1
        if (n + 1) // (l + 1) < (n + 1) / (2 * (l + 1)):
            bad += 1
test(f"s <= K <= s+l, and s = 0 or K >= s+a0, in all {cases} cases (5 <= l <= 60, seven lengths n each)", bad == 0)
test("a fixed date meets at most three starts", most <= 3, f"most = {most}")
test("at most floor(n/a0) + 2 starts in all", worst_starts == 0)
test("full blocks of l+1 dates number at least (n+1)/(2(l+1)) (same cases)", bad == 0)
base = 0.95264249
print(f"   -log2({base}) = {-log2(base):.6f}: (19) needs beta*A above this, with beta not effective")

print("\nALL EXACT TESTS PASS" if ok else "\nSOME EXACT TEST FAILED")
raise SystemExit(0 if ok else 1)
