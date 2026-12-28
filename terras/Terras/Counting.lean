import Terras.Basic

/-!
# Terras's theorem, part 2: how often the first k steps are odd

  ∑_{r < 2^k} x ^ (oddCount k r) = (1 + x) ^ k        (any real x)

Equivalently, exactly `choose k j` residues mod 2^k have j odd steps among
their first k: the parity vectors of the residues mod 2^k are all 2^k binary
words, each once (Terras's bijection).  The induction pairs r with r + 2^k:
both share their first k parities, and their (k+1)-st parities differ,
because T^[k] (r + 2^k) = T^[k] r + 3^(oddCount k r) and 3^j is odd.
-/

namespace Terras

open Finset

lemma pow_three_mod_two (j : ℕ) : 3 ^ j % 2 = 1 :=
  Nat.odd_iff.mp (Odd.pow (by decide : Odd 3))

/-- Residues `r` and `2^k + r` share their first `k` parities and differ in the next. -/
lemma pair_sum {R : Type*} [CommSemiring R] (x : R) (k s : ℕ) :
    x ^ oddCount (k + 1) s + x ^ oddCount (k + 1) (2 ^ k + s) = x ^ oddCount k s * (1 + x) := by
  have h1 : 2 ^ k + s = s + 2 ^ k * 1 := by ring
  rw [oddCount_succ, oddCount_succ, h1, oddCount_add_pow_mul s 1 k k le_rfl, iterate_shift,
    mul_one]
  have hodd := pow_three_mod_two (oddCount k s)
  rcases Nat.mod_two_eq_zero_or_one (T^[k] s) with h | h
  · have : (T^[k] s + 3 ^ oddCount k s) % 2 = 1 := by omega
    rw [h, this]; ring
  · have : (T^[k] s + 3 ^ oddCount k s) % 2 = 0 := by omega
    rw [h, this]; ring

/-- **Generating function of the number of odd steps.** -/
theorem sum_pow_oddCount {R : Type*} [CommSemiring R] (x : R) :
    ∀ k, ∑ r ∈ range (2 ^ k), x ^ oddCount k r = (1 + x) ^ k
  | 0 => by simp
  | k + 1 => by
    rw [pow_succ, mul_two, sum_range_add, ← sum_add_distrib]
    simp_rw [pair_sum]
    rw [← sum_mul, sum_pow_oddCount x k, pow_succ]

/-- The number of residues mod `2^k` with exactly `j` odd steps among the first `k`. -/
theorem card_oddCount_eq (k j : ℕ) :
    #{r ∈ range (2 ^ k) | oddCount k r = j} = k.choose j := by
  -- compare coefficients of X^j in the polynomial identity
  have h := congrArg (fun p : Polynomial ℕ => p.coeff j) (sum_pow_oddCount Polynomial.X k)
  simp only [Polynomial.finsetSum_coeff, Polynomial.coeff_X_pow, Polynomial.coeff_one_add_X_pow,
    Nat.cast_id] at h
  rw [card_filter, ← h]
  exact sum_congr rfl fun r _ => if_congr eq_comm rfl rfl

end Terras
