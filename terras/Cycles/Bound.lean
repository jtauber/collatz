import Cycles.Run
import Cycles.Logs

/-!
# The cycle bound at Barina's 2^71

A nontrivial cycle of `T` with length `p` and `K` odd members satisfies
`K log 3 < p log 2` (from `2^p x = 3^K x + g` with `g > 0`) and, by `window_three_quarters`,
`p log 2 ≤ K (log 3 + 1 / (4 X0))`. So `p / K` lies strictly between the Farey neighbours

  `a / b = 103768467013 / 65470613321 < log₂ 3`  and  `c / d = 10439860591 / 6586818670`,

with `b c - a d = 1`, and any fraction strictly between Farey neighbours has denominator at
least `b + d` and numerator at least `a + c` (`farey`).
-/

namespace Cycles

open Terras Real

/-- A fraction `N / K` strictly between `a / b` and `c / d`, where `b c - a d = 1`, has
`K ≥ b + d` and `N ≥ a + c`: `K = b (c K - d N) + d (b N - a K)`. -/
theorem farey {a b c d K N : ℕ} (hdet : b * c = a * d + 1) (h1 : a * K < b * N)
    (h2 : d * N < c * K) : b + d ≤ K ∧ a + c ≤ N := by
  have e1 := Nat.mul_le_mul_left d (Nat.succ_le_of_lt h1)
  have e2 := Nat.mul_le_mul_left b (Nat.succ_le_of_lt h2)
  have e3 := Nat.mul_le_mul_left c (Nat.succ_le_of_lt h1)
  have e4 := Nat.mul_le_mul_left a (Nat.succ_le_of_lt h2)
  have hK := congrArg (· * K) hdet
  have hN := congrArg (· * N) hdet
  constructor <;> nlinarith

lemma oddCount_le_gOf (t n : ℕ) : oddCount t n ≤ gOf t n := by
  induction t with
  | zero => simp [gOf]
  | succ t ih =>
    rw [oddCount_succ, gOf_succ]
    have := Nat.one_le_two_pow (n := t)
    split_ifs with h <;> omega

/-- **Cycle bound.** Assume every `m ≤ 2^71 - 1` reaches 1 (Barina's verification). Then every
nontrivial cycle of the shortcut map `T` has at least `72,057,431,991` odd members and length
at least `114,208,327,604`. -/
theorem cycle_bound {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    72057431991 ≤ oddCount p x ∧ 114208327604 ≤ p := by
  have hw := window_three_quarters hx hp hcyc hreach hnt
  set K := oddCount p x
  set E : ℝ := ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 71 - 1 : ℕ) : ℝ)) with hE
  have hEv : E = 1 / (4 * 2361183241434822606847) := by rw [hE]; norm_num
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have hl2 : 0 < log 2 := by linarith
  have hpR : (0 : ℝ) < p := by exact_mod_cast hp
  -- K ≥ 1, else the window says p log 2 ≤ 0
  have hK : 0 < K := by
    rcases Nat.eq_zero_or_pos K with h | h
    · rw [h] at hw
      simp only [Nat.cast_zero, zero_mul] at hw
      nlinarith
    · exact h
  have hKR : (0 : ℝ) < K := by exact_mod_cast hK
  -- 3^K < 2^p, from 2^p x = 3^K x + g with g ≥ K ≥ 1
  have hlt : 3 ^ K < 2 ^ p := by
    have ha : 2 ^ p * x = 3 ^ K * x + gOf p x := by
      have := affine x p
      rwa [hcyc] at this
    have hg : K ≤ gOf p x := oddCount_le_gOf p x
    have : 3 ^ K * x < 2 ^ p * x := by omega
    exact Nat.lt_of_mul_lt_mul_right this
  have hlog : (K : ℝ) * log 3 < p * log 2 := by
    have := log_lt_log (by positivity) (show ((3 : ℝ) ^ K) < 2 ^ p by exact_mod_cast hlt)
    rwa [log_pow, log_pow] at this
  -- the two Farey inequalities, in ℝ
  have hA : (103768467013 : ℝ) * log 2 < 65470613321 * log 3 := by linarith
  have hB : (6586818670 : ℝ) * (log 3 + E) < 10439860591 * log 2 := by rw [hEv]; linarith
  have h1 : 103768467013 * K < 65470613321 * p := by
    have : (103768467013 : ℝ) * K < 65470613321 * p := by
      nlinarith [mul_lt_mul_of_pos_left hA hKR,
        mul_lt_mul_of_pos_left hlog (show (0 : ℝ) < 65470613321 by norm_num)]
    exact_mod_cast this
  have h2 : 6586818670 * p < 10439860591 * K := by
    have : (6586818670 : ℝ) * p < 10439860591 * K := by
      nlinarith [mul_lt_mul_of_pos_left hB hKR,
        mul_le_mul_of_nonneg_left hw (show (0 : ℝ) ≤ 6586818670 by norm_num)]
    exact_mod_cast this
  have := farey (by norm_num) h1 h2
  omega

end Cycles
