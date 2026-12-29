/-
Copyright (c) 2026 Michael Musson. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Michael Musson
-/
/-
Modified for jtauber/collatz (terras/Musson), from mmusson/collatz at commit f4f7e3d:
module names prefixed with `Musson.`; results about Collatz cycles and their imports removed
(kept: `two_pow_lt_of_br_half`, `K1big`, `gapBelow_K1big`).
See terras/Musson/README.md.
-/
import Musson.FareyBigChain

/-!
# A uniform gap for `2^L − 3^k` up to `k ≈ 3.15 · 10^50`

Let `p/q > log₂ 3 > p'/q'` be the consecutive convergents with
`q = 28501018847354252707686303092101337128713039628155` and
`q' = 286560769313560287561459075090682347932648071786258`, and let
`K1big = q + q' = 315061788160914540269145378182783685061361111414413`. The signs of `3^q − 2^p`
and `3^{q'} − 2^{p'}`, and the gap `1 − 3^q/2^p ≥ 2^{-170}`, follow from the certified brackets
of `FareyBigChain`; no power `3^q` is ever evaluated. By the Farey-neighbour lemma of `Farey`,
this gives `GapBelow K1big 170`.

We then extend the consequences of `Farey` to any `GapBelow K₁ s` with `s ≤ 20000`. In
particular, 1-circuits with `k < K1big` and 2-circuits with `k₁ + k₂ < K1big` are trivial, and a
positive `T`-cycle point with at most two odd runs and fewer than `K1big` odd steps is `1` or `2`.
With the run bounds of `RunsWindow`, the odd minimum of a cycle has at least `18` odd runs unless
`k ≥ K1big`, and at least `29` odd runs unless `k < 225644606` or `k ≥ K1big`.

## Main definitions

- `K1big`: the number `315061788160914540269145378182783685061361111414413`.

## Main results

- `gapBelow_K1big`: `GapBelow K1big 170`.
- `few_runs_cycle_trivial_of_lt_K1big`: a positive `T`-cycle point with at most two odd runs and
  fewer than `K1big` odd steps is `1` or `2`.
- `nontrivial_C_cycle_three_runs_K1big`: the corresponding statement for `C`-cycles.
- `runs_ge_18_K1big`, `runs_ge_29_K1big`: run bounds for the odd minimum of a `T`-cycle.
- `state_of_the_art_runs_K1big`, `state_of_the_art_runs_minimalPeriod_K1big`: these run bounds
  for nontrivial `C`-cycles, for any period and for the minimal period.

## References

- S. Eliahou, *The 3x+1 problem: new lower bounds on nontrivial cycle lengths*, Discrete Math.
  118 (1993), 45–56.
- R. P. Steiner, *A theorem on the Syracuse problem*, in Proc. 7th Manitoba Conference on
  Numerical Mathematics and Computing (1977), 553–559.
- J. L. Simons, *On the nonexistence of 2-cycles for the 3x+1 problem*, Math. Comp. 74 (2005),
  1565–1572.
- J. L. Simons, B. M. M. de Weger, *Theoretical and computational bounds for m-cycles of the
  3n+1 problem*, Acta Arith. 117 (2005), 51–70.
-/

namespace Collatz


/-! ### The gap at `K1big` -/

/-- A bracket for `R q (p + 1)` with lower end `> 1/2` gives `2^p < 3^q`. -/
theorem two_pow_lt_of_br_half {P A B q p : ℕ} (h : Br P A B q (p+1)) (hA : 2^P < 2*A) :
    2^p < 3^q := by
  have hA' : (2:ℚ)^P < 2*A := by exact_mod_cast hA
  have hD : (0:ℚ) < 2^P := by positivity
  have h1 : (1:ℚ)/2 < R q (p+1) := by
    refine lt_of_lt_of_le ?_ h.1
    rw [div_lt_div_iff₀ (by norm_num) hD]; linarith
  rw [R_def, pow_succ, div_lt_div_iff₀ (by norm_num) (by positivity)] at h1
  have : (2:ℚ)^p < 3^q := by nlinarith
  exact_mod_cast this

/-- The sum `q + q'` of the denominators of the two last certified convergents of `log₂ 3`. It is
an `abbrev` so that numeric tactics see the literal. -/
abbrev K1big : ℕ := 315061788160914540269145378182783685061361111414413

/-- `GapBelow K1big 170`: for `0 < k < K1big` and `3^k < 2^L`, `2^L ≤ 2^170 (2^L − 3^k)`. -/
theorem gapBelow_K1big : GapBelow K1big 170 := by
  have h := gapBelow_of_farey big_det (three_pow_lt_of_br big_above big_hB)
    (two_pow_lt_of_br big_below big_hA) (gap_of_br big_above big_hs)
  rw [big_K1] at h
  exact h

end Collatz
