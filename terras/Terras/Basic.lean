import Mathlib

/-!
# Terras's theorem, part 1: the shortcut Collatz map and the shift lemma

  T n = n / 2          (n even)
  T n = (3 n + 1) / 2  (n odd)

`oddCount k n` is the number of odd terms among n, T n, ..., T^[k-1] n.
The shift lemma (Terras 1976, Everett 1977):

  T^[k] (r + 2^k * m) = T^[k] r + 3 ^ oddCount k r * m,

and the first k parities of r + 2^k m are those of r.
-/

namespace Terras

/-- The shortcut Collatz map. -/
def T (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- The number of odd terms among `n, T n, ..., T^[k-1] n`. -/
def oddCount : ℕ → ℕ → ℕ
  | 0, _ => 0
  | k + 1, n => oddCount k n + T^[k] n % 2

@[simp] lemma oddCount_zero (n : ℕ) : oddCount 0 n = 0 := rfl

lemma oddCount_succ (k n : ℕ) : oddCount (k + 1) n = oddCount k n + T^[k] n % 2 := rfl

/-- Adding an even number `2 z` to the argument of `T`. -/
lemma T_add_two_mul (x z : ℕ) :
    T (x + 2 * z) = T x + (if x % 2 = 0 then z else 3 * z) := by
  unfold T
  split_ifs <;> omega

/-- The shift lemma, intermediate form: for `i ≤ k`,
`T^[i] (r + 2^k m) = T^[i] r + 3^(oddCount i r) * 2^(k-i) * m`. -/
lemma iterate_add_pow_mul (r m k : ℕ) :
    ∀ i ≤ k, T^[i] (r + 2 ^ k * m) = T^[i] r + 3 ^ oddCount i r * 2 ^ (k - i) * m := by
  intro i
  induction i with
  | zero => intro _; simp
  | succ i ih =>
    intro hi
    have h := ih (by omega)
    have hk : k - i = (k - (i + 1)) + 1 := by omega
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply', h, hk, oddCount_succ]
    set x := T^[i] r
    set z := 3 ^ oddCount i r * 2 ^ (k - (i + 1)) * m
    have hz : 3 ^ oddCount i r * 2 ^ (k - (i + 1) + 1) * m = 2 * z := by
      simp only [z]; ring
    rw [hz, T_add_two_mul]
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · simp [hx, z]
    · simp [hx, z, pow_succ]; ring

/-- The first `k` parities of `r + 2^k m` are those of `r`. -/
lemma oddCount_add_pow_mul (r m k : ℕ) :
    ∀ i ≤ k, oddCount i (r + 2 ^ k * m) = oddCount i r := by
  intro i
  induction i with
  | zero => intro _; rfl
  | succ i ih =>
    intro hi
    rw [oddCount_succ, oddCount_succ, ih (by omega), iterate_add_pow_mul r m k i (by omega)]
    have : 2 ^ (k - i) = 2 * 2 ^ (k - i - 1) := by
      rw [← pow_succ']; congr 1; omega
    rw [this]
    congr 1
    have : 3 ^ oddCount i r * (2 * 2 ^ (k - i - 1)) * m =
        2 * (3 ^ oddCount i r * 2 ^ (k - i - 1) * m) := by
      ring
    rw [this]; omega

/-- **Shift lemma.** `T^[k] (r + 2^k m) = T^[k] r + 3^(oddCount k r) m`. -/
theorem iterate_shift (r m k : ℕ) :
    T^[k] (r + 2 ^ k * m) = T^[k] r + 3 ^ oddCount k r * m := by
  simpa using iterate_add_pow_mul r m k k le_rfl

end Terras
