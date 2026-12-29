import Terras.Basic

/-!
# Trajectories of the shortcut map

For the shortcut map `T` (from `Terras.Basic`) and any start `n`:

* `affine`: `2^t T^[t] n = 3^(oddCount t n) n + gOf t n`, where the offset `gOf t n` depends
  only on the first `t` parities (`g ↦ 3 g + 2^s` at an odd step `s`, unchanged at an even one).
* `odd_run`: if the first `j` steps are odd, `2^j (T^[j] n + 1) = 3^j (n + 1)` (Hercher's
  Lemma 8), so `2^j ∣ n + 1`; conversely `two_pow_dvd_odd_run`.
* Runs end: some later step is even (`exists_even`), and from a positive value some later
  step is odd (`exists_odd`).
* `oddCount_add`: odd counts add along a trajectory.
* `parity_shift`: `r + 2^k m` has the same first `k` parities as `r`.
* `next_odd`, `even_run`: from a positive value the next odd step comes, and the offset and the
  odd count do not change on the even steps before it.
-/

namespace Cycles

open Terras

lemma two_mul_T_of_even {x : ℕ} (h : x % 2 = 0) : 2 * T x = x := by
  unfold T; rw [ite_eq_left h]; omega

lemma two_mul_T_of_odd {x : ℕ} (h : x % 2 = 1) : 2 * T x = 3 * x + 1 := by
  unfold T; rw [ite_eq_right (by omega)]; omega

lemma T_pos {x : ℕ} (h : 0 < x) : 0 < T x := by
  rcases Nat.mod_two_eq_zero_or_one x with hx | hx
  · have := two_mul_T_of_even hx; omega
  · have := two_mul_T_of_odd hx; omega

