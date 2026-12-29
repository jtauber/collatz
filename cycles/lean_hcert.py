"""Write the Lean certificate for "no cycle with at most n runs", Hercher's way
(terras/HERCHER91_PLAN.md, stage D).

    python3 -m cycles.lean_hcert --n 91 --out terras/Cycles/HCert91.lean
    python3 -m cycles.lean_hcert --n 101 --e 77 --digits 55 \
        --out terras/Cycles/HCert101At77.lean
    python3 -m cycles.lean_hcert --n 91 --floor 801280445701758648320 \
        --out terras/Cycles/HCert91Floor.lean
    python3 -m cycles.lean_hcert --n 77 --floor 5764607523034234880 \
        --out terras/Cycles/HCert77Floor.lean

The second assumes every member is at least 2^77 (a verification up to 2^77, which nobody has
done yet) and brackets log 2 and log 3 to 55 places. The third and fourth assume only what
Hercher, and Simons and de Weger, assumed: every member at least 695 * 2^60, or 5 * 2^60. The
strip is the one of cycles/lean_mcert.py (Cycles/MStrip.lean, strip_ineqs or strip_ineqs_gen,
with K < K1'(n) from KBound.lean's certificate at rho = 65/41). In the basis of two consecutive
convergents of log2 3, (K, p) = a (q_k, p_k) + b (q_{k+1}, p_{k+1}); for each a, b runs over an
interval [blo, bhi], so the points of one row are

    (K0 + i q_{k+1}, p0 + i p_{k+1}),  i < bhi - blo + 1.

Each point is killed by Cycles/Thm21.lean's `hsearch N d L2LO L3HI n K p n`, which tries the
window sizes m2 = n, n - 1, ..., 1 with `hok`: the floors a1 = hA1 n m2 K, a2 = hA2 n m2 K
(floor divisions, rho = 485/306, capped at 1024) and the inequality

    10^d ((n - m2)(2^a1 - 1)(2^a2 - 1) + N (2^a2 - 1) + (m2 - 1) N (2^a1 - 1))
        < (p L2LO - K L3HI) N (2^a1 - 1)(2^a2 - 1).

The floor N is 2^e, or any integer given with --floor. `hok` below is the same computation in
Python, so that the generator can tell which points pass; Lean checks every row with
`decide +kernel`. Nothing here is trusted.

With `--pairs` the check is `hokP` (Cycles/Pairs.lean): the runs outside the window are charged
two at a time, 3/(2N) a pair, and the file is named PCert in place of HCert. With `--quads` it is
`hokQ` (Cycles/Quads.lean): four at a time, 11/(4N) a block, and the file is named QCert.

`--thresholds A-B` bisects the verification each m = A..B needs by this route, from 2^71 up
(`--from 20 --quads` for site/diagrams/climbs.svgn). With
`--cor17` and `--real-floors` it measures two refinements the Lean code does not have
(`variant_ok`): Hercher's charge for the runs outside the window, which comes from his
Theorem 14, and floors 2^v in place of 2^floor(v).
"""

from __future__ import annotations

import argparse
import math
from collections import Counter
from fractions import Fraction

from . import lean_mcert as M
from .lean_mcycle_sizes import k1_cert
from .numbers import I, pow2, set_precision

P, Q = 485, 306


CAP = 1024


