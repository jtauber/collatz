import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Conditional implication in §6.4. The moving-lattice asymptotic itself
and the positive lower bound for its prefactor are hypotheses. -/
namespace OneBit.WalkRatio
open Filter Topology

noncomputable def scale (n : ℕ) : ℝ := n * Real.sqrt n

theorem shift (j : ℕ) :
    Tendsto (fun n : ℕ => scale (n+j) / scale n) atTop (𝓝 1) := by
  have t := (tendsto_natCast_div_add_atTop (j : ℝ)).inv₀ (by simp)
  have s : Tendsto (fun n : ℕ => ((n+j : ℕ) : ℝ) / n) atTop (𝓝 1) := by
    simpa only [Nat.cast_add, inv_div, inv_one] using t
  have r := s.mul s.sqrt
  simp only [Real.sqrt_one, mul_one] at r
  apply r.congr
  intro n
  simp only [scale, Real.sqrt_div (Nat.cast_nonneg _), div_mul_div_comm]

theorem cancel_phase (κ : ℝ) (n j K : ℕ) :
    Int.fract (j*κ-K+n*κ) = Int.fract (((n+j : ℕ) : ℝ)*κ) := by
  rw [show (j:ℝ)*κ-K+n*κ = ((n+j : ℕ) : ℝ)*κ-K by push_cast; ring]
  exact Int.fract_sub_natCast _ _

theorem unweight (X P : ℕ → ℝ) (u ε : ℝ) (pos : 0 < ε)
    (lo : ∀ n, ε ≤ P n)
    (err : Tendsto (fun n => X n - u*P n) atTop (𝓝 0)) :
    Tendsto (fun n => X n / P n) atTop (𝓝 u) := by
  have r : Tendsto (fun n => |X n-u*P n|/ε) atTop (𝓝 0) := by
    simpa using err.abs.div_const ε
  have b (n : ℕ) : |X n/P n-u| ≤ |X n-u*P n|/ε := by
    have h := pos.trans_le (lo n)
    rw [div_sub' h.ne', mul_comm (P n) u, abs_div, abs_of_pos h]
    exact div_le_div_of_nonneg_left (abs_nonneg _) pos (lo n)
  have h₁ := tendsto_const_nhds.sub r (a := u)
  have h₂ := tendsto_const_nhds.add r (a := u)
  simp only [sub_zero] at h₁
  simp only [add_zero] at h₂
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le h₁ h₂
    (fun n => sub_le_iff_le_add.mpr (neg_le_sub_iff_le_add.mp (abs_le.mp (b n)).1))
    (fun n => (sub_le_iff_le_add'.mp (abs_le.mp (b n)).2))

/-- The fixed-prefix ratio in remaining time n, conditional on the
scaled o(1) version of (11) at the prefix height and at zero. -/
theorem fixed_prefix (H : ℕ → ℝ → ℝ) (κ : ℝ) (P : ℝ → ℝ)
    (j K : ℕ) (u ε : ℝ) (pos : 0 < ε) (lo : ∀ t, ε ≤ P (Int.fract t))
    (num : Tendsto (fun n : ℕ => scale n * H n (j*κ-K) -
        u * P (Int.fract (j*κ-K+n*κ))) atTop (𝓝 0))
    (den : Tendsto (fun n : ℕ => scale n * H n 0 -
        P (Int.fract (n*κ))) atTop (𝓝 0)) :
    Tendsto (fun n : ℕ => H n (j*κ-K) / H (n+j) 0) atTop (𝓝 u) := by
  let R (n : ℕ) := P (Int.fract (((n+j : ℕ) : ℝ)*κ))
  have lr (n : ℕ) : ε ≤ R n := lo _
  simp only [cancel_phase] at num
  have a := unweight _ R u ε pos lr num
  have d := unweight (fun n => scale (n+j)*H (n+j) 0) R 1 ε pos lr
    (by simpa only [one_mul, Function.comp_def, R] using den.comp (tendsto_add_atTop_nat j))
  have t := (a.div d one_ne_zero).mul (shift j)
  rw [div_one, mul_one] at t
  apply t.congr'
  filter_upwards [eventually_gt_atTop 0] with n hn
  have hp : R n ≠ 0 := (pos.trans_le (lr n)).ne'
  have sn : scale n ≠ 0 := by unfold scale; positivity
  have sj : scale (n+j) ≠ 0 := by unfold scale; positivity
  simp only [Pi.div_apply, div_div_div_cancel_right₀ hp]
  by_cases hd : H (n+j) 0 = 0
  · simp [hd]
  · field_simp

#print axioms fixed_prefix
end OneBit.WalkRatio
