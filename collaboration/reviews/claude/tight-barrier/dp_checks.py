"""Exact finite checks of TightBarrier.md (1)-(4). Claude review subagent.

Run: python3 -B dp_checks.py   (standard library only, single core)

Part A: lemma (1). Exact survival probability of the centred Bernoulli(p) walk
        S (and -S) above -a-2ln(1+i), against D/sqrt(1+l), D=4.5(a+21); also
        the stopped first moment against 1.25(a+21).
Part B: estimate (2). Exact P(survival, a_n=k) under the six-bit paired
        barrier with shift delta, against 95(26+p delta)(25+d')(1+n)^{-3/2}.
Part C: (3) and (4). Exact integer word counts: survivors against
        1.1e6 F(n)(1+p delta/26)2^{gamma0 delta}; every nonempty first-failure
        class (i,a): deficit window, <=2 counts per i, 3n/4<=l<=n-5, exact
        affine width 3^a(2^n-1+2^{i-a}) <= 2^{i+l}, and the class sum
        sum F(l) / (F(n)2^{-theta delta}) against 3/16.
"""
from decimal import Decimal as Dd, getcontext
from math import log, sqrt, ceil, floor

getcontext().prec = 80
LN2d, LN3d = Dd(2).ln(), Dd(3).ln()
pd = LN2d / LN3d
lamd = 1 / pd
thetad = -(pd * pd.ln() + (1 - pd) * (1 - pd).ln()) / LN2d
rhod = (1 - pd) / pd
gammad = -pd * rhod.ln() / LN2d
p, lam, theta, gamma0 = float(pd), float(lamd), float(thetad), float(gammad)


def F(n):
    return 2.0 ** (theta * n) / (1 + n) ** 1.5


# ---------------- Part A ----------------
def lemma1(a, L, sign):
    """Return list of (l, P(tau>l), E[(Y_l+U)1_{tau>l}]) for l=0..L."""
    row = [1.0]  # row[c] = P(c ones so far, survived)
    out = [(0, 1.0, a + 0.5)]
    for i in range(1, L + 1):
        new = [0.0] * (i + 1)
        for c, m in enumerate(row):
            if m:
                new[c] += m * (1 - p)
                new[c + 1] += m * p
        bar = a + 2 * log(1 + i)
        tot = mom = 0.0
        for c in range(i + 1):
            w = sign * (c - p * i)
            y = w + bar
            if y < 0:
                new[c] = 0.0
            elif new[c]:
                tot += new[c]
                mom += new[c] * (y + 0.5)
        row = new
        out.append((i, tot, mom))
    return out


print("Part A: lemma (1)")
worstA = 0.0
for sign, name in ((1, "S"), (-1, "-S")):
    for a in (0, 0.5, 1, 2, 5, 10, 21, 50, 100):
        res = lemma1(a, 3000, sign)
        Dc = 4.5 * (a + 21)
        r = max(P * sqrt(1 + l) / Dc for l, P, _ in res)
        rm = max(M / (1.25 * (a + 21)) for _, _, M in res)
        worstA = max(worstA, r, rm)
        print(f"  {name:>2} a={a:>5}: max_l P(tau>l)sqrt(1+l)/D = {r:.4f}; "
              f"max_l moment/1.25(a+21) = {rm:.4f}")
print(f"  worst ratio {worstA:.4f} (claim: <= 1)")


# ---------------- barrier helpers ----------------
def endpoints(n):
    K = n // 12 + 1
    return set(range(2, 2 * K + 1, 2)) | set(range(2 * K + 1, n + 1))


def deficit(i, a):
    return Dd(i) - lamd * a


def allowance(n, i, delta):
    r = min(i, n - i)
    return 6 + 2 * (Dd(1 + r).ln() / LN2d) + Dd(delta)


