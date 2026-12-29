/-
Copyright (c) 2026 Michael Musson. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Michael Musson
-/
/-
Modified for jtauber/collatz (terras/Musson), from mmusson/collatz at commit f4f7e3d:
module names prefixed with `Musson.`; results about Collatz cycles and their imports removed
(kept: `IrrMeasHyp`, `linFormHyp_of_irrMeas`, `linFormHyp_mono_c`, `linFormHyp_mono_K`).
See terras/Musson/README.md.
-/
import Musson.LinForm
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.Complex.ExponentialBounds

/-!
# Irrationality measures of `log 3 / log 2` and cycles with few odd runs

In this file we define the hypothesis `IrrMeasHyp μ Q0`, an irrationality measure `μ` of
`log 3 / log 2` valid for denominators `q ≥ Q0`, and show that it implies the linear-form bound
`2^L ≤ 4 k^{μ-1} (2^L - 3^k)` for `k ≥ Q0` and `3^k < 2^L`. Combined with the gap estimate for
`k` below `225644606`, any polynomial irrationality measure with an explicit threshold
`Q0 ≤ 225644606` excludes nontrivial positive `T`-cycles with at most two odd runs, for every
number `k` of odd steps. This recovers the theorems of Steiner (one run) and Simons (two runs).

The hypothesis `IrrMeasHyp` is a definition, not an axiom; results that take it as a hypothesis
are conditional on it. An unconditional instance with `μ = 59` and `Q0 = 2^167` is proved in
`PadeCheb`; note that `IrrMeasHyp μ Q0` is false for every `μ` when `Q0 ≤ 1`.

## Main definitions

- `IrrMeasHyp μ Q0`: `|log 3 / log 2 - p/q| ≥ q^{-μ}` for all `p` and all `q ≥ max Q0 1`.

## Main results

- `linFormHyp_of_irrMeas`: `IrrMeasHyp μ Q0 → LinFormHyp Q0 2 (μ - 1)` for `μ, Q0 ≥ 1`.
- `linFormHyp_mono_c`, `linFormHyp_mono_K`: monotonicity of `LinFormHyp`.
- `few_runs_cycle_trivial_of_irrMeas`: if `IrrMeasHyp μ Q0` with `1 ≤ Q0 ≤ 225644606` and
  `8 (30 + 17 (μ - 1) + 2) ≤ 2^16`, every point of a positive `T`-cycle with at most two odd runs
  is `1` or `2`.
- `state_of_the_art_of_irrMeas`: under the same hypotheses, the minimal odd point of every
  nontrivial `C`-cycle has at least three odd runs, in addition to the known bounds.
- `not_irrMeasHyp_1_1`: `IrrMeasHyp 1 1` is false.

## References

- G. Rhin, *Approximants de Padé et mesures effectives d'irrationalité*, Séminaire de Théorie des
  Nombres, Paris 1985–86, Progr. Math. 71, Birkhäuser (1987), 155–164.
- Q. Wu, L. Wang, *On the irrationality measure of log 3*, J. Number Theory 142 (2014), 264–273.
  (This concerns `log 3`, not `log 3 / log 2`.)
- R. P. Steiner, *A theorem on the Syracuse problem*, Proc. 7th Manitoba Conf. Numer. Math.
  (1977), 553–559.
- J. L. Simons, *On the nonexistence of 2-cycles for the 3x+1 problem*, Math. Comp. 74 (2005),
  1565–1572.
-/
namespace Collatz

/-! ### The irrationality-measure hypothesis -/

/-- An irrationality measure `μ` of `log 3 / log 2` from `Q0` on: for all `p` and all `q ≥ Q0`
with `q ≥ 1`, `1/q^μ ≤ |log 3 / log 2 − p/q|`. This is false for every `μ` when `Q0 ≤ 1`. -/
def IrrMeasHyp (μ Q0 : ℕ) : Prop :=
  ∀ p q : ℕ, Q0 ≤ q → 0 < q → 1 / (q:ℝ)^μ ≤ |Real.log 3 / Real.log 2 - (p:ℝ)/q|

/-! ### From irrationality measures to linear forms -/