def hA1(n: int, m2: int, K: int) -> int:
    return min(m2 * K * Q ** (m2 - 1) * (P - Q) // (n * (P**m2 - Q**m2)), CAP)


def hA2(n: int, m2: int, K: int) -> int:
    return min(m2 * K * Q ** (m2 - 1) * (P + Q) * (P - Q) // (2 * Q * n * (P**m2 - Q**m2)), CAP)


LOG_LEMMAS = {45: "log_two_three_45", 55: "log_two_three_55"}  # Cycles/Logs.lean


def hok(n: int, m2: int, K: int, p: int, c: M.Consts = M.C71) -> bool:
    """Cycles.hok, in Python."""
    if not (1 <= m2 <= n):
        return False
    a1, a2 = hA1(n, m2, K), hA2(n, m2, K)
    if a1 < 1 or a2 < 1 or not K * c.L3HI < p * c.L2LO:
        return False
    e1, e2 = 2**a1 - 1, 2**a2 - 1
    lhs = c.D * ((n - m2) * e1 * e2 + c.N * e2 + (m2 - 1) * c.N * e1)
    return lhs < (p * c.L2LO - K * c.L3HI) * c.N * e1 * e2


def pair_charge(R: int) -> int:
    """Cycles.pairCharge: R consecutive runs cost at most pair_charge(R) / (2N)."""
    return 3 * (R // 2) + 2 * (R % 2)


def hokP(n: int, m2: int, K: int, p: int, c: M.Consts = M.C71) -> bool:
    """Cycles.hokP, in Python: `hok` with the runs outside the window charged in pairs
    (Cycles/Pairs.lean), pair_charge(n - m2) / (2N) in place of (n - m2) / N."""
    if not (1 <= m2 <= n):
        return False
    a1, a2 = hA1(n, m2, K), hA2(n, m2, K)
    if a1 < 1 or a2 < 1 or not K * c.L3HI < p * c.L2LO:
        return False
    e1, e2 = 2**a1 - 1, 2**a2 - 1
    lhs = c.D * (pair_charge(n - m2) * e1 * e2 + 2 * c.N * e2 + (m2 - 1) * (2 * c.N) * e1)
    return lhs < (p * c.L2LO - K * c.L3HI) * (2 * c.N) * e1 * e2


def hsearch(n: int, K: int, p: int, k: int, c: M.Consts = M.C71, ok=hok) -> int | None:
    """Cycles.hsearch: the first window size m2 = k, k - 1, ..., 1 that passes, or None."""
    for m2 in range(k, 0, -1):
        if ok(n, m2, K, p, c):
            return m2
    return None


def variant_ok(cor17: bool = False, real: bool = False):
    """`hok` with up to two refinements that the Lean proof does not have, to measure what each
    is worth (RESULTS.md, "Where the gap goes"):

    cor17  the runs outside the window are charged (97 (n - m2) + 73) / (162 N) in all for
           m2 <= n - 2, and 1/N for m2 = n - 1, as in Hercher's Theorem 21 (from his Theorem 14),
           in place of (n - m2) / N;
    real   the floors are 2^v and 2^(v (1 + rho) / 2), v = m2 K / (n G), in place of their whole
           parts (certified with interval arithmetic).
    Both are sound bounds; they are not proved in Lean."""
    rho = Fraction(P, Q)

    def ok(n: int, m2: int, K: int, p: int, c: M.Consts) -> bool:
        if not (1 <= m2 <= n) or not K * c.L3HI < p * c.L2LO:
            return False
        if cor17 and m2 <= n - 2:
            outside = Fraction(97 * (n - m2) + 73, 162 * c.N)
        elif cor17 and m2 == n - 1:
            outside = Fraction(1, c.N)
        else:
            outside = Fraction(n - m2, c.N)
        lam = Fraction(p * c.L2LO - K * c.L3HI, c.D)
        if not real:
            a1, a2 = hA1(n, m2, K), hA2(n, m2, K)
            if a1 < 1 or a2 < 1:
                return False
            return outside + Fraction(1, 2**a1 - 1) + Fraction(m2 - 1, 2**a2 - 1) < lam
        v = min(Fraction(m2 * K) * (rho - 1) / (n * (rho**m2 - 1)), Fraction(CAP))
        v2 = min(v * (1 + rho) / 2, Fraction(CAP))
        if v <= 1:
            return False
        bound = I(outside) + 1 / (pow2(v) - 1) + I(m2 - 1) / (pow2(v2) - 1)
        return bound.certainly_lt(I(lam))

    return ok


def quad_charge(R: int) -> int:
    """Cycles.quadCharge: R consecutive runs cost at most quad_charge(R) / (4N), four at a time
    (11 each) and a pair for the rest."""
    return 11 * (R // 4) + 2 * pair_charge(R % 4)


def worst_charge(R: int) -> Fraction:
    """The most R consecutive runs cost, in units of 1/N, for large N, by `worst_runs`:
    (97R + 65)/162 for odd R and (97R + 49)/162 for even R (Theorem 14: (97R + 73)/162)."""
    return Fraction(0) if R == 0 else Fraction(97 * R + (65 if R % 2 else 49), 162)


def worst_runs(R: int, exact: bool = True, kmax: int = 14, grid: int = 400, chain: int = 4) -> float:
    """A numerical search for the most R consecutive runs can cost, in units of 1/N, for large N,
    from the facts the charges use. Write a = N/s <= 1 for a run's start s. A run that halves
    twice or more starts at 2N or above (a <= 1/2), and the next start is free; a run that halves
    once, after a climb of k, sends the next start to a' = 2ua (u = (2/3)^k) when `exact`, the
    block equation's own value for large N, or anywhere below it otherwise. Each run costs
    (1 - u)a, the last a. Starts are tried at 1/2, at 1, on a grid, and where a chain of up to
    `chain` single halvings lands on 1/2 or 1; that set of break points is complete when
    chain >= R - 1. Exact: worst_charge(R) (to R = 6 with chain R - 1, `test_worst_runs`, and to
    R = 9 with chain 6 and kmax 20); with only the bound, four runs reach 73/27 and odd R runs
    (65R + 43)/108 (RESULTS.md, "No charge gets further")."""
    from functools import lru_cache
    import itertools

    us = [(2 / 3) ** k for k in range(1, kmax + 1)]

    @lru_cache(maxsize=None)
    def V(b: int, a: float) -> float:
        if b == 1:
            return a
        best = a + M_(b - 1) if a <= 0.5 + 1e-12 else -1.0
        for u in us:
            nxt = 2 * u * a
            options = [nxt] if exact else [min(nxt, 1.0)] + ([0.5] if nxt > 0.5 else [])
            for a2 in options:
                if a2 <= 1 + 1e-12:
                    best = max(best, (1 - u) * a + V(b - 1, round(a2, 12)))
        return best

    starts = {0.5, 1.0} | {i / grid for i in range(1, grid + 1)}
    for r in range(1, chain + 1):
        for ks in itertools.product(range(1, kmax + 1), repeat=r):
            P = math.prod(2 * (2 / 3) ** k for k in ks)
            starts |= {round(t / P, 12) for t in (0.5, 1.0) if t / P <= 1}

    @lru_cache(maxsize=None)
    def M_(b: int) -> float:
        return max(V(b, a) for a in starts)

    return M_(R)


def hokQ(n: int, m2: int, K: int, p: int, c: M.Consts = M.C71) -> bool:
    """Cycles.hokQ, in Python: `hokP` with the runs outside the window charged four at a time
    (Cycles/Quads.lean), quad_charge(n - m2) / (4N)."""
    if not (1 <= m2 <= n):
        return False
    a1, a2 = hA1(n, m2, K), hA2(n, m2, K)
    if a1 < 1 or a2 < 1 or not K * c.L3HI < p * c.L2LO:
        return False
    e1, e2 = 2**a1 - 1, 2**a2 - 1
    lhs = c.D * (quad_charge(n - m2) * e1 * e2 + 4 * c.N * e2 + (m2 - 1) * (4 * c.N) * e1)
    return lhs < (p * c.L2LO - K * c.L3HI) * (4 * c.N) * e1 * e2


def name(n: int, c: M.Consts, pairs: bool = False, quads: bool = False) -> str:
    h = "QCert" if quads else "PCert" if pairs else "HCert"
    if c.floor:
        return f"{h}{n}Floor"
    return f"{h}{n}" if c == M.C71 else f"{h}{n}At{c.e}"


def floor_term(c: M.Consts) -> str:
    """The floor as a Lean term: `2 ^ e`, or the literal floor."""
    return str(c.floor) if c.floor else f"2 ^ {c.e}"


def generate(n: int, e: int = 71, digits: int = 45, floor: int = 0, ok=hok, pairs: bool = False,
             quads: bool = False):
    """The strip at n and each point's window size. With pairs, the check is hokP and the Lean
    file uses Cycles/Pairs.lean; with quads, hokQ and Cycles/Quads.lean."""
    if pairs:
        ok = hokP
    if quads:
        ok = hokQ
    c = M.Consts(e, digits, floor)
    set_precision(400)
    M.check_logs(c)
    assert 3**Q < 2**P
    K1, ka, kb = k1_cert(n, Fraction(65, 41))
    k, basis = M.choose_basis(n, K1, c)
    (qk, pk), (qk1, pk1), d = basis
    alo, ahi = M.a_range(basis, n, K1, c)
    rows, points, survivors, used = [], [], [], Counter()
    for a in range(alo, ahi + 1):
        blo, bhi = M.b_range(basis, a, n, K1, c)
        K0, p0 = a * qk + blo * qk1, a * pk + blo * pk1
        rows.append((a, blo, bhi, K0, p0))
        for b in range(blo, bhi + 1):
            K, p = a * qk + b * qk1, a * pk + b * pk1
            assert M.in_region(K, p, n, K1, c), (a, b)
            m2 = hsearch(n, K, p, n, c, ok)
            points.append((K, p, m2))
            if m2 is None:
                survivors.append((K, p))
            else:
                used[m2] += 1
    return dict(n=n, c=c, K1=K1, ka=ka, kb=kb, k=k, basis=basis, arange=(alo, ahi), rows=rows,
                points=points, survivors=survivors, used=used, pairs=pairs, quads=quads)


def threshold(n: int, lo: float = 71.0, hi: float = 90.0, tol: float = 0.01,
              digits: int = 80, ok=hok) -> float:
    """The least multiple t of tol such that, with every member at least N = floor(2^t), every
    point of the strip at n passes hsearch: how much verification the Lean route needs for
    "no m-cycles with m <= n". Assumes more verification never hurts (true of the kill). A
    strip too wide to list (over 1000 rows in every basis) counts as not passing."""

    def passes(t: float) -> bool:
        floor = int(Fraction(2) ** int(t) * Fraction(2 ** (t - int(t))))
        try:
            return not generate(n, digits=digits, floor=floor, ok=ok)["survivors"]
        except M.StripTooWide:
            return False

    assert passes(hi), "raise hi"
    while lo > 2 and passes(lo):  # start below the answer: a too-wide strip fails
        hi, lo = lo, lo - 2
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if passes(mid):
            hi = mid
        else:
            lo = mid
    # the least multiple of tol that passes, so that a value quoted to two places suffices
    k = math.ceil(hi / tol - 1e-9)
    while passes((k - 1) * tol):
        k -= 1
    while not passes(k * tol):
        k += 1
    return round(k * tol, 10)


def lean(g) -> str:
    n, K1, c, pairs, quads = g["n"], g["K1"], g["c"], g.get("pairs", False), g.get("quads", False)
    e, dg = c.e, c.digits
    nm = name(n, c, pairs, quads)
    P = "Q" if quads else "P" if pairs else ""
    unr = pairs or quads  # the check needs `Unreachable`
    fl = floor_term(c)
    flp = f"({fl})" if " " in fl else fl
    flt = str(c.floor) if c.floor else f"2^{e}"
    cmd = f"python3 -m cycles.lean_hcert --n {n}"
    if c != M.C71:
        cmd += f" --floor {c.floor}" if c.floor else f" --e {e}"
        cmd += f" --digits {dg}"
    if pairs:
        cmd += " --pairs"
    if quads:
        cmd += " --quads"
    (qk, pk), (qk1, pk1), d = g["basis"]
    alo, ahi = g["arange"]
    npts = sum(max(0, bhi - blo + 1) for _, blo, bhi, _, _ in g["rows"])
    out = []
    w = out.append
    w("import Cycles.Quads" if quads else "import Cycles.Pairs" if pairs else "import Cycles.Thm21")
    w("import Cycles.MStrip")
    w("")
    w("/-!")
    if quads:
        w(f"# The strip for at most {n} runs, Hercher's way with quads (generated)")
    elif pairs:
        w(f"# The strip for at most {n} runs, Hercher's way with pairs (generated)")
    else:
        w(f"# The strip for at most {n} runs, Hercher's way (generated)")
    w("")
    gen = f"Generated by `{cmd}`; do not edit."
    if len(gen) > 100:
        gen = f"Generated by\n`{cmd}`;\ndo not edit."
    w(gen)
    w("")
    if c == M.C71:
        w(f"`strip`: every integer point of the strip of `strip_ineqs` with `m ≤ {n}` and")
    else:
        w(f"Every member is assumed at least `{flt}`, and `log 2`, `log 3` are bracketed to {dg}")
        w(f"places (`{LOG_LEMMAS[dg]}`). `strip`: every integer point of the strip of")
        w(f"`strip_ineqs_gen` with `m ≤ {n}` and")
    w(f"`1 ≤ K < {K1}` (`K₁′({n})`, `oddCount_lt`) passes `search K p`. In the")
    w(f"basis `(q, p) = ({qk}, {pk})`,")
    w(f"`({qk1}, {pk1})`")
    w(f"of convergents {g['k']} and {g['k'] + 1} of `log₂ 3`, the first coordinate `a` lies in")
    w(f"`[{alo}, {ahi}]` (`linarith`); for each `a` the second runs over an interval, and the")
    w(f"row lemma `row_i` checks its points with `decide +kernel`. {npts} points in all.")
    w("")
    if quads:
        w("The check is `hsearchQ` (`Cycles/Quads.lean`): the runs outside the window are charged")
        w("four at a time. `no_point` joins `strip` and `hsearchQ_sound`.")
    elif pairs:
        w("The check is `hsearchP` (`Cycles/Pairs.lean`): the runs outside the window are charged")
        w("in pairs. `no_point` joins `strip` and `hsearchP_sound`.")
    else:
        w("`no_point` joins `strip` and `hsearch_sound`.")
    w("-/")
    w("")
    w(f"namespace Cycles.{nm}")
    w("")
    w("open Terras")
    w("")
    w(f"/-- `hsearch{P}` with the floor `{flt}`, the {dg}-place logs and at most {n} runs. -/")
    w("def search (K p : ℕ) : Bool :=")
    w(f"  hsearch{P} {flp} {dg} {c.L2LO}")
    w(f"    {c.L3HI} {n} K p {n}")
    w("")
    for idx, (a, blo, bhi, K0, p0) in enumerate(g["rows"]):
        if blo > bhi:
            continue
        w(f"/-- The row `a = {a}`: `b` from {blo} to {bhi}. -/")
        w(f"theorem row_{idx} : ∀ i < {bhi - blo + 1},")
        w(f"    search ({K0} + i * {qk1})")
        w(f"      ({p0} + i * {pk1}) = true := by")
        w("  decide +kernel")
        w("")
    w("theorem strip (K p : ℤ) (h1 : 1 ≤ K) (h2 : K < " + str(K1) + ")")
    w(f"    (h3 : K * {c.L3LO} <")
    w(f"      p * {c.L2HI})")
    w(f"    (h4 : p * {c.L2LO} * {fl} ≤")
    w(f"      K * {c.L3HI} * {fl} + {n} * 10 ^ {dg}) :")
    w("    ∃ K' p' : ℕ, (K' : ℤ) = K ∧ (p' : ℤ) = p ∧ search K' p' = true := by")
    ea = f"K * {pk1} - p * {qk1}" if d == 1 else f"p * {qk1} - K * {pk1}"
    eb = f"p * {qk} - K * {pk}" if d == 1 else f"K * {pk} - p * {qk}"
    w("  obtain ⟨a, ha⟩ : ∃ a : ℤ,")
    w(f"      a = {ea} := ⟨_, rfl⟩")
    w("  obtain ⟨b, hb⟩ : ∃ b : ℤ,")
    w(f"      b = {eb} := ⟨_, rfl⟩")
    w(f"  have hK : K = a * {qk} + b * {qk1} := by")
    w("    rw [ha, hb]; ring")
    w(f"  have hp : p = a * {pk} + b * {pk1} := by")
    w("    rw [ha, hb]; ring")
    w("  clear ha hb")
    w("  subst hK hp")
    w(f"  have ha1 : {alo} ≤ a := by linarith")
    w(f"  have ha2 : a ≤ {ahi} := by linarith")
    w("  interval_cases a")
    for idx, (a, blo, bhi, K0, p0) in enumerate(g["rows"]):
        w(f"  · obtain ⟨hb1, hb2⟩ : {blo} ≤ b ∧ b ≤ {bhi} := ⟨by linarith, by linarith⟩")
        if blo > bhi:
            w("    omega")
            continue
        w(f"    obtain ⟨i, rfl⟩ : ∃ i : ℕ, b = {blo} + i := ⟨(b - {blo}).toNat, by omega⟩")
        w(f"    exact ⟨{K0} + i * {qk1},")
        w(f"      {p0} + i * {pk1},")
        w(f"      by push_cast; ring, by push_cast; ring, row_{idx} i (by omega)⟩")
    w("")
    if c.floor:
        w(f"/-- No cycle through a run start `y`, with every member at least `{flt}`")
        w(f"and at most {n} runs, has its `(K, p)` in the strip with `1 ≤ K < K₁′`. -/")
    else:
        w(f"/-- No cycle through a run start `y`, with every member at least `{flt}` and at most {n}")
        w("runs, has its `(K, p)` in the strip with `1 ≤ K < K₁′`. -/")
    w("theorem no_point {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)")
    if unr:
        w(f"    (hpred : T^[p - 1] y % 2 = 0) (hu : Unreachable ({fl} - 1) y)")
        w(f"    (_hN : ∀ i, {fl} ≤ T^[i] y)")
    else:
        w(f"    (hpred : T^[p - 1] y % 2 = 0) (hN : ∀ i, {fl} ≤ T^[i] y)")
    w(f"    (hn : runs p y ≤ {n}) (h1 : 1 ≤ oddCount p y)")
    w(f"    (h2 : oddCount p y < {K1})")
    w(f"    (h3 : oddCount p y * {c.L3LO} <")
    w(f"      p * {c.L2HI})")
    w(f"    (h4 : p * {c.L2LO} * {fl} ≤")
    w(f"      oddCount p y * {c.L3HI} * {fl} +")
    w(f"        {n} * 10 ^ {dg}) :")
    w("    False := by")
    w("  obtain ⟨K', p', hK, hp', hs⟩ := strip (oddCount p y) p (by exact_mod_cast h1)")
    w("    (by exact_mod_cast h2) (by exact_mod_cast h3) (by exact_mod_cast h4)")
    w(f"  obtain ⟨l2, -, -, l3⟩ := {LOG_LEMMAS[dg]}")
    call = (f"  exact hsearch{P}_sound (N := {fl}) (d := {dg}) (by exact_mod_cast l2) "
            "(by exact_mod_cast l3)")
    if len(call) > 100:
        call = (f"  exact hsearch{P}_sound (N := {fl}) (d := {dg})\n"
                "    (by exact_mod_cast l2) (by exact_mod_cast l3)")
    w(call)
    hyp = "hu" if unr else "hN"
    w(f"    hy hp hper hpred (by norm_num) {hyp} hn (by exact_mod_cast hK.symm)")
    w(f"    (by exact_mod_cast hp'.symm) {n} hs")
    w("")
    w(f"end Cycles.{nm}")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=91, help="bound on the number of runs")
    ap.add_argument("--e", type=int, default=71, help="every member is at least 2^e")
    ap.add_argument("--floor", type=int, default=0,
                    help="every member is at least this (in place of 2^e)")
    ap.add_argument("--digits", type=int, default=45, choices=sorted(LOG_LEMMAS),
                    help="decimal places of log 2 and log 3")
    ap.add_argument("--out", help="Lean file to write")
    ap.add_argument("--thresholds", metavar="A-B",
                    help="instead: the verification each m = A..B needs (logs to 80 places)")
    ap.add_argument("--cor17", action="store_true",
                    help="with --thresholds: Hercher's charge outside the window (variant_ok)")
    ap.add_argument("--real-floors", action="store_true",
                    help="with --thresholds: floors 2^v in place of 2^floor(v) (variant_ok)")
    ap.add_argument("--pairs", action="store_true",
                    help="charge the runs outside the window in pairs (Cycles/Pairs.lean)")
    ap.add_argument("--quads", action="store_true",
                    help="charge the runs outside the window four at a time (Cycles/Quads.lean)")
    ap.add_argument("--from", dest="start", type=float, default=71.0,
                    help="with --thresholds: the least log2 of the floor to try (default 71)")
    args = ap.parse_args(argv)
    if (args.pairs or args.quads) and (args.cor17 or args.real_floors):
        ap.error("--pairs and --quads do not combine with --cor17 or --real-floors")
    if args.pairs and args.quads:
        ap.error("--pairs and --quads: choose one")
    if args.thresholds:
        a, b = map(int, args.thresholds.split("-"))
        ok = variant_ok(args.cor17, args.real_floors) if args.cor17 or args.real_floors else hok
        if args.pairs:
            ok = hokP
        if args.quads:
            ok = hokQ
        lo = args.start
        for n in range(a, b + 1):
            lo = threshold(n, lo=lo, ok=ok)
            print(f"no m-cycles with m <= {n}: every member >= 2^{lo:.2f}", flush=True)
            lo -= 0.01
        return
    g = generate(args.n, args.e, args.digits, args.floor, pairs=args.pairs, quads=args.quads)
    (qk, pk), (qk1, pk1), d = g["basis"]
    npts = sum(max(0, bhi - blo + 1) for _, blo, bhi, _, _ in g["rows"])
    print(f"n = {g['n']}, K1' = {g['K1']} (a = {g['ka']}, b = {g['kb']})")
    print(f"basis: convergents {g['k']}, {g['k'] + 1}: q = {qk}, {qk1}; a in {g['arange']}")
    print(f"{npts} points in {len(g['rows'])} rows; window sizes used (first that passes): "
          + ", ".join(f"{m2}: {c}" for m2, c in sorted(g["used"].items())))
    for K, p in g["survivors"]:
        print(f"  SURVIVES: K = {K}, p = {p}")
    print(f"{len(g['survivors'])} survive")
    if args.out:
        if g["survivors"]:
            raise SystemExit("not writing: some points survive")
        open(args.out, "w").write(lean(g))
        print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
