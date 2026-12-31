"""Analysis of qdp_output.txt and pairbwd_output.txt for the pairs.md review.
Claude's review; shares no code with the author.  Numerics only illustrate.

Full replay from this folder (about 30 s, under 0.5 GB):
    python3 -B exact_checks.py > exact_checks_output.txt
    cc -O2 -o qdp qdp.c -lm && ./qdp 1000000 3000 210 > qdp_output.txt
    cc -O2 -o pairbwd pairbwd.c -lm &&
        ./pairbwd 3000 qdp_output.txt 0.457150706823 0.5830 25 \
        > pairbwd_output.txt
    cc -O2 -o pairfwd pairfwd.c -lm && for x in 0.4150374992788438 1.0 3.0;
        do ./pairfwd 3000 $x 0.25 3.0; done > pairfwd_output.txt
    python3 -B analyse.py > analyse_output.txt
(0.457150706823 is the Spitzer value of mu printed by qdp; 0.5830 is the
renewal constant R(y) - y/mu read from qdp_output.txt at y near 30-40.)
"""
import math
from collections import defaultdict

G = 1.5849625007211561814537389
BETA = G - 1
P, Q = 1 / G, BETA / G
C = 1 / math.sqrt(2 * math.pi * P * Q)
MU = 0.457150706823          # Spitzer, printed by qdp
TIE = (1 - BETA, 2 - 2 * BETA)

# ------------------------------------------------------------------ read
xs = {}        # id -> dict
jg = {}
harm = defaultdict(dict)
r1 = None
allpts = []
for line in open("qdp_output.txt"):
    if line.startswith("#"):
        continue
    k, i, b, m, h, qv, rM, rM4, hM, hM4 = line.split()
    k, i, b, m = int(k), int(i), int(b), int(m)
    h, qv, rM, rM4, hM, hM4 = map(float, (h, qv, rM, rM4, hM, hM4))
    allpts.append((h, hM, hM4, rM))
    if k == 0:
        xs.setdefault(i, {}).update(b=b, m=m, x=h, Q=qv, R=hM, R4=hM4)
    elif k == 1:
        xs.setdefault(i, {}).update(Q1=qv, Rg=hM, Rg4=hM4)
    elif k == 2:
        jg[b] = (h, hM, hM4)
    elif k in (3, 4, 5):
        harm[i][k] = (hM, rM)
    elif k == 6:
        r1 = (hM, hM4, rM)

W = {}
for line in open("pairbwd_output.txt"):
    if line.startswith("#"):
        continue
    m, l, x, wr, pe, ey = line.split()
    W[(int(m), int(l))] = (float(wr), float(pe), float(ey))

print("=== 1. Accuracy of the renewal function estimate Rhat (M = 10^6) ===")
print(f"R(1) = 1/q exactly = {1/Q:.15f}")
print(f"  Rhat_M(1) - 1/q   = {r1[0]-1/Q:+.3e}")
print(f"  Rhat_M4(1) - 1/q  = {r1[1]-1/Q:+.3e}")
print(f"  plain R_M(1) - 1/q = {r1[2]-1/Q:+.3e}  (truncation without tail term)")
hr = [abs(v[3][0] - P * v[4][0] - Q * v[5][0]) for v in harm.values()]
hr0 = [abs(v[3][1] - P * v[4][1] - Q * v[5][1]) for v in harm.values()]
print(f"harmonic residual R(y)-pR(y-beta)-qR(y+1) at {len(hr)} lattice y in"
      f" (0.3,4): Rhat max {max(hr):.2e};"
      f" plain R_M max {max(hr0):.2e}")
dif = [abs(v["R"] - v["R4"]) for v in xs.values()] + \
      [abs(v["Rg"] - v["Rg4"]) for v in xs.values()]
print(f"max |Rhat_M - Rhat_M4| over all x, x+gamma (x in [0.2,5]):"
      f" {max(dif):.2e}")
lo = min(MU * hM - h for (h, hM, hM4, rM) in allpts if h > 0)
hi = max(MU * hM - h for (h, hM, hM4, rM) in allpts if h > 0 and h < 60)
print(f"curve.md (2) x <= mu R(x) <= x+beta with Spitzer mu = {MU}:"
      f" min(mu R - x) = {lo:.4f} >= 0, max over x<60 = {hi:.4f}"
      f" <= beta = {BETA:.4f}")
print("R(j gamma) - j gamma/mu (renewal constant, used beyond j = 25):")
for j in (1, 5, 10, 15, 20, 25, 30):
    h, hM, hM4 = jg[j]
    print(f"   j={j:3d}  y={h:8.3f}  Rhat={hM:.9f}  Rhat-y/mu={hM-h/MU:.6f}"
          f"  M vs M/4: {hM-hM4:+.1e}")

