"""Write the Lean certificate for "no cycle with at most n runs" (terras/MCYCLES_PLAN.md, stage C).

    python3 -m cycles.lean_mcert --n 82 --out terras/Cycles/MCert82.lean

The strip of Cycles/MStrip.lean (strip_ineqs), for every cycle with m <= n runs and K < K1(n)
odd members (KBound.lean's certificate at n, which covers every m <= n), is the region

    1 <= K <= K1 - 1,   K L3LO < p L2HI,   p L2LO 2^71 <= K L3HI 2^71 + n 10^45,

with log 2 and log 3 bracketed by L/10^45 (Logs.lean, log_two_three_45). Its lattice points are
found exactly: in the basis of two consecutive convergents (q_k, p_k), (q_{k+1}, p_{k+1}) of
log2 3, (K, p) = a (q_k, p_k) + b (q_{k+1}, p_{k+1}) with a, b integers (determinant +-1). The
range of a is the range of a linear function over the region's four corners; for each a the
constraints on b are four linear inequalities. The basis is chosen to make the a-range small.

Each point (K, p) gets a kill certificate s: n 10^45 < 2^s (p L2LO - K L3HI) and
s (65^n - 41^n) < 24 K 41^(n-1) (MStrip.lean, kill). The Lean file has the list C, the strip
lemma (linarith for the bounds on a and b, interval_cases for the cases), C_kills (decide) and
no_point, which joins them. Nothing here is trusted: Lean checks all of it.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from functools import cached_property
from decimal import Decimal, localcontext
from fractions import Fraction
from math import ceil, floor

from .cf import convergents
from .lean_mcycle_sizes import k1_cert
from .numbers import LN2, LN3, set_precision

L2LO = 693147180559945309417232121458176568075500134
L2HI = L2LO + 1
L3LO = 1098612288668109691395245236922525704647490557
L3HI = L3LO + 1
S71 = 2**71
D45 = 10**45


@dataclass(frozen=True)
class Consts:
    """The floor N = 2^e on the members (or `floor`, if given), and log 2, log 3 to `digits`
    decimal places: L2LO/D < log 2 < L2HI/D and L3LO/D < log 3 < L3HI/D, with D = 10^digits."""

    e: int = 71
    digits: int = 45
    floor: int = 0

    @property
    def N(self) -> int:
        return self.floor or 2**self.e

    @property
    def D(self) -> int:
        return 10**self.digits

    def _floor_log(self, x: int) -> int:
        with localcontext() as ctx:
            ctx.prec = self.digits + 40
            return int(Decimal(x).ln().scaleb(self.digits))

    @cached_property
    def L2LO(self) -> int:
        return self._floor_log(2)

    @property
    def L2HI(self) -> int:
        return self.L2LO + 1

    @cached_property
    def L3LO(self) -> int:
        return self._floor_log(3)

    @property
    def L3HI(self) -> int:
        return self.L3LO + 1


C71 = Consts()
assert (C71.L2LO, C71.L3LO) == (L2LO, L3LO)


def check_logs(c: Consts = C71):
    """The constants bracket log 2 and log 3 (a sanity check; Lean proves it)."""
    l2, l3 = LN2(), LN3()
    assert Fraction(c.L2LO, c.D) < Fraction(l2.lo) and Fraction(l2.hi) < Fraction(c.L2HI, c.D)
    assert Fraction(c.L3LO, c.D) < Fraction(l3.lo) and Fraction(l3.hi) < Fraction(c.L3HI, c.D)


def in_region(K: int, p: int, n: int, K1: int, c: Consts = C71) -> bool:
    return (1 <= K < K1 and K * c.L3LO < p * c.L2HI
            and p * c.L2LO * c.N <= K * c.L3HI * c.N + n * c.D)


def corners(n: int, K1: int, c: Consts = C71) -> list[tuple[Fraction, Fraction]]:
    out = []
    for K in (1, K1 - 1):
        lo = Fraction(K * c.L3LO, c.L2HI)
        hi = Fraction(K * c.L3HI * c.N + n * c.D, c.L2LO * c.N)
        out += [(Fraction(K), lo), (Fraction(K), hi)]
    return out


def a_range(basis, n: int, K1: int, c: Consts = C71) -> tuple[int, int]:
    (qk, pk), (qk1, pk1), d = basis
    vals = [d * (K * pk1 - p * qk1) for K, p in corners(n, K1, c)]
    return ceil(min(vals)), floor(max(vals))


def b_range(basis, a: int, n: int, K1: int, c: Consts = C71) -> tuple[int, int]:
    """Integer b with (K, p) = a (q_k, p_k) + b (q_{k+1}, p_{k+1}) in the region."""
    (qk, pk), (qk1, pk1), d = basis
    L2LO, L2HI, L3LO, L3HI, N, D = c.L2LO, c.L2HI, c.L3LO, c.L3HI, c.N, c.D
    lo, hi = [], []
    # 1 <= a qk + b qk1 <= K1 - 1  (qk1 > 0)
    lo.append(ceil(Fraction(1 - a * qk, qk1)))
    hi.append(floor(Fraction(K1 - 1 - a * qk, qk1)))
    # b c3 < r3 (strict)
    c3, r3 = qk1 * L3LO - pk1 * L2HI, a * (pk * L2HI - qk * L3LO)
    if c3 > 0:
        hi.append(ceil(Fraction(r3, c3)) - 1)
    else:
        lo.append(floor(Fraction(r3, c3)) + 1)
    # b c4 <= r4
    c4 = (pk1 * L2LO - qk1 * L3HI) * N
    r4 = a * (qk * L3HI - pk * L2LO) * N + n * D
    if c4 > 0:
        hi.append(floor(Fraction(r4, c4)))
    else:
        lo.append(ceil(Fraction(r4, c4)))
    return max(lo), min(hi)


class StripTooWide(ValueError):
    """No basis of consecutive convergents lists the strip in at most 1000 rows."""


def choose_basis(n: int, K1: int, c: Consts = C71):
    conv = convergents()
    best = None
    for k in range(len(conv) - 1):
        (pk, qk), (pk1, qk1) = conv[k], conv[k + 1]
        d = qk * pk1 - qk1 * pk
        assert d in (1, -1)
        basis = ((qk, pk), (qk1, pk1), d)
        lo, hi = a_range(basis, n, K1, c)
        if hi - lo > 1000:
            continue
        cost = (hi - lo + 1, sum(max(0, h - l + 1) for l, h in
                                 (b_range(basis, a, n, K1, c) for a in range(lo, hi + 1))))
        if best is None or cost < best[0]:
            best = (cost, k, basis)
        if qk > 1000 * K1:
            break
    if best is None:
        raise StripTooWide(f"the strip for m <= {n} is too wide: every basis has over 1000 rows")
    return best[1], best[2]


def kill_s(K: int, p: int, n: int) -> int:
    lam = p * L2LO - K * L3HI
    assert lam > 0, (K, p)
    s = 1
    while not n * D45 < 2**s * lam:
        s += 1
    return s


def kill_ok(K: int, s: int, n: int) -> bool:
    return s * (65**n - 41**n) < 24 * K * 41 ** (n - 1)


def generate(n: int):
    set_precision(400)
    check_logs()
    K1, a_bits, b_bits = k1_cert(n, Fraction(65, 41))
    k, basis = choose_basis(n, K1)
    (qk, pk), (qk1, pk1), d = basis
    alo, ahi = a_range(basis, n, K1)
    cases = []
    points = []
    for a in range(alo, ahi + 1):
        blo, bhi = b_range(basis, a, n, K1)
        cases.append((a, blo, bhi))
        for b in range(blo, bhi + 1):
            K, p = a * qk + b * qk1, a * pk + b * pk1
            assert in_region(K, p, n, K1), (a, b)
            s = kill_s(K, p, n)
            points.append((a, b, K, p, s, kill_ok(K, s, n)))
    return dict(n=n, K1=K1, k=k, basis=basis, arange=(alo, ahi), cases=cases, points=points)


def lean(g) -> str:
    n, K1 = g["n"], g["K1"]
    (qk, pk), (qk1, pk1), d = g["basis"]
    alo, ahi = g["arange"]
    pts = {(a, b): (K, p, s) for a, b, K, p, s, _ in g["points"]}
    out = []
    w = out.append
    w("import Cycles.MStrip")
    w("")
    w("/-!")
    w(f"# The strip for at most {n} runs (generated)")
    w("")
    w(f"Generated by `python3 -m cycles.lean_mcert --n {n}`; do not edit.")
    w("")
    w(f"`strip`: every integer point of the strip of `strip_ineqs` with `m ≤ {n}` and")
    w(f"`1 ≤ K < {K1}` (`K₁({n})`, `oddCount_lt`) is in `C`. In the basis")
    w(f"`(q, p) = ({qk}, {pk})`,")
    w(f"`({qk1}, {pk1})`")
    w(f"of convergents {g['k']} and {g['k'] + 1} of `log₂ 3`, the first coordinate `a` lies in")
    w(f"`[{alo}, {ahi}]` and for each `a` the second lies in a short interval (`linarith`).")
    w("")
    w(f"`C_kills`: each point `(K, p, s)` of `C` passes `kill` with `n = {n}`. `no_point` joins")
    w("the two.")
    w("-/")
    w("")
    w(f"namespace Cycles.MCert{n}")
    w("")
    w("open Terras")
    w("")
    w("/-- The points `(K, p)` of the strip, each with its kill certificate `s`. -/")
    w("def C : List (ℕ × ℕ × ℕ) := [")
    items = [f"  ({K}, {p}, {s})" for (K, p, s) in sorted(pts.values())]
    w(",\n".join(items) + "]")
    w("")
    w("theorem strip (K p : ℤ) (h1 : 1 ≤ K) (h2 : K < " + str(K1) + ")")
    w(f"    (h3 : K * {L3LO} <")
    w(f"      p * {L2HI})")
    w(f"    (h4 : p * {L2LO} * 2 ^ 71 ≤")
    w(f"      K * {L3HI} * 2 ^ 71 + {n} * 10 ^ 45) :")
    w("    ∃ c ∈ C, (c.1 : ℤ) = K ∧ (c.2.1 : ℤ) = p := by")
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
    for a, blo, bhi in g["cases"]:
        w(f"  · have hb1 : {blo} ≤ b := by linarith")
        w(f"    have hb2 : b ≤ {bhi} := by linarith")
        if blo > bhi:
            w("    omega")
            continue
        w("    interval_cases b")
        for b in range(blo, bhi + 1):
            K, p, s = pts[(a, b)]
            w(f"    · exact ⟨({K}, {p}, {s}),")
            w("        by decide +kernel, by norm_num, by norm_num⟩")
    w("")
    w(f"theorem C_kills : ∀ c ∈ C,")
    w(f"    c.1 * {L3HI} <")
    w(f"        c.2.1 * {L2LO} ∧")
    w(f"      {n} * 10 ^ 45 < 2 ^ c.2.2 * (c.2.1 * {L2LO} -")
    w(f"        c.1 * {L3HI}) ∧")
    w(f"      c.2.2 * (65 ^ {n} - 41 ^ {n}) < 24 * c.1 * 41 ^ ({n} - 1) := by")
    w("  decide +kernel")
    w("")
    w(f"/-- No cycle with at most {n} runs has its `(K, p)` in the strip with `1 ≤ K < K₁`. -/")
    w("theorem no_point {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)")
    w(f"    (hmin : ∀ i, x ≤ T^[i] x) (hn : runs p x ≤ {n}) (h1 : 1 ≤ oddCount p x)")
    w(f"    (h2 : oddCount p x < {K1})")
    w(f"    (h3 : oddCount p x * {L3LO} <")
    w(f"      p * {L2HI})")
    w(f"    (h4 : p * {L2LO} * 2 ^ 71 ≤")
    w(f"      oddCount p x * {L3HI} * 2 ^ 71 + {n} * 10 ^ 45) :")
    w("    False := by")
    w("  obtain ⟨c, hc, hcK, hcp⟩ := strip (oddCount p x) p (by exact_mod_cast h1)")
    w("    (by exact_mod_cast h2) (by exact_mod_cast h3) (by exact_mod_cast h4)")
    w("  obtain ⟨c0, c1, c2⟩ := C_kills c hc")
    w("  have hK : oddCount p x = c.1 := by exact_mod_cast hcK.symm")
    w("  have hpp : p = c.2.1 := by exact_mod_cast hcp.symm")
    w("  exact kill hx hp hper hmin hn hK hpp c0 c1 c2")
    w("")
    w(f"end Cycles.MCert{n}")
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=82, help="bound on the number of runs")
    ap.add_argument("--out", help="Lean file to write")
    args = ap.parse_args(argv)
    g = generate(args.n)
    (qk, pk), (qk1, pk1), d = g["basis"]
    print(f"n = {g['n']}, K1 = {g['K1']}")
    print(f"basis: convergents {g['k']}, {g['k'] + 1}: q = {qk}, {qk1}; a in {g['arange']}")
    print(f"b-cases: {sum(max(0, h - l + 1) for _, l, h in g['cases'])}")
    bad = 0
    for a, b, K, p, s, ok in g["points"]:
        lam = (p * L2LO - K * L3HI) / D45
        print(f"  a={a:>3} b={b:>3}  K={K:>22}  p={p:>22}  Lambda>{lam:.3e}  s={s:>3}  "
              f"{'killed' if ok else 'SURVIVES'}")
        bad += not ok
    print(f"{len(g['points'])} points, {bad} survive")
    if args.out:
        if bad:
            raise SystemExit("not writing: some points survive")
        open(args.out, "w").write(lean(g))
        print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
