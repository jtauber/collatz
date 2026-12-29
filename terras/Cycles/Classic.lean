import Cycles.Bound
import Cycles.Hercher
import Cycles.HCert77Floor

/-!
# The classic bounds, from their authors' own hypotheses

Each published cycle bound assumed the verification known at the time. The theorems of
`Cycles/Bound.lean` and `Cycles/Hercher.lean` assume Barina's, every `n < 2^71`. Here the same
proofs run from the smaller verifications that the authors themselves assumed, so each paper's
own theorem is proved in Lean from its own hypothesis (Hercher's `m ≥ 92` is
`mcycle_bound_91_hercher` in `Cycles/Hercher.lean`).

* `cycle_bound_eliahou` (Eliahou 1993, every `n < 2^40`): at least 10,781,274 odd members and
  length at least 17,087,915, his numbers exactly. The Farey neighbours of
  `17087915 / 10781274` are `16785921 / 10590737` and `301994 / 190537`.
* `eliahou_lengths`, his description of the possible lengths from the same hypothesis: every
  nontrivial cycle has length `301994 a + 17087915 b + 85137581 c` and
  `190537 a + 10781274 b + 53715833 c` odd members, with `b ≥ 1` and `a c = 0`. The window puts
  `(p, K)` strictly between the rays through `(85137581, 53715833)` (below `log₂ 3`) and
  `(301994, 190537)` (above the window), and the ray through `(17087915, 10781274)` cuts that
  cone into two cones of determinant 1 (`window_cone`).
* `cycle_bound_hercher` (Hercher 2023, every `n < 695 · 2^60`): at least 72,057,431,991 odd
  members, as `cycle_bound` gets from `2^71`; his Table 1 gives `K > 7.20 · 10^10`.
* `mcycle_bound_sdw` (Simons and de Weger, revised 2010, every `n < 5 · 2^60`): at least 78
  runs. They proved 76 (no `m`-cycles with `m ≤ 75`; their 2005 version, from a smaller
  verification, proved `m ≤ 68`); Hercher's Theorem 21, which this route uses, goes two
  further from the same verification. The strip for at most 77 runs holds 334 points
  (`Cycles/HCert77Floor.lean`); at 78 one point survives, so 78 is where `5 · 2^60` stops.
-/

namespace Cycles

open Terras Real

/-- **The cone of a window.** A nontrivial cycle with the window `p log 2 ≤ K (log 3 + E)`,
and `a / b < log₂ 3` and `c / d > log₂ 3 + E / log 2`, has `a K < b p` and `d p < c K`: the
first half of `bound_of_window`, without the Farey step. -/
theorem window_cone {x p a b c d : ℕ} {E : ℝ} (hp : 0 < p) (hcyc : T^[p] x = x)
    (hw : (p : ℝ) * log 2 ≤ oddCount p x * (log 3 + E)) (hb0 : 0 < b)
    (hA : (a : ℝ) * log 2 < b * log 3) (hB : (d : ℝ) * (log 3 + E) < c * log 2) :
    a * oddCount p x < b * p ∧ d * p < c * oddCount p x := by
  set K := oddCount p x
  have hl2 : 0 < log 2 := log_pos (by norm_num)
  have hpR : (0 : ℝ) < p := by exact_mod_cast hp
  have hK : 0 < K := by
    rcases Nat.eq_zero_or_pos K with h | h
    · rw [h] at hw
      simp only [Nat.cast_zero, zero_mul] at hw
      nlinarith
    · exact h
  have hKR : (0 : ℝ) < K := by exact_mod_cast hK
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
  have hb : (0 : ℝ) < b := by exact_mod_cast hb0
  constructor
  · have : (a : ℝ) * K < b * p := by
      nlinarith [mul_lt_mul_of_pos_left hA hKR, mul_lt_mul_of_pos_left hlog hb]
    exact_mod_cast this
  · have : (d : ℝ) * p < c * K := by
      nlinarith [mul_lt_mul_of_pos_left hB hKR,
        mul_le_mul_of_nonneg_left hw (Nat.cast_nonneg (α := ℝ) d)]
    exact_mod_cast this

theorem check_three_quarters_40 : check (2 ^ 40 - 1) 3 4 64 = true := by decide +kernel