lemma iterate_pos {x : ℕ} (h : 0 < x) (t : ℕ) : 0 < T^[t] x := by
  induction t with
  | zero => simpa using h
  | succ t ih => rw [Function.iterate_succ_apply']; exact T_pos ih

/-- The offset in `2^t T^[t] n = 3^(oddCount t n) n + gOf t n`. -/
def gOf : ℕ → ℕ → ℕ
  | 0, _ => 0
  | t + 1, n => if T^[t] n % 2 = 1 then 3 * gOf t n + 2 ^ t else gOf t n

lemma gOf_succ (t n : ℕ) :
    gOf (t + 1) n = if T^[t] n % 2 = 1 then 3 * gOf t n + 2 ^ t else gOf t n := rfl

theorem affine (n t : ℕ) : 2 ^ t * T^[t] n = 3 ^ oddCount t n * n + gOf t n := by
  induction t with
  | zero => simp [gOf]
  | succ t ih =>
    rw [Function.iterate_succ_apply', oddCount_succ, gOf_succ]
    set x := T^[t] n
    rcases Nat.mod_two_eq_zero_or_one x with hx | hx
    · rw [hx, ite_eq_right (by omega), add_zero, ← ih]
      have := two_mul_T_of_even hx
      calc 2 ^ (t + 1) * T x = 2 ^ t * (2 * T x) := by ring
        _ = 2 ^ t * x := by rw [this]
    · rw [hx, ite_eq_left rfl]
      have h2 := two_mul_T_of_odd hx
      calc 2 ^ (t + 1) * T x = 2 ^ t * (2 * T x) := by ring
        _ = 3 * (2 ^ t * x) + 2 ^ t := by rw [h2]; ring
        _ = 3 * (3 ^ oddCount t n * n + gOf t n) + 2 ^ t := by rw [ih]
        _ = 3 ^ (oddCount t n + 1) * n + (3 * gOf t n + 2 ^ t) := by ring

/-- Hercher's Lemma 8: along a run of `j` odd steps, `x + 1` is multiplied by `3/2` each time. -/
theorem odd_run {x j : ℕ} (h : ∀ i < j, T^[i] x % 2 = 1) :
    2 ^ j * (T^[j] x + 1) = 3 ^ j * (x + 1) := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    have h2 := two_mul_T_of_odd (h j (by omega))
    have ih' := ih (fun i hi => h i (by omega))
    calc 2 ^ (j + 1) * (T (T^[j] x) + 1) = 2 ^ j * (2 * T (T^[j] x) + 2) := by ring
      _ = 3 * (2 ^ j * (T^[j] x + 1)) := by rw [h2]; ring
      _ = 3 ^ (j + 1) * (x + 1) := by rw [ih']; ring

lemma two_pow_dvd_of_odd_run {x j : ℕ} (h : ∀ i < j, T^[i] x % 2 = 1) : 2 ^ j ∣ x + 1 := by
  have hc : Nat.Coprime (2 ^ j) (3 ^ j) := Nat.Coprime.pow j j (by norm_num)
  exact hc.dvd_of_dvd_mul_left ⟨T^[j] x + 1, by rw [← odd_run h]⟩

/-- Conversely, if `2^j ∣ x + 1` then the first `j` steps from `x` are odd. -/
theorem odd_run_of_two_pow_dvd : ∀ {j x : ℕ}, 2 ^ j ∣ x + 1 → ∀ i < j, T^[i] x % 2 = 1
  | 0, _, _, i, hi => absurd hi (Nat.not_lt_zero i)
  | j + 1, x, h, i, hi => by
    have hx : x % 2 = 1 := by
      have : 2 ∣ x + 1 := (Dvd.intro_left _ rfl : 2 ∣ 2 ^ j * 2).trans (by rwa [← pow_succ])
      omega
    rcases i with _ | i
    · simpa using hx
    · rw [Function.iterate_succ_apply]
      refine odd_run_of_two_pow_dvd (j := j) ?_ i (by omega)
      have h2 := two_mul_T_of_odd hx
      obtain ⟨q, hq⟩ := h
      refine ⟨3 * q, ?_⟩
      have : 2 * (T x + 1) = 2 * (2 ^ j * (3 * q)) := by
        calc 2 * (T x + 1) = 3 * (x + 1) := by omega
          _ = 2 * (2 ^ j * (3 * q)) := by rw [hq]; ring
      omega

/-- An odd run cannot go on for ever. -/
theorem exists_even (x : ℕ) : ∃ j, T^[j] x % 2 = 0 := by
  by_contra hne
  have h : ∀ i < x + 1, T^[i] x % 2 = 1 := fun i _ => by
    have : ¬T^[i] x % 2 = 0 := fun h0 => hne ⟨i, h0⟩
    omega
  have hd := Nat.le_of_dvd (by omega) (two_pow_dvd_of_odd_run h)
  have := Nat.lt_two_pow_self (n := x + 1)
  omega

/-- From a positive value, halving cannot go on for ever. -/
theorem exists_odd : ∀ x : ℕ, 0 < x → ∃ j, T^[j] x % 2 = 1 := by
  intro x
  induction x using Nat.strong_induction_on with
  | _ x ih =>
    intro hx
    rcases Nat.mod_two_eq_zero_or_one x with h | h
    · have h2 := two_mul_T_of_even h
      obtain ⟨j, hj⟩ := ih (T x) (by omega) (by omega)
      exact ⟨j + 1, by rwa [Function.iterate_succ_apply]⟩
    · exact ⟨0, by simpa using h⟩

/-- Odd counts add along a trajectory. -/
theorem oddCount_add (x a b : ℕ) : oddCount (a + b) x = oddCount a x + oddCount b (T^[a] x) := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [← add_assoc, oddCount_succ, ih, oddCount_succ, add_assoc]
    congr 2
    rw [add_comm a b, Function.iterate_add_apply]

/-- `r + 2^k m` has the same first `k` parities as `r`. -/
theorem parity_shift (r m k i : ℕ) (hi : i < k) :
    T^[i] (r + 2 ^ k * m) % 2 = T^[i] r % 2 := by
  have h1 := oddCount_add_pow_mul r m k (i + 1) hi
  have h0 := oddCount_add_pow_mul r m k i hi.le
  rw [oddCount_succ, oddCount_succ, h0] at h1
  omega

lemma iter_add (a b x : ℕ) : T^[b] (T^[a] x) = T^[a + b] x := by
  rw [← Function.iterate_add_apply, add_comm]

/-- The trivial cycle: `1 → 2 → 1`. -/
lemma iterate_one (n : ℕ) : T^[n] 1 = 1 ∨ T^[n] 1 = 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    rcases ih with h | h <;> rw [h] <;> decide

/-- The first odd step at or after `t`. -/
theorem next_odd {x t : ℕ} (h : 0 < T^[t] x) :
    ∃ j, (∀ i < j, T^[t + i] x % 2 = 0) ∧ T^[t + j] x % 2 = 1 := by
  classical
  have hex : ∃ j, T^[t + j] x % 2 = 1 := by
    obtain ⟨j, hj⟩ := exists_odd _ h
    exact ⟨j, by rwa [← iter_add]⟩
  refine ⟨Nat.find hex, fun i hi => ?_, Nat.find_spec hex⟩
  have := Nat.find_min hex hi
  omega

/-- Even steps change neither the offset nor the odd count. -/
theorem even_run {x t : ℕ} : ∀ {j : ℕ}, (∀ i < j, T^[t + i] x % 2 = 0) →
    gOf (t + j) x = gOf t x ∧ oddCount (t + j) x = oddCount t x
  | 0, _ => ⟨rfl, rfl⟩
  | j + 1, h => by
    obtain ⟨h1, h2⟩ := even_run (j := j) (fun i hi => h i (by omega))
    have he := h j (by omega)
    rw [← add_assoc, gOf_succ, oddCount_succ, he, h1, h2]
    exact ⟨rfl, rfl⟩

end Cycles
