/-
Copyright (c) 2026 Michael Musson. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: Michael Musson
-/
/-
Modified for jtauber/collatz (terras/Musson), from mmusson/collatz at commit f4f7e3d:
module names prefixed with `Musson.`; results about Collatz cycles and their imports removed
(kept: `farey_bound`, `farey_gap`, `GapBelow`, `gapBelow_of_farey`).
See terras/Musson/README.md.
-/
import Mathlib.Tactic

/-!
# Farey neighbours of `log₂ 3` and lower bounds for `2^L − 3^k`

If `p/q > log₂ 3 > p'/q'` are Farey neighbours, then no `3^k/2^L < 1` with `0 < k < q + q'` is
closer to `1` than `3^q/2^p`. This is the continued-fraction reduction used by Eliahou, proved
here in pure integer arithmetic. One Farey pair together with one large-number check therefore
gives a uniform gap `2^L ≤ 2^s (2^L − 3^k)` for all `0 < k < q + q'`, the property `GapBelow`.

A gap of the form `GapBelow K₁ 30` yields the hypothesis `TwoCircHyp` of `LinForm` on
`[10^5, K₁)`, and hence excludes 1- and 2-circuits with fewer than `K₁` odd steps and nontrivial
`T`-cycles with at most two odd runs and fewer than `K₁` odd steps. We prove `GapBelow 10781274 30`
from the pair `301994/190537 > log₂ 3 > 16785921/10590737`, with kernel-checked certificates.
Consequently, a nontrivial `T`-cycle with at most two odd runs needs at least `10781274` odd steps
and length at least `17087915`, Eliahou's bound. Larger instances are in `FareyStretch`.

The last section reduces the hypothesis `LinFormHyp` of `LinForm` to the range `k ≥ 10781274`,
since the range `[10^5, 10781274)` is proved here. Results in that section assume
`LinFormHyp 10781274 c μ`, which is not proved here. As in `RunsBridge`, `L` may be any period,
not necessarily minimal, and `oddRuns L x` and `oddSteps L x` count the chosen window.

## Main definitions

- `GapBelow K₁ s`: for all `0 < k < K₁` and `3^k < 2^L`, `2^L ≤ 2^s (2^L − 3^k)`.
- `TwoCircAt k`: the inequality of `TwoCircHyp` at a single `k`.

## Main results

- `farey_bound`, `farey_gap`: for Farey neighbours `p/q > log₂ 3 > p'/q'`, every `0 < k < q + q'`
  with `3^k < 2^L` satisfies `3^k 2^p ≤ 3^q 2^L`, hence `2^L (2^p − 3^q) ≤ 2^p (2^L − 3^k)`.
- `gapBelow_of_farey`: a Farey pair and the check `2^p ≤ 2^s (2^p − 3^q)` give
  `GapBelow (q + q') s`.
- `few_runs_cycle_trivial_of_gap`: under `GapBelow K₁ 30`, a positive `T`-cycle point with at most
  two odd runs and fewer than `K₁` odd steps is `1` or `2`.
- `gapBelow_10781274`: `GapBelow 10781274 30`.
- `few_runs_cycle_trivial_farey`: a positive `T`-cycle point with at most two odd runs and fewer
  than `10781274` odd steps is `1` or `2`.
- `period_ge_of_oddSteps`: a positive `T`-cycle with at least `10781274` odd steps has length at
  least `17087915`.
- `nontrivial_C_cycle_three_runs_farey`: a nontrivial `C`-cycle gives a `T`-cycle point whose
  window has either at least three odd runs, or at least `10781274` odd steps and length at least
  `17087915`.
- `linFormHyp_of_tail`: `LinFormHyp 10781274 c μ` implies `LinFormHyp 100000 c μ` for `c ≥ 30`.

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


/-! ### The Farey-neighbour lemma -/