/-- **Eliahou's bound from Eliahou's hypothesis.** Assume every `n ≤ 2^40 - 1` reaches 1. Then
every nontrivial cycle of `T` has at least 10,781,274 odd members and length at least
17,087,915. -/
theorem cycle_bound_eliahou {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 40 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    10781274 ≤ oddCount p x ∧ 17087915 ≤ p := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_40 hx hp hcyc hreach hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 40 - 1 : ℕ) : ℝ)) = 1 / (4 * 1099511627775) := by
    norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 16785921) (b := 10590737) (c := 301994) (d := 190537) hp hcyc hw
    (by norm_num) (by push_cast; linarith) (by push_cast; linarith)
  omega

/-- **Eliahou's lengths from Eliahou's hypothesis.** Assume every `n ≤ 2^40 - 1` reaches 1. Then
a nontrivial cycle of `T` of length `p` with `K` odd members has
`p = 301994 a + 17087915 b + 85137581 c` and `K = 190537 a + 10781274 b + 53715833 c` for some
`a, b, c` with `b ≥ 1` and `a c = 0`. -/
theorem eliahou_lengths {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 2 ^ 40 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    ∃ a b c : ℕ, 1 ≤ b ∧ a * c = 0 ∧ p = 301994 * a + 17087915 * b + 85137581 * c ∧
      oddCount p x = 190537 * a + 10781274 * b + 53715833 * c := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_40 hx hp hcyc hreach hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((2 ^ 40 - 1 : ℕ) : ℝ)) = 1 / (4 * 1099511627775) := by
    norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  obtain ⟨h1, h2⟩ := window_cone (a := 85137581) (b := 53715833) (c := 301994) (d := 190537) hp
    hcyc hw (by norm_num) (by push_cast; linarith) (by push_cast; linarith)
  set K := oddCount p x
  by_cases h : 17087915 * K ≤ 10781274 * p
  · exact ⟨10781274 * p - 17087915 * K, 301994 * K - 190537 * p, 0, by omega, by simp,
      by omega, by omega⟩
  · exact ⟨0, 53715833 * p - 85137581 * K, 17087915 * K - 10781274 * p, by omega, by simp,
      by omega, by omega⟩

theorem check_three_quarters_hercher : check (695 * 2 ^ 60 - 1) 3 4 64 = true := by
  decide +kernel

/-- **Hercher's K bound from Hercher's hypothesis.** Assume every `n ≤ 695 · 2^60 - 1` reaches 1.
Then every nontrivial cycle of `T` has at least 72,057,431,991 odd members and length at least
114,208,327,604. -/
theorem cycle_bound_hercher {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 695 * 2 ^ 60 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    72057431991 ≤ oddCount p x ∧ 114208327604 ≤ p := by
  have hw := window (by norm_num) (by norm_num) check_three_quarters_hercher hx hp hcyc hreach hnt
  have hE : ((3 : ℕ) / (4 : ℕ) : ℝ) / (3 * ((695 * 2 ^ 60 - 1 : ℕ) : ℝ)) =
      1 / (4 * 801280445701758648319) := by norm_num
  rw [hE] at hw
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_near
  have := bound_of_window (a := 103768467013) (b := 65470613321) (c := 10439860591)
    (d := 6586818670) hp hcyc hw (by norm_num) (by push_cast; linarith)
    (by push_cast; linarith)
  omega

/-- **Simons and de Weger's hypothesis, Hercher's route.** Assume every `n ≤ 5 · 2^60 - 1`
reaches 1. Then every nontrivial cycle of `T` has at least 78 runs. -/
theorem mcycle_bound_sdw {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ n, 1 ≤ n → n ≤ 5 * 2 ^ 60 - 1 → ∃ i, T^[i] n = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    78 ≤ runs p x := by
  obtain ⟨l2a, l2b, l3a, l3b⟩ := log_two_three_45
  have hN : (5 * 2 ^ 60 : ℕ) = 5764607523034234880 := by norm_num
  rw [hN] at hreach
  exact no_mcycles_of (N := 5764607523034234880) (n := 77) (d := 45) (a := 7) (b := 64)
    measureHyp (by exact_mod_cast l2a) (by exact_mod_cast l2b) (by exact_mod_cast l3a)
    (by exact_mod_cast l3b) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by decide)
    HCert77Floor.no_point hx hp hcyc hreach hnt

end Cycles
