import Mathlib

/-!
# log 2 and log 3 to thirty decimals

`log 2 = -log (8/9) - 2 log (3/4)` and `log 3 = -2 log (8/9) - 3 log (3/4)`, and Mathlib's
`Real.abs_log_sub_add_sum_range_le` bounds `log (1 - x)` by its Taylor polynomial. With
`x = 1/9` (33 terms) and `x = 1/4` (52 terms) the error is below `10⁻³¹`, and `norm_num`
evaluates both polynomials exactly.

The Farey step for Barina's bound needs the logs to about `2.7 · 10⁻²³`. `log_two_three_45`
gives them to `10⁻⁴⁵` (49 and 78 terms), for the m-cycle certificates.
-/

namespace Cycles

open Real Finset

/-- Both sides of `log (1 - x)`, for `0 ≤ x < 1`, from its first `n` Taylor terms. -/
lemma log_one_sub_near {x : ℝ} (h0 : 0 ≤ x) (h1 : x < 1) (n : ℕ) :
    -(∑ i ∈ range n, x ^ (i + 1) / (i + 1)) - x ^ (n + 1) / (1 - x) ≤ log (1 - x) ∧
      log (1 - x) ≤ -(∑ i ∈ range n, x ^ (i + 1) / (i + 1)) + x ^ (n + 1) / (1 - x) := by
  have h := abs_log_sub_add_sum_range_le (show |x| < 1 by rw [abs_of_nonneg h0]; exact h1) n
  rw [abs_of_nonneg h0] at h
  constructor <;> linarith [(abs_le.mp h).1, (abs_le.mp h).2]

lemma log_eight_ninths : log (8 / 9) = 3 * log 2 - 2 * log 3 := by
  rw [log_div (by norm_num) (by norm_num), show (8 : ℝ) = 2 ^ 3 by norm_num,
    show (9 : ℝ) = 3 ^ 2 by norm_num, log_pow, log_pow]
  push_cast; ring

lemma log_three_quarters : log (3 / 4) = log 3 - 2 * log 2 := by
  rw [log_div (by norm_num) (by norm_num), show (4 : ℝ) = 2 ^ 2 by norm_num, log_pow]
  push_cast; ring

lemma log_two_three_near :
    (693147180559945309417232121458 / 10 ^ 30 : ℝ) < log 2 ∧
      log 2 < 693147180559945309417232121459 / 10 ^ 30 ∧
      (1098612288668109691395245236922 / 10 ^ 30 : ℝ) < log 3 ∧
      log 3 < 1098612288668109691395245236923 / 10 ^ 30 := by
  obtain ⟨u1, u2⟩ := log_one_sub_near (x := 1 / 9) (by norm_num) (by norm_num) 33
  obtain ⟨v1, v2⟩ := log_one_sub_near (x := 1 / 4) (by norm_num) (by norm_num) 52
  rw [show (1 : ℝ) - 1 / 9 = 8 / 9 by norm_num, log_eight_ninths] at u1 u2
  rw [show (1 : ℝ) - 1 / 4 = 3 / 4 by norm_num, log_three_quarters] at v1 v2
  simp only [sum_range_succ, sum_range_zero] at u1 u2 v1 v2
  norm_num at u1 u2 v1 v2
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- log 2 and log 3 to 45 decimals, for the m-cycle certificates (`Cycles/MStrip.lean`):
49 terms at `x = 1/9` and 78 at `x = 1/4` leave an error below `3 · 10⁻⁴⁷`. -/
lemma log_two_three_45 :
    (693147180559945309417232121458176568075500134 / 10 ^ 45 : ℝ) < log 2 ∧
      log 2 < 693147180559945309417232121458176568075500135 / 10 ^ 45 ∧
      (1098612288668109691395245236922525704647490557 / 10 ^ 45 : ℝ) < log 3 ∧
      log 3 < 1098612288668109691395245236922525704647490558 / 10 ^ 45 := by
  obtain ⟨u1, u2⟩ := log_one_sub_near (x := 1 / 9) (by norm_num) (by norm_num) 49
  obtain ⟨v1, v2⟩ := log_one_sub_near (x := 1 / 4) (by norm_num) (by norm_num) 78
  rw [show (1 : ℝ) - 1 / 9 = 8 / 9 by norm_num, log_eight_ninths] at u1 u2
  rw [show (1 : ℝ) - 1 / 4 = 3 / 4 by norm_num, log_three_quarters] at v1 v2
  simp only [sum_range_succ, sum_range_zero] at u1 u2 v1 v2
  norm_num at u1 u2 v1 v2
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

/-- log 2 and log 3 to 55 decimals, for the m-cycle certificate at `2^77`
(`Cycles/HCert101At77.lean`, `Cycles/Hercher.lean`): 60 terms at `x = 1/9` and 96 at
`x = 1/4`. -/
lemma log_two_three_55 :
    (6931471805599453094172321214581765680755001343602552541 / 10 ^ 55 : ℝ) < log 2 ∧
      log 2 < 6931471805599453094172321214581765680755001343602552542 / 10 ^ 55 ∧
      (10986122886681096913952452369225257046474905578227494517 / 10 ^ 55 : ℝ) < log 3 ∧
      log 3 < 10986122886681096913952452369225257046474905578227494518 / 10 ^ 55 := by
  obtain ⟨u1, u2⟩ := log_one_sub_near (x := 1 / 9) (by norm_num) (by norm_num) 60
  obtain ⟨v1, v2⟩ := log_one_sub_near (x := 1 / 4) (by norm_num) (by norm_num) 96
  rw [show (1 : ℝ) - 1 / 9 = 8 / 9 by norm_num, log_eight_ninths] at u1 u2
  rw [show (1 : ℝ) - 1 / 4 = 3 / 4 by norm_num, log_three_quarters] at v1 v2
  simp only [sum_range_succ, sum_range_zero] at u1 u2 v1 v2
  norm_num at u1 u2 v1 v2
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

end Cycles
