import FullBounds

/-!
# The theorems claimed in the paper

This file restates, from scratch, the theorems claimed in `paper/runs.md` and proves each one by
the corresponding theorem in `collaboration/`. Lean accepts it only if the statements below are
exactly what the library proves. It then prints the definitions the statements rest on and the
axioms each proof uses.

Read the statements against these definitions (printed below):

* `Terras.T n = if n % 2 = 0 then n / 2 else (3 * n + 1) / 2`, the shortcut Collatz map;
* `Cycles.runs t y`, the number of steps among the first `t` from `y` that go from an even value
  to an odd one. For a cycle of period `p`, `runs p x` is its number of runs (maximal blocks of
  odd values).

A cycle is a positive `x` with `T^[p] x = x` for some `p > 0`; the hypothesis `hnt` says that it
is not the trivial cycle through 1.

Theorems 1 and 2 use five four-run caps proved in Lean by `duyvt6663/collatz` (commit 759ef7f,
MIT licence), copied into `collaboration/RiseSource/`. Theorems 3 and 4 use none of that code:
every cap in their proofs is proved in this repository.
-/

open Terras Cycles

namespace Statements

/-- **Theorem 1.** Every nontrivial Collatz cycle has at least 98 runs.
No hypothesis: the only verification it uses, that every `n < 2^38` reaches 1, is proved in Lean
(`Cycles.reach_38`). -/
theorem runs_ge_98 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x :=
  Suffix.runs_ge_98_at_38 hx hp hc hnt

/-- **Theorem 2.** If every `m` with `1 ≤ m ≤ 2^71 - 1` reaches 1, as Barina's computation
reports, then every nontrivial Collatz cycle has at least 141 runs. -/
theorem runs_ge_141 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  Suffix.runs_ge_141_at_71 hx hp hc hreach hnt

/-- **Theorem 3**, first part. Theorem 1 with 94 in place of 98, from this repository's own caps
alone: the proof uses no file from `RiseSource/`. -/
theorem runs_ge_94 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 94 ≤ runs p x :=
  Suffix.runs_ge_94_of_five74 Five74Cert.five74 hx hp hc hnt

/-- **Theorem 3**, second part. Theorem 2 with 137 in place of 141, from this repository's own
caps alone. -/
theorem runs_ge_137 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 137 ≤ runs p x :=
  Suffix.runs_ge_137_of_five74 Five74Cert.five74 hx hp hc hreach hnt

end Statements

/-! The definitions, as Lean holds them. `runs` is defined by recursion, so its two defining
equations are stated and checked by `rfl` instead of printed. -/
#print Terras.T
#print Cycles.enters
example (y : ℕ) : runs 0 y = 0 := rfl
example (t y : ℕ) : runs (t + 1) y = runs t y + enters (T^[t] y) := rfl

#print axioms Statements.runs_ge_98
#print axioms Statements.runs_ge_141
#print axioms Statements.runs_ge_94
#print axioms Statements.runs_ge_137
