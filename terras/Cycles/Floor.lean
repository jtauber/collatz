import Cycles.Trajectory

/-!
# How small can a cycle member be?

`Unreachable X0 y` says that `y > 0` and that no `m` with `1 ≤ m ≤ X0` ever lands on the
orbit of `y`. With Barina's verification (every `m ≤ 2^71 - 1` reaches 1) it holds for every
member of a nontrivial cycle (`unreachable_of_reaches_one`). It gives two floors:

* `Unreachable.floor` (F1): every member of the orbit exceeds `X0`.
* `Unreachable.floor2` (F2, Hercher's Lemma 9): an odd member whose run of `k ≥ 1` odd steps is
  followed by two even steps is at least `2 X0 + 3`, because `(n - 1) / 2` reaches the same
  number one step sooner (`merge`).
-/

namespace Cycles

open Terras

def Unreachable (X0 y : ℕ) : Prop :=
  0 < y ∧ ∀ m i j, 1 ≤ m → m ≤ X0 → T^[i] m ≠ T^[j] y

lemma Unreachable.shift {X0 y : ℕ} (h : Unreachable X0 y) (a : ℕ) :
    Unreachable X0 (T^[a] y) := by
  refine ⟨iterate_pos h.1 a, fun m i j h1 h2 => ?_⟩
  rw [iter_add]
  exact h.2 m i (a + j) h1 h2

/-- F1: every member of the orbit exceeds `X0`. -/
lemma Unreachable.floor {X0 y : ℕ} (h : Unreachable X0 y) (j : ℕ) : X0 < T^[j] y := by
  by_contra hle
  exact h.2 (T^[j] y) 0 j (iterate_pos h.1 j) (by omega) rfl

/-- `(n - 1) / 2` reaches `T^[k+2] n` in `k + 1` steps when `n` starts with `k ≥ 1` odd steps
followed by two even ones. -/
theorem merge {n k : ℕ} (hk : 1 ≤ k) (hodd : ∀ i < k, T^[i] n % 2 = 1)
    (h0 : T^[k] n % 2 = 0) (h1 : T^[k + 1] n % 2 = 0) :
    T^[k + 1] ((n - 1) / 2) = T^[k + 2] n := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have hn : n % 2 = 1 := by simpa using hodd 0 (by omega)
  set m := (n - 1) / 2 with hm
  have hnm : n = 2 * m + 1 := by omega
  -- the odd run of `n` and the (one shorter) odd run of `m`
  have en := odd_run hodd
  have hdiv : 2 ^ j ∣ m + 1 := by
    have := two_pow_dvd_of_odd_run hodd
    rw [hnm, pow_succ, show 2 * m + 1 + 1 = 2 * (m + 1) by ring, mul_comm (2 ^ j)] at this
    exact Nat.dvd_of_mul_dvd_mul_left two_pos this
  have em := odd_run (odd_run_of_two_pow_dvd hdiv)
  set y := T^[j + 1] n with hy
  set z := T^[j] m with hz
  have hyz : y + 1 = 3 * (z + 1) := by
    apply Nat.eq_of_mul_eq_mul_left (pow_pos two_pos j)
    have e1 : 2 ^ j * 2 * (y + 1) = 3 ^ j * 3 * (2 * (m + 1)) := by
      rw [← pow_succ, ← pow_succ, en, hnm]; ring
    have e2 : 2 ^ j * (z + 1) = 3 ^ j * (m + 1) := em
    nlinarith [e1, e2]
  -- the two even steps after `y`
  have hy2 : 2 * T y = y := two_mul_T_of_even h0
  have h1' : T y % 2 = 0 := by rwa [hy, ← Function.iterate_succ_apply' T]
  have hy4 : 2 * T (T y) = T y := two_mul_T_of_even h1'
  -- `z ≡ 2 (mod 4)`: one even step, then an odd one
  have hz2 : z % 2 = 0 := by omega
  have hw := two_mul_T_of_even hz2
  have hw1 : T z % 2 = 1 := by omega
  have hw2 := two_mul_T_of_odd hw1
  have lhs : T^[j + 1 + 1] m = T (T z) := by
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
  have rhs : T^[j + 1 + 2] n = T (T y) := by
    rw [show j + 1 + 2 = (j + 1) + 1 + 1 by ring, Function.iterate_succ_apply',
      Function.iterate_succ_apply']
  rw [lhs, rhs]
  omega

/-- F2 (Hercher's Lemma 9). -/
lemma Unreachable.floor2 {X0 y k : ℕ} (h : Unreachable X0 y) (hk : 1 ≤ k)
    (hodd : ∀ i < k, T^[i] y % 2 = 1) (h0 : T^[k] y % 2 = 0) (h1 : T^[k + 1] y % 2 = 0) :
    2 * X0 + 3 ≤ y := by
  have hm := merge hk hodd h0 h1
  have hy : y % 2 = 1 := by simpa using hodd 0 (by omega)
  by_contra hlt
  rcases Nat.eq_zero_or_pos ((y - 1) / 2) with hz | hpos
  · rw [hz, Function.iterate_fixed (show T 0 = 0 by decide)] at hm
    have := iterate_pos h.1 (k + 2)
    omega
  · exact h.2 ((y - 1) / 2) (k + 1) (k + 2) hpos (by omega) hm

/-- Barina's hypothesis plus a nontrivial orbit gives `Unreachable`. -/
lemma unreachable_of_reaches_one {X0 x : ℕ} (hx : 0 < x)
    (hreach : ∀ m, 1 ≤ m → m ≤ X0 → ∃ i, T^[i] m = 1) (hnt : ∀ a, T^[a] x ≠ 1) :
    Unreachable X0 x := by
  refine ⟨hx, fun m i j h1 h2 heq => ?_⟩
  obtain ⟨i', hi'⟩ := hreach m h1 h2
  rcases le_or_gt i i' with h | h
  · apply hnt (j + (i' - i))
    rw [← iter_add, ← heq, iter_add, Nat.add_sub_cancel' h, hi']
  · have hm : T^[i] m = T^[i - i'] 1 := by
      rw [← hi', iter_add, Nat.add_sub_cancel' h.le]
    rcases iterate_one (i - i') with h1' | h2'
    · exact hnt j (by rw [← heq, hm, h1'])
    · apply hnt (j + 1)
      rw [Function.iterate_succ_apply', ← heq, hm, h2']
      decide

end Cycles
