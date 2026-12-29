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

/-- **The Farey step.** A nontrivial cycle with the window `p log 2 ≤ K (log 3 + E)`, and Farey
neighbours `a / b < log₂ 3` and `c / d > log₂ 3 + E / log 2` (`b c - a d = 1`), has
`K ≥ b + d` odd members and length `p ≥ a + c`. -/
theorem bound_of_window {x p a b c d : ℕ} {E : ℝ} (hp : 0 < p) (hcyc : T^[p] x = x)
    (hw : (p : ℝ) * log 2 ≤ oddCount p x * (log 3 + E)) (hdet : b * c = a * d + 1)
    (hA : (a : ℝ) * log 2 < b * log 3) (hB : (d : ℝ) * (log 3 + E) < c * log 2) :
    b + d ≤ oddCount p x ∧ a + c ≤ p := by
  set K := oddCount p x
  have hl2 : 0 < log 2 := log_pos (by norm_num)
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
  -- the two Farey inequalities
  have hb : (0 : ℝ) < b := by
    have : 0 < b := Nat.pos_of_ne_zero (by rintro rfl; omega)
    exact_mod_cast this
  have h1 : a * K < b * p := by
    have : (a : ℝ) * K < b * p := by
      nlinarith [mul_lt_mul_of_pos_left hA hKR, mul_lt_mul_of_pos_left hlog hb]
    exact_mod_cast this
  have h2 : d * p < c * K := by
    have : (d : ℝ) * p < c * K := by
      nlinarith [mul_lt_mul_of_pos_left hB hKR,
        mul_le_mul_of_nonneg_left hw (Nat.cast_nonneg (α := ℝ) d)]
    exact_mod_cast this
  exact farey hdet h1 h2

/-- **Cycle bound.** Assume every `m ≤ 2^71 - 1` reaches 1 (Barina's verification). Then every
nontrivial cycle of the shortcut map `T` has at least `72,057,431,991` odd members and length
at least `114,208,327,604`. -/
theorem cycle_bound {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2 ^ 71 - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    72057431991 ≤ oddCount p x ∧ 114208327604 ≤ p := by
  have hw := window_three_quarters hx hp hcyc hreach hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 71 - 1 : ℕ) : ℝ)) =
      1 / (4 * 2361183241434822606847) := by norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 103768467013) (b := 65470613321) (c := 10439860591)
    (d := 6586818670) hp hcyc hw (by norm_num) (by push_cast; linarith)
    (by push_cast; linarith)
  omega

/-! ### At `2^77`

Nobody has verified the conjecture up to `2^77` yet. If someone does, the window at `c = 3/4`
(three nodes in the kernel again) already gives the next step of Eliahou's staircase. -/

theorem check_three_quarters_77 : check (2 ^ 77 - 1) 3 4 64 = true := by decide +kernel

/-- **Cycle bound at `2^77`.** Assume every `m ≤ 2^77 - 1` reaches 1, a verification that nobody
has done yet. Then every nontrivial cycle of `T` has at least `890,638,885,193` odd members and
length at least `1,411,629,234,715`. -/
theorem cycle_bound_at_77 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2 ^ 77 - 1 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    890638885193 ≤ oddCount p x ∧ 1411629234715 ≤ p := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_77 hx hp hcyc hreach hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 77 - 1 : ℕ) : ℝ)) =
      1 / (4 * 151115727451828646838271) := by norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 1193652440098) (b := 753110839881) (c := 217976794617)
    (d := 137528045312) hp hcyc hw (by norm_num) (by push_cast; linarith)
    (by push_cast; linarith)
  omega

end Cycles