# ------------------------------------------------------------------ main
rows = []
for i, v in xs.items():
    m, b, x = v["m"], v["b"], v["x"]
    q0, q1, R, Rg = v["Q"], v["Q1"], v["R"], v["Rg"]
    if q0 <= 0:
        continue
    WL = q0 * Rg - q1 * R
    WL4 = q0 * v["Rg4"] - q1 * v["R4"]
    wr, pe, ey = W[(m, b)]
    F = BETA * Rg / R
    r = BETA * q1 / q0
    jump = BETA * wr / (R * (R + q0))
    rows.append(dict(m=m, b=b, x=x, q0=q0, R=R, WL=WL, WL4=WL4, WR=wr,
                     pe=pe, ey=ey, D=F - r, jump=jump, F=F))

print()
print("=== 2. Identity (2): left side Q(m,b)R(x+g)-Q(m,b+1)R(x) from Rhat"
      " versus the two-walk expectation (backward DP) ===")
for lo_, hi_ in ((1, 10), (11, 100), (101, 1000), (1001, 3000)):
    sel = [t for t in rows if lo_ <= t["m"] <= hi_]
    rel = max(abs(t["WL"] - t["WR"]) / t["WR"] for t in sel)
    relL = max(abs(t["WL"] - t["WL4"]) / t["WR"] for t in sel)
    print(f"   m in [{lo_},{hi_}]: {len(sel)} heights, max |WL-WR|/WR ="
          f" {rel:.2e}  (left side M vs M/4: {relL:.2e})")
bad = [t for t in rows if not (t["ey"] / MU <= t["WR"] * (1 + 1e-12)
                               and t["WR"] <= (t["ey"] + BETA * t["pe"]) / MU
                               * (1 + 1e-12))]
print(f"   rigorous bracket E[Y_m]/mu <= W <= (E[Y_m]+beta P)/mu fails at"
      f" {len(bad)} of {len(rows)} heights")

# curve.md (7)
print()
print("=== 3. One-walk mass (curve.md (7)): m^{3/2} Q(m,b) / (c R(x)) ===")
for lo_, hi_ in ((10, 30), (100, 300), (1000, 3000)):
    sel = [t["q0"] * t["m"] ** 1.5 / (C * t["R"]) for t in rows
           if lo_ <= t["m"] <= hi_]
    print(f"   m in [{lo_},{hi_}], x in [0.2,5]: min {min(sel):.5f}"
          f" max {max(sel):.5f}")


def table(name, f, xlo, xhi):
    print(f"   {name}:")
    print("      m-range        min        max     (heights)")
    k = 4
    while k <= 2048:
        sel = [f(t) for t in rows if k <= t["m"] < 2 * k
               and xlo <= t["x"] <= xhi]
        if sel:
            print(f"      [{k:4d},{2*k:4d})  {min(sel):10.5f} {max(sel):10.5f}"
                  f"   ({len(sel)})")
        k *= 2
    sel = [f(t) for t in rows if 2048 <= t["m"] <= 3000 and xlo <= t["x"] <= xhi]
    if sel:
        print(f"      [2048,3000]  {min(sel):10.5f} {max(sel):10.5f}"
              f"   ({len(sel)})")


print()
print("=== 4. The claim (1): scaled quantities should stay in a fixed band ===")
for (xlo, xhi, lab) in ((TIE[0], TIE[1], "tie interval I = (1-beta, 2-2beta)"),
                        (0.2, 5.0, "x in [0.2, 5]")):
    print(f" -- {lab}")
    table("m^{5/2} W_m(x)", lambda t: t["m"] ** 2.5 * t["WR"], xlo, xhi)
    table("m (F(x) - P_{m,b+1}/P_{m,b})", lambda t: t["m"] * t["D"], xlo, xhi)
    table("m^{5/2} (F(x) - F(x+))", lambda t: t["m"] ** 2.5 * t["jump"],
          xlo, xhi)
negs = [t for t in rows if t["D"] <= 0 or t["WR"] <= 0]
print(f"   heights with F(x) - ratio <= 0 or W <= 0: {len(negs)}"
      f" of {len(rows)} (all m <= 3000, x in [0.2,5])")
# direct F - r versus beta W/(Q R) (identity (3))
d3 = max(abs(t["D"] - BETA * t["WR"] / (t["q0"] * t["R"])) /
         (BETA * t["WR"] / (t["q0"] * t["R"])) for t in rows)
print(f"   identity (3), first part: max relative difference between"
      f" F - ratio (direct, Rhat) and beta W/(Q R) (W from the walks): {d3:.2e}")