/-- **Farey-neighbour lemma.** Let `p/q > log₂3 > p'/q'` be Farey
neighbours, in integer form: `p q' = p' q + 1`, `3^q < 2^p`, `2^{p'} < 3^{q'}`.  Then for every
`0 < k < q + q'` and every `L` with `3^k < 2^L` we have `3^k 2^p ≤ 3^q 2^L`, i.e.
`3^k/2^L ≤ 3^q/2^p`: no `3^k/2^L < 1` with `k < q + q'` is closer to `1` than `3^q/2^p`.
The proof writes `k = a q + b q'` and `L = a p + b p'`. -/
theorem farey_bound {p q p' q' k L : ℕ} (hdet : p * q' = p' * q + 1) (hA : 3^q < 2^p)
    (hB : 2^p' < 3^q') (hk0 : 0 < k) (hk : k < q + q') (hL : 3^k < 2^L) :
    3^k * 2^p ≤ 3^q * 2^L := by
  have hZ : (p:ℤ) * q' - p' * q = 1 := by
    have : ((p * q' : ℕ) : ℤ) = ((p' * q + 1 : ℕ) : ℤ) := by rw [hdet]
    push_cast at this; linarith
  set a : ℤ := L * q' - k * p' with ha
  set b : ℤ := p * k - q * L with hb
  have E1 : a * q + b * q' = k := by rw [ha, hb]; linear_combination (k:ℤ) * hZ
  have E2 : a * p + b * p' = L := by rw [ha, hb]; linear_combination (L:ℤ) * hZ
  have hq0 : (0:ℤ) ≤ q := by positivity
  have hq'0 : (0:ℤ) ≤ q' := by positivity
  rcases le_or_gt a 0 with ha0 | ha1 <;> rcases le_or_gt b 0 with hb0 | hb1
  · -- (i)
    exfalso
    have : (k:ℤ) ≤ 0 := by nlinarith
    omega
  · -- (iii) a ≤ 0, b ≥ 1
    exfalso
    obtain ⟨α, hα⟩ : ∃ α : ℕ, a = -(α:ℤ) := ⟨(-a).toNat, by omega⟩
    obtain ⟨β, hβ⟩ : ∃ β : ℕ, b = (β:ℤ) := ⟨b.toNat, by omega⟩
    have hβ1 : β ≠ 0 := by omega
    have N1 : k + α * q = β * q' := by
      have : (k:ℤ) + α * q = β * q' := by rw [hα, hβ] at E1; linarith
      exact_mod_cast this
    have N2 : L + α * p = β * p' := by
      have : (L:ℤ) + α * p = β * p' := by rw [hα, hβ] at E2; linarith
      exact_mod_cast this
    have e1 : 3^k * (3^q)^α = (3^q')^β := by
      rw [← pow_mul, ← pow_mul, ← pow_add, mul_comm q α, mul_comm q' β, N1]
    have e2 : 2^L * (2^p)^α = (2^p')^β := by
      rw [← pow_mul, ← pow_mul, ← pow_add, mul_comm p α, mul_comm p' β, N2]
    have i1 : (2^p')^β < (3^q')^β := Nat.pow_lt_pow_left hB hβ1
    have i2 : (3^q)^α ≤ (2^p)^α := Nat.pow_le_pow_left hA.le α
    have hApos : 0 < (3^q)^α := by positivity
    have : 2^L * (3^q)^α < 3^k * (3^q)^α := by
      calc 2^L * (3^q)^α ≤ 2^L * (2^p)^α := Nat.mul_le_mul_left _ i2
        _ = (2^p')^β := e2
        _ < (3^q')^β := i1
        _ = 3^k * (3^q)^α := e1.symm
    have := Nat.lt_of_mul_lt_mul_right this
    omega
  · -- (iv) a ≥ 1, b ≤ 0
    obtain ⟨γ, hγ⟩ : ∃ γ : ℕ, a = (γ:ℤ) + 1 := ⟨(a-1).toNat, by omega⟩
    obtain ⟨β, hβ⟩ : ∃ β : ℕ, b = -(β:ℤ) := ⟨(-b).toNat, by omega⟩
    have N1 : k + β * q' = (γ+1) * q := by
      have : (k:ℤ) + β * q' = (γ+1) * q := by rw [hγ, hβ] at E1; linarith
      exact_mod_cast this
    have N2 : L + β * p' = (γ+1) * p := by
      have : (L:ℤ) + β * p' = (γ+1) * p := by rw [hγ, hβ] at E2; linarith
      exact_mod_cast this
    have e1 : 3^k * (3^q')^β = 3^q * (3^q)^γ := by
      rw [← pow_mul, ← pow_mul, ← pow_add, ← pow_add, mul_comm q' β, N1]; ring_nf
    have e2 : 2^L * (2^p')^β = 2^p * (2^p)^γ := by
      rw [← pow_mul, ← pow_mul, ← pow_add, ← pow_add, mul_comm p' β, N2]; ring_nf
    have i1 : (3^q)^γ * (2^p')^β ≤ (2^p)^γ * (3^q')^β :=
      Nat.mul_le_mul (Nat.pow_le_pow_left hA.le γ) (Nat.pow_le_pow_left hB.le β)
    have hpos : 0 < (3^q')^β * (2^p')^β := by positivity
    apply Nat.le_of_mul_le_mul_right _ hpos
    calc 3^k * 2^p * ((3^q')^β * (2^p')^β)
        = (3^k * (3^q')^β) * 2^p * (2^p')^β := by ring
      _ = 3^q * 2^p * ((3^q)^γ * (2^p')^β) := by rw [e1]; ring
      _ ≤ 3^q * 2^p * ((2^p)^γ * (3^q')^β) := Nat.mul_le_mul_left _ i1
      _ = 3^q * (2^p * (2^p)^γ) * (3^q')^β := by ring
      _ = 3^q * (2^L * (2^p')^β) * (3^q')^β := by rw [e2]
      _ = 3^q * 2^L * ((3^q')^β * (2^p')^β) := by ring
  · -- (ii)
    exfalso
    have : (k:ℤ) ≥ q + q' := by nlinarith
    omega

/-- Under the hypotheses of `farey_bound`, `2^L (2^p − 3^q) ≤ 2^p (2^L − 3^k)` (both differences
are positive), that is, `1 − 3^k/2^L ≥ 1 − 3^q/2^p`. -/
theorem farey_gap {p q p' q' k L : ℕ} (hdet : p * q' = p' * q + 1) (hA : 3^q < 2^p)
    (hB : 2^p' < 3^q') (hk0 : 0 < k) (hk : k < q + q') (hL : 3^k < 2^L) :
    2^L * (2^p - 3^q) ≤ 2^p * (2^L - 3^k) := by
  have h := farey_bound hdet hA hB hk0 hk hL
  rw [Nat.mul_sub, Nat.mul_sub]
  have : 2^p * 3^k ≤ 2^L * 3^q := by linarith [mul_comm (3^k) (2^p), mul_comm (3^q) (2^L)]
  calc 2^L * 2^p - 2^L * 3^q ≤ 2^L * 2^p - 2^p * 3^k := Nat.sub_le_sub_left this _
    _ = 2^p * 2^L - 2^p * 3^k := by rw [mul_comm (2^L)]

/-! ### Uniform gaps from a Farey pair -/

/-- `GapBelow K1 s`: for all `0 < k < K1` and `L` with `3^k < 2^L`, `2^L ≤ 2^s (2^L − 3^k)`,
that is, `1 − 3^k/2^L ≥ 2^{-s}`. It is proved for concrete `K1` below. -/
def GapBelow (K1 s : ℕ) : Prop :=
  ∀ k L : ℕ, 0 < k → k < K1 → 3^k < 2^L → 2^L ≤ 2^s * (2^L - 3^k)

/-- One Farey pair and one large-number check give `GapBelow (q + q') s`. -/
theorem gapBelow_of_farey {p q p' q' s : ℕ} (hdet : p * q' = p' * q + 1) (hA : 3^q < 2^p)
    (hB : 2^p' < 3^q') (hgap : 2^p ≤ 2^s * (2^p - 3^q)) : GapBelow (q + q') s := by
  intro k L hk0 hk hL
  have G := farey_gap hdet hA hB hk0 hk hL
  have hP : 0 < 2^p := by positivity
  apply Nat.le_of_mul_le_mul_left _ hP
  calc 2^p * 2^L = 2^L * 2^p := mul_comm _ _
    _ ≤ 2^L * (2^s * (2^p - 3^q)) := Nat.mul_le_mul_left _ hgap
    _ = 2^s * (2^L * (2^p - 3^q)) := by ring
    _ ≤ 2^s * (2^p * (2^L - 3^k)) := Nat.mul_le_mul_left _ G
    _ = 2^p * (2^s * (2^L - 3^k)) := by ring

end Collatz