/-- An irrationality measure `μ ≥ 1` from `Q0 ≥ 1` gives the integer linear-form bound
`2^L ≤ 2^2 k^{μ−1} (2^L − 3^k)` for `k ≥ Q0`, `3^k < 2^L`. -/
theorem linFormHyp_of_irrMeas {μ Q0 : ℕ} (hμ : 1 ≤ μ) (hQ : 1 ≤ Q0) (h : IrrMeasHyp μ Q0) :
    LinFormHyp Q0 2 (μ-1) := by
  intro k L hk hL
  have hk1 : 1 ≤ k := le_trans hQ hk
  have hkr : (1:ℝ) ≤ k := by exact_mod_cast hk1
  have hkpos : (0:ℝ) < k := by linarith
  set l2 := Real.log 2 with hl2def
  set l3 := Real.log 3 with hl3def
  have hl2 : 0 < l2 := Real.log_pos (by norm_num)
  have hl2' : 1/2 < l2 := by have := Real.log_two_gt_d9; linarith
  set A : ℝ := (2:ℝ)^L with hAdef
  set B : ℝ := (3:ℝ)^k with hBdef
  have hBpos : 0 < B := by positivity
  have hAB : B < A := by
    have : ((3^k:ℕ):ℝ) < ((2^L:ℕ):ℝ) := by exact_mod_cast hL
    push_cast at this; exact this
  have hlogA : Real.log A = L * l2 := Real.log_pow _ _
  have hlogB : Real.log B = k * l3 := Real.log_pow _ _
  have hlog : k * l3 < L * l2 := by
    rw [← hlogA, ← hlogB]; exact Real.log_lt_log hBpos hAB
  set t := L * l2 - k * l3 with htdef
  have htpos : 0 < t := by linarith
  have hexp : B * Real.exp t = A := by
    rw [htdef, Real.exp_sub, ← hlogA, ← hlogB, Real.exp_log hBpos,
      Real.exp_log (by linarith)]
    field_simp
  have h1t : B * (1 + t) ≤ A := by
    rw [← hexp]
    exact mul_le_mul_of_nonneg_left (by linarith [Real.add_one_le_exp t]) hBpos.le
  -- irrationality measure
  have hi := h L k hk (by omega)
  have habs : |l3 / l2 - (L:ℝ) / k| = t / (k * l2) := by
    have : l3 / l2 - (L:ℝ) / k = -(t / (k * l2)) := by
      rw [htdef]; field_simp; ring
    rw [this, abs_neg, abs_of_pos (by positivity)]
  rw [habs] at hi
  set K : ℝ := (k:ℝ)^(μ-1) with hKdef
  have hK1 : 1 ≤ K := one_le_pow₀ hkr
  have hkμ : (k:ℝ)^μ = k * K := by
    rw [hKdef, ← pow_succ']; congr 1; omega
  rw [hkμ, div_le_div_iff₀ (by positivity) (by positivity)] at hi
  have htK : l2 ≤ t * K := by nlinarith
  have hkey : 1 + t ≤ 4 * K * t := by
    rcases le_or_gt t 1 with h1 | h1 <;> nlinarith
  have hfin : A ≤ 4 * K * (A - B) := by
    have h2 : A * (1 + t) ≤ 4 * K * (A - B) * (1 + t) := by nlinarith
    exact le_of_mul_le_mul_right h2 (by linarith)
  have : ((2^L : ℕ) : ℝ) ≤ ((2^2 * k^(μ-1) * (2^L - 3^k) : ℕ) : ℝ) := by
    rw [Nat.cast_mul, Nat.cast_sub hL.le]; push_cast
    rw [← hAdef, ← hBdef, ← hKdef]; linarith
  exact_mod_cast this

/-- `LinFormHyp` is monotone in the constant `c`. -/
theorem linFormHyp_mono_c {K0 c c' μ : ℕ} (hc : c ≤ c') (H : LinFormHyp K0 c μ) :
    LinFormHyp K0 c' μ := by
  intro k L hk hL
  calc 2^L ≤ 2^c * k^μ * (2^L - 3^k) := H k L hk hL
    _ ≤ 2^c' * k^μ * (2^L - 3^k) := by
      gcongr

/-- `LinFormHyp` is monotone (upward) in the threshold `K0`. -/
theorem linFormHyp_mono_K {K0 K1 c μ : ℕ} (hK : K0 ≤ K1) (H : LinFormHyp K0 c μ) :
    LinFormHyp K1 c μ := fun k L hk hL => H k L (le_trans hK hk) hL

end Collatz