# ---------------- Part B ----------------
def part_b(n, delta):
    ends = endpoints(n)
    row = [1.0]
    for i in range(1, n + 1):
        new = [0.0] * (i + 1)
        for c, m in enumerate(row):
            if m:
                new[c] += m * (1 - p)
                new[c + 1] += m * p
        row = new
        if i in ends:
            A = allowance(n, i, delta)
            for c in range(i + 1):
                if deficit(i, c) >= A:
                    row[c] = 0.0
                else:
                    break
    worst = 0.0
    for k, m in enumerate(row):
        if m:
            dprime = k - p * n + p * float(delta)
            bound = 95 * (26 + p * float(delta)) * (25 + dprime) / (1 + n) ** 1.5
            worst = max(worst, m / bound)
    return worst


print("Part B: estimate (2), max_k P(surv,a_n=k)/bound")
worstB = 0.0
for n in (128, 160, 209, 256, 400, 512):
    P1 = Dd(n) / 16 * Dd(17) / 50
    for delta in (Dd(0), Dd(1), Dd("2.045") * P1, Dd(n) / 15):
        r = part_b(n, delta)
        worstB = max(worstB, r)
        print(f"  n={n:>4} delta={float(delta):8.4f}: {r:.5f}")
print(f"  worst ratio {worstB:.5f} (claim: <= 1)")


# ---------------- Part C ----------------
def part_c(n, delta):
    ends = endpoints(n)
    row = [1]
    classes = []
    removed = 0
    for i in range(1, n + 1):
        row = [row[0]] + [x + y for x, y in zip(row, row[1:])] + [row[-1]]
        if i not in ends:
            continue
        A = allowance(n, i, delta)
        here = []
        for c in range(i + 1):
            Dv = deficit(i, c)
            if Dv < A:
                break
            if row[c]:
                # deficit window [B+delta, B+delta+3)
                assert A <= Dv < A + 3, ("window", n, i, c)
                x = Dd(n) - Dv + Dd("0.01")
                ell = int(x.to_integral_value(rounding="ROUND_CEILING"))
                assert abs(x - round(x)) > Dd("1e-40"), "near tie"
                assert 4 * ell >= 3 * n and ell <= n - 5, ("range", n, i, c, ell)
                assert 3 ** c * (2 ** n - 1 + 2 ** (i - c)) <= 2 ** (i + ell), ("width", n, i, c)
                here.append(ell)
                removed += row[c] << (n - i)
                row[c] = 0
        assert len(here) <= 2, ("counts", n, i)
        assert i >= 6 or not here
        classes += here
    surv = sum(row)
    assert surv + removed == 2 ** n, "partition"
    # Survivors against (3)
    s_bound = 1.1e6 * F(n) * (1 + p * float(delta) / 26) * 2 ** (gamma0 * float(delta))
    # first-failure sum against (4)
    fsum = sum(F(l) for l in classes) / (F(n) * 2 ** (-theta * float(delta)))
    return surv / s_bound, fsum, len(classes)


print("Part C: survivors / bound (3), first-failure sum / (F(n)2^{-theta delta}) vs 3/16")
worstS = worstF = 0.0
ncls = 0
for n in (128, 129, 150, 160, 200, 209, 256, 300, 400, 512, 700):
    P1 = Dd(n) / 16 * Dd(17) / 50
    for delta in (Dd(0), Dd(1), Dd("2.045") * P1 * Dd(17) / 50, Dd("2.045") * P1, Dd(n) / 15):
        rs, fs, nc = part_c(n, delta)
        worstS, worstF = max(worstS, rs), max(worstF, fs)
        ncls += nc
        print(f"  n={n:>4} delta={float(delta):8.4f}: survivors/bound {rs:.3e}, "
              f"failure sum {fs:.5f}, classes {nc}")
print(f"  worst survivor ratio {worstS:.3e} (claim <= 1); worst failure sum {worstF:.5f} "
      f"(claim < 0.1875); {ncls} classes, all structural assertions passed")
