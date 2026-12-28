import Terras.Counting

/-!
# Terras's theorem, part 3: almost every residue class shrinks within k steps

Call r < 2^k *bad* if 2^k ≤ 3^(oddCount k r): the first k steps of r need not
make the number smaller.  Weighting each residue by (√3)^(oddCount k r), which
is ≥ (√2)^k on bad residues, the generating function gives

  #bad(k) ≤ ((1 + √3) / √2)^k,   so   #bad(k) / 2^k ≤ ρ^k,   ρ = (1+√3)/(2√2) ≈ 0.966.
-/

namespace Terras

open Finset Real

/-- The number of residues `r < 2^k` with `2^k ≤ 3^(oddCount k r)`. -/
def badCount (k : ℕ) : ℕ := #{r ∈ range (2 ^ k) | 2 ^ k ≤ 3 ^ oddCount k r}

/-- The decay rate `ρ = (1 + √3) / (2 √2)`. -/
noncomputable def ρ : ℝ := (1 + √3) / (2 * √2)

lemma ρ_pos : 0 < ρ := by unfold ρ; positivity

lemma ρ_lt_one : ρ < 1 := by
  have h3 := sq_sqrt (show (0 : ℝ) ≤ 3 by norm_num)
  have h2 := sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  have s3 := sqrt_nonneg 3
  have s2 := sqrt_nonneg 2
  have hlt3 : √3 < 2 := by nlinarith
  have hpos : 0 < 2 * √2 := by positivity
  rw [ρ, div_lt_one hpos]
  -- (1 + √3)^2 = 4 + 2√3 < 8 = (2√2)^2
  nlinarith

lemma sqrt_two_pow_le {k j : ℕ} (h : 2 ^ k ≤ 3 ^ j) : √2 ^ k ≤ √3 ^ j := by
  rw [← pow_le_pow_iff_left₀ (by positivity) (by positivity) two_ne_zero, ← pow_mul, ← pow_mul,
    mul_comm k, mul_comm j, pow_mul, pow_mul, sq_sqrt (by norm_num), sq_sqrt (by norm_num)]
  exact_mod_cast h

theorem badCount_le (k : ℕ) : (badCount k : ℝ) ≤ ((1 + √3) / √2) ^ k := by
  rw [div_pow, le_div_iff₀ (by positivity), ← sum_pow_oddCount, badCount, card_filter,
    Nat.cast_sum, sum_mul]
  refine sum_le_sum fun r _ => ?_
  split_ifs with h
  · simpa using sqrt_two_pow_le h
  · simp only [Nat.cast_zero, zero_mul]; positivity

/-- **The fraction of bad residues decays geometrically.** -/
theorem badCount_div_le (k : ℕ) : (badCount k : ℝ) / 2 ^ k ≤ ρ ^ k := by
  rw [div_le_iff₀ (by positivity), ρ, div_pow, mul_pow, div_mul_eq_mul_div,
    le_div_iff₀ (by positivity)]
  have := badCount_le k
  rw [div_pow, le_div_iff₀ (by positivity)] at this
  calc (badCount k : ℝ) * (2 ^ k * √2 ^ k) = (badCount k * √2 ^ k) * 2 ^ k := by ring
    _ ≤ (1 + √3) ^ k * 2 ^ k := by gcongr
    _ = _ := by ring

end Terras