# x-dependence near 0: constants depend on A
print()
print("=== 5. Dependence on the lower end A (m in [1500,3000]) ===")
for a, b_ in ((0.2, 0.4), (0.4, 0.8), (0.8, 1.6), (1.6, 3.2), (3.2, 5.0)):
    sel = [t["m"] ** 2.5 * t["WR"] / (t["x"] * (t["x"] + G) * (t["x"] + BETA))
           for t in rows if 1500 <= t["m"] <= 3000 and a <= t["x"] < b_]
    sel2 = [t["m"] ** 2.5 * t["WR"] for t in rows
            if 1500 <= t["m"] <= 3000 and a <= t["x"] < b_]
    print(f"   x in [{a},{b_}): m^2.5 W in [{min(sel2):.4f},{max(sel2):.4f}];"
          f" divided by K(x,x+g)/(2g) = x(x+g)(x+beta): "
          f"[{min(sel):.4f},{max(sel):.4f}]")

# ------------------------------------------------------------------ totals
print()
print("=== 6. Total jump length over heights in I with M < m <= 2M ===")
for M in (25, 50, 100, 200, 400, 800, 1500):
    s = sum(t["jump"] for t in rows if M < t["m"] <= 2 * M
            and TIE[0] < t["x"] < TIE[1])
    n = sum(1 for t in rows if M < t["m"] <= 2 * M
            and TIE[0] < t["x"] < TIE[1])
    print(f"   M={M:5d}: heights {n:5d} (n/M = {n/M:.4f}),"
          f"  M^(3/2) * total = {M**1.5*s:.5f}")
print(f"   (expected height density (|I|/gamma) = {(TIE[1]-TIE[0])/G:.4f})")

# ------------------------------------------------------------------ box count
print()
print("=== 7. Box counting of the closure of F(I) (illustration only) ===")
sel = sorted((t for t in rows if TIE[0] < t["x"] < TIE[1]),
             key=lambda t: t["x"])
top = sel[0]["F"]                      # F at the smallest height (largest F)
bot = sel[-1]["F"]                     # F at the largest height
gaps = [(t["F"] - t["jump"], t["F"]) for t in sel[:-1]]
maxjump3000 = max(t["jump"] for t in sel if t["m"] > 2000)
unres = maxjump3000 * (2000 / 3000) ** 2.5
print(f"   heights in I with m <= 3000: {len(sel)};"
      f" range [{bot:.9f}, {top:.9f}]")
print(f"   largest jump with 2000 < m <= 3000: {maxjump3000:.2e};"
      f" jumps with m > 3000 are below about {unres:.1e}"
      f" (m^-5/2 scaling), so eps >= 1e-7 resolves every gap that can"
      f" contain a cell")
rI = max(max(abs(t["R"] - t["R4"]), abs(t["Rg"] - t["Rg4"]))
         for t in xs.values() if TIE[0] < t["x"] < TIE[1])
print(f"   max |Rhat_M - Rhat_M4| at x, x+gamma for x in I: {rI:.1e}"
      f" (the M = 10^6 error is smaller still)")
res = []
for e10 in range(10, 71):
    eps = 10 ** (-e10 / 10)
    if eps < 1e-7 * (1 - 1e-9):
        continue
    total = math.floor(top / eps) - math.floor(bot / eps) + 1
    inside = 0
    for lo_, hi_ in gaps:
        k0 = math.floor(lo_ / eps) + 1           # first cell starting > lo
        k1 = math.floor(hi_ / eps) - 1           # last cell ending <= hi
        if k1 >= k0:
            inside += k1 - k0 + 1
    N = total - inside
    res.append((eps, N))
print("      eps        N(eps)   local slope (per half decade)")
for i, (eps, N) in enumerate(res):
    if i % 5 == 0:
        sl = ""
        if i >= 5:
            e0, n0 = res[i - 5]
            sl = f"{math.log(N/n0)/math.log(e0/eps):.3f}"
        print(f"   {eps:10.2e}  {N:8d}   {sl}")
# least squares over eps in [1e-7, 1e-3]
pts = [(math.log(1 / e), math.log(n)) for e, n in res if 1e-7 <= e <= 1e-3]
if len(pts) > 2:
    mx = sum(a for a, _ in pts) / len(pts)
    my = sum(b for _, b in pts) / len(pts)
    sl = sum((a - mx) * (b - my) for a, b in pts) / sum((a - mx) ** 2
                                                         for a, _ in pts)
    print(f"   least-squares slope of log N against log(1/eps),"
          f" eps in [1e-7,1e-3]: {sl:.4f}  (claim: 2/5)")
