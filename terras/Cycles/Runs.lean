import Cycles.Window

/-!
# Runs of a cycle: Simons and de Weger's Corollary 5 and Lemma 7

A *run* is a maximal block of consecutive odd steps. Runs are counted by the steps that enter
them, from an even member to an odd one (`enters`); `runs t y` counts these among the first `t`
steps from `y`. For a cycle of length `p`, `runs p y` is its number of runs, the `m` of Simons
and de Weger's `m`-cycles, and it does not depend on the starting member (`runs_rotate`).

* `cor5`: if every member of a cycle of length `p` with `K` odd members and `m` runs is at least
  `N`, then `N^m 2^p ≤ (N + 1)^m 3^K`. This is Simons and de Weger's Corollary 5
  (`Λ < m / X0`) in product form, as in lean-pool's `mcycle_size`. The proof needs no run
  decomposition: one inequality per step (`cor5_step`), multiplied around the cycle.
* `lemma7`: if `x` is the least member and `log 3 ≤ ρ log 2`, then
  `K log 2 ≤ log (x + 1) (1 + ρ + ⋯ + ρ^(m-1))`. A run from `x_j` with `k_j` odd steps has
  `2^(k_j) ∣ x_j + 1` and top `(3/2)^(k_j) (x_j + 1) - 1`, and the next run starts below the top,
  so `log (x_(j+1) + 1) ≤ ρ log (x_j + 1)` (`run_log`); `run_segment` chains the runs. This is
  Simons and de Weger's Lemma 7 with `ρ ≥ log₂ 3` in place of `log₂ 3` and without their
  constant `c_m`.
* `lemma7_nat`: the same in ℕ for `ρ = P / Q` with `3^Q ≤ 2^P`:
  `2^(K Q^(m-1)) ≤ (x + 1)^(E P Q m)` with `E P Q m = ∑_{j<m} P^j Q^(m-1-j)`;
  `lemma7_65_41` takes `ρ = 65 / 41`.
-/

namespace Cycles

open Terras Real

lemma T_iterate_succ (i y : ℕ) : T (T^[i] y) = T^[i + 1] y :=
  (Function.iterate_succ_apply' T i y).symm

/-! ### Counting runs -/

/-- `1` if the step from `z` enters a run (`z` even, `T z` odd), else `0`. -/
def enters (z : ℕ) : ℕ := if z % 2 = 0 ∧ T z % 2 = 1 then 1 else 0

/-- The number of steps among the first `t` from `y` that enter a run. For a cycle of length
`p`, `runs p y` is its number of runs. -/
def runs : ℕ → ℕ → ℕ
  | 0, _ => 0
  | t + 1, y => runs t y + enters (T^[t] y)

@[simp] lemma runs_zero (y : ℕ) : runs 0 y = 0 := rfl

lemma runs_succ (t y : ℕ) : runs (t + 1) y = runs t y + enters (T^[t] y) := rfl

/-- Runs add along a trajectory. -/
theorem runs_add (y a b : ℕ) : runs (a + b) y = runs a y + runs b (T^[a] y) := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [← add_assoc, runs_succ, ih, runs_succ, add_assoc]
    congr 2
    rw [add_comm a b, Function.iterate_add_apply]

/-- The number of runs of a cycle does not depend on where it starts. -/
lemma runs_rotate {y p : ℕ} (hper : T^[p] y = y) (a : ℕ) : runs p (T^[a] y) = runs p y := by
  have h1 := runs_add y a p
  have h2 := runs_add y p a
  rw [add_comm p a, hper] at h2
  omega

/-- Nor does the number of odd members. -/
lemma oddCount_rotate {y p : ℕ} (hper : T^[p] y = y) (a : ℕ) :
    oddCount p (T^[a] y) = oddCount p y := by
  have h1 := oddCount_add y a p
  have h2 := oddCount_add y p a
  rw [add_comm p a, hper] at h2
  omega

/-! ### The least member -/

lemma iterate_mod {y p : ℕ} (hper : T^[p] y = y) (i : ℕ) : T^[i] y = T^[i % p] y := by
  conv_lhs => rw [← Nat.mod_add_div' i p, Function.iterate_add_apply, iterate_period hper]

/-- A cycle has a least member. -/
theorem exists_least {y p : ℕ} (hp : 0 < p) (hper : T^[p] y = y) :
    ∃ a, ∀ i, T^[a] y ≤ T^[i] y := by
  obtain ⟨a, -, ha⟩ :=
    (Finset.range p).exists_min_image (fun i => T^[i] y) ⟨0, Finset.mem_range.mpr hp⟩
  refine ⟨a, fun i => ?_⟩
  rw [iterate_mod hper i]
  exact ha _ (Finset.mem_range.mpr (Nat.mod_lt i hp))

/-- The least member of a cycle is odd. -/
lemma least_odd {x : ℕ} (hx : 0 < x) (hmin : ∀ i, x ≤ T^[i] x) : x % 2 = 1 := by
  by_contra h
  have h2 := two_mul_T_of_even (show x % 2 = 0 by omega)
  have h1 := hmin 1
  rw [Function.iterate_one] at h1
  omega

/-- The member before the least member of a cycle is even. -/
lemma least_pred_even {x p : ℕ} (hp : 0 < p) (hper : T^[p] x = x) (hmin : ∀ i, x ≤ T^[i] x) :
    T^[p - 1] x % 2 = 0 := by
  by_contra h
  have h2 := two_mul_T_of_odd (show T^[p - 1] x % 2 = 1 by omega)
  have hT : T (T^[p - 1] x) = x := by
    rw [T_iterate_succ, show p - 1 + 1 = p by omega, hper]
  have := hmin (p - 1)
  omega

/-- A cycle through a positive least member has at least one run. -/
lemma one_le_runs {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)
    (hmin : ∀ i, x ≤ T^[i] x) : 1 ≤ runs p x := by
  have hT : T (T^[p - 1] x) = x := by
    rw [T_iterate_succ, show p - 1 + 1 = p by omega, hper]
  have he : enters (T^[p - 1] x) = 1 := by
    unfold enters
    rw [ite_eq_left ⟨least_pred_even hp hper hmin, by rw [hT]; exact least_odd hx hmin⟩]
  have hr := runs_succ (p - 1) x
  rw [show p - 1 + 1 = p by omega, he] at hr
  omega

/-! ### Corollary 5 -/

/-- One step of Corollary 5, with `a z = z + z % 2` (`z + 1` for odd `z`, `z` for even). Over an
odd step `2 a (T z) ≤ 3 a z`; over an even step `2 a (T z) ≤ a z`, except that entering a run
costs the factor `(T z + 1) / T z ≤ (N + 1) / N`. -/
lemma cor5_step (z N : ℕ) (hN : N ≤ T z) :
    2 * (T z + T z % 2) * N ^ enters z ≤ 3 ^ (z % 2) * (z + z % 2) * (N + 1) ^ enters z := by
  unfold enters
  rcases Nat.mod_two_eq_zero_or_one z with hz | hz <;>
    rcases Nat.mod_two_eq_zero_or_one (T z) with hw | hw
  · have := two_mul_T_of_even hz
    rw [ite_eq_right (by omega), hz, hw]
    simp only [pow_zero, mul_one, one_mul, add_zero]
    omega
  · have hz2 : z = 2 * T z := (two_mul_T_of_even hz).symm
    rw [ite_eq_left ⟨hz, hw⟩, hz, hw]
    simp only [pow_zero, pow_one, one_mul, add_zero]
    calc 2 * (T z + 1) * N ≤ 2 * T z * (N + 1) := by nlinarith
      _ = z * (N + 1) := by rw [← hz2]
  · have := two_mul_T_of_odd hz
    rw [ite_eq_right (by omega), hz, hw]
    simp only [pow_zero, pow_one, mul_one, add_zero]
    omega
  · have := two_mul_T_of_odd hz
    rw [ite_eq_right (by omega), hz, hw]
    simp only [pow_zero, pow_one, mul_one]
    omega

/-- Corollary 5 along a trajectory: the steps multiply. -/
lemma cor5_seg (y N : ℕ) (hN : ∀ i, N ≤ T^[i] y) : ∀ t,
    2 ^ t * (T^[t] y + T^[t] y % 2) * N ^ runs t y ≤
      3 ^ oddCount t y * (y + y % 2) * (N + 1) ^ runs t y
  | 0 => by simp
  | t + 1 => by
    have ih := cor5_seg y N hN t
    have hstep := cor5_step (T^[t] y) N (by rw [T_iterate_succ]; exact hN (t + 1))
    rw [runs_succ, oddCount_succ, ← T_iterate_succ]
    calc 2 ^ (t + 1) * (T (T^[t] y) + T (T^[t] y) % 2) * N ^ (runs t y + enters (T^[t] y))
        = (2 ^ t * N ^ runs t y) *
            (2 * (T (T^[t] y) + T (T^[t] y) % 2) * N ^ enters (T^[t] y)) := by ring
      _ ≤ (2 ^ t * N ^ runs t y) *
            (3 ^ (T^[t] y % 2) * (T^[t] y + T^[t] y % 2) * (N + 1) ^ enters (T^[t] y)) :=
          Nat.mul_le_mul_left _ hstep
      _ = 3 ^ (T^[t] y % 2) * (N + 1) ^ enters (T^[t] y) *
            (2 ^ t * (T^[t] y + T^[t] y % 2) * N ^ runs t y) := by ring
      _ ≤ 3 ^ (T^[t] y % 2) * (N + 1) ^ enters (T^[t] y) *
            (3 ^ oddCount t y * (y + y % 2) * (N + 1) ^ runs t y) :=
          Nat.mul_le_mul_left _ ih
      _ = 3 ^ (oddCount t y + T^[t] y % 2) * (y + y % 2) *
            (N + 1) ^ (runs t y + enters (T^[t] y)) := by ring

/-- **Simons and de Weger's Corollary 5, product form.** If every member of a cycle of length
`p` is at least `N`, then `N^m 2^p ≤ (N + 1)^m 3^K`, with `K` odd members and `m` runs. -/
theorem cor5 {x p N : ℕ} (hx : 0 < x) (hper : T^[p] x = x) (hN : ∀ i, N ≤ T^[i] x) :
    N ^ runs p x * 2 ^ p ≤ (N + 1) ^ runs p x * 3 ^ oddCount p x := by
  have h := cor5_seg x N hN p
  rw [hper] at h
  refine Nat.le_of_mul_le_mul_left (c := x + x % 2) ?_ (by omega)
  calc (x + x % 2) * (N ^ runs p x * 2 ^ p) = 2 ^ p * (x + x % 2) * N ^ runs p x := by ring
    _ ≤ 3 ^ oddCount p x * (x + x % 2) * (N + 1) ^ runs p x := h
    _ = (x + x % 2) * ((N + 1) ^ runs p x * 3 ^ oddCount p x) := by ring

/-! ### Lemma 7 -/

/-- The first run from an odd `y`: `k ≥ 1` odd steps, then `j ≥ 1` even ones, then an odd
member, which starts the next run. -/
lemma first_run {y : ℕ} (hy : y % 2 = 1) : ∃ k j, 1 ≤ k ∧ 1 ≤ j ∧
    (∀ i < k, T^[i] y % 2 = 1) ∧ (∀ i < j, T^[k + i] y % 2 = 0) ∧ T^[k + j] y % 2 = 1 := by
  classical
  have hex := exists_even y
  have hk := Nat.find_spec hex
  have hodd : ∀ i < Nat.find hex, T^[i] y % 2 = 1 := fun i hi => by
    have := Nat.find_min hex hi
    omega
  have hk1 : 1 ≤ Nat.find hex := by
    rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | h0
    · rw [h0, Function.iterate_zero, id] at hk
      omega
    · exact h0
  obtain ⟨j, hj, hjo⟩ := next_odd (iterate_pos (show 0 < y by omega) (Nat.find hex))
  refine ⟨Nat.find hex, j, hk1, ?_, hodd, hj, hjo⟩
  rcases Nat.eq_zero_or_pos j with h0 | h0
  · rw [h0, add_zero] at hjo
    omega
  · exact h0

lemma oddCount_of_odd {y k : ℕ} (h : ∀ i < k, T^[i] y % 2 = 1) : oddCount k y = k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [oddCount_succ, ih (fun i hi => h i (by omega)), h k (by omega)]

/-- Even steps go down. -/
lemma even_steps_le {y k : ℕ} : ∀ {j : ℕ}, (∀ i < j, T^[k + i] y % 2 = 0) →
    T^[k + j] y ≤ T^[k] y
  | 0, _ => le_rfl
  | j + 1, hev => by
    have h := two_mul_T_of_even (hev j (by omega))
    have ih := even_steps_le (j := j) (fun i hi => hev i (by omega))
    rw [← add_assoc, ← T_iterate_succ]
    omega

/-- The first run is one run. -/
lemma runs_first {y k j : ℕ} (hj1 : 1 ≤ j) (hodd : ∀ i < k, T^[i] y % 2 = 1)
    (hev : ∀ i < j, T^[k + i] y % 2 = 0) (hjo : T^[k + j] y % 2 = 1) : runs (k + j) y = 1 := by
  have hev' : ∀ i, k ≤ i → i < k + j → T^[i] y % 2 = 0 := fun i h1 h2 => by
    have := hev (i - k) (by omega)
    rwa [show k + (i - k) = i by omega] at this
  have hzero : ∀ i, i ≤ k + j - 1 → runs i y = 0 := by
    intro i
    induction i with
    | zero => intro _; rfl
    | succ i ih =>
      intro hi
      rw [runs_succ, ih (by omega)]
      unfold enters
      rw [ite_eq_right]
      rintro ⟨h1, h2⟩
      rw [T_iterate_succ] at h2
      by_cases hik : i < k
      · have := hodd i hik
        omega
      · have := hev' (i + 1) (by omega) (by omega)
        omega
  have hlast : k + j = k + j - 1 + 1 := by omega
  have hc : T^[k + j - 1] y % 2 = 0 ∧ T (T^[k + j - 1] y) % 2 = 1 := by
    refine ⟨hev' _ (by omega) (by omega), ?_⟩
    rw [T_iterate_succ, ← hlast]
    exact hjo
  rw [hlast, runs_succ, hzero _ le_rfl]
  unfold enters
  rw [ite_eq_left hc]

lemma one_le_of_log_three {ρ : ℝ} (hρ : log 3 ≤ ρ * log 2) : 1 ≤ ρ := by
  have h2 : 0 < log 2 := Real.log_pos (by norm_num)
  have h23 : log 2 < log 3 := Real.log_lt_log (by norm_num) (by norm_num)
  by_contra h
  push Not at h
  have : ρ * log 2 < 1 * log 2 := mul_lt_mul_of_pos_right h h2
  linarith

/-- One run, in logarithms: with `k` odd steps, `k log 2 ≤ log (y + 1)`; and the start of the
next run satisfies `log (x' + 1) ≤ ρ log (y + 1)`. -/
lemma run_log {y k j : ℕ} (hodd : ∀ i < k, T^[i] y % 2 = 1)
    (hev : ∀ i < j, T^[k + i] y % 2 = 0) (ρ : ℝ) (hρ : log 3 ≤ ρ * log 2) :
    (k : ℝ) * log 2 ≤ log ((y : ℝ) + 1) ∧
      log ((T^[k + j] y : ℝ) + 1) ≤ ρ * log ((y : ℝ) + 1) := by
  have hpow : (2 : ℝ) ^ k ≤ (y : ℝ) + 1 := by
    exact_mod_cast Nat.le_of_dvd (by omega) (two_pow_dvd_of_odd_run hodd)
  have hk : (k : ℝ) * log 2 ≤ log ((y : ℝ) + 1) := by
    rw [← Real.log_pow]
    exact Real.log_le_log (by positivity) hpow
  refine ⟨hk, ?_⟩
  have hrun : (2 : ℝ) ^ k * ((T^[k] y : ℝ) + 1) = 3 ^ k * ((y : ℝ) + 1) := by
    exact_mod_cast odd_run hodd
  have hlog : (k : ℝ) * log 2 + log ((T^[k] y : ℝ) + 1) = (k : ℝ) * log 3 + log ((y : ℝ) + 1) := by
    have := congrArg Real.log hrun
    rw [Real.log_mul (x := (2 : ℝ) ^ k) (y := (T^[k] y : ℝ) + 1) (by positivity) (by positivity),
      Real.log_mul (x := (3 : ℝ) ^ k) (y := (y : ℝ) + 1) (by positivity) (by positivity),
      Real.log_pow, Real.log_pow] at this
    exact this
  have hdec : log ((T^[k + j] y : ℝ) + 1) ≤ log ((T^[k] y : ℝ) + 1) := by
    apply Real.log_le_log (by positivity)
    have := even_steps_le hev
    exact_mod_cast Nat.add_le_add_right this 1
  have hρ1 := one_le_of_log_three hρ
  have e1 : (k : ℝ) * log 3 ≤ (k : ℝ) * (ρ * log 2) :=
    mul_le_mul_of_nonneg_left hρ (Nat.cast_nonneg k)
  have e2 : (ρ - 1) * ((k : ℝ) * log 2) ≤ (ρ - 1) * log ((y : ℝ) + 1) :=
    mul_le_mul_of_nonneg_left hk (by linarith)
  nlinarith

lemma geom_succ (ρ : ℝ) (r : ℕ) :
    ∑ i ∈ Finset.range (r + 1), ρ ^ i = 1 + ρ * ∑ i ∈ Finset.range r, ρ ^ i := by
  rw [Finset.sum_range_succ', Finset.mul_sum, pow_zero, add_comm]
  congr 1
  exact Finset.sum_congr rfl (fun i _ => by ring)

/-- Lemma 7 for a stretch of whole runs: from a run start `y` to a run start `T^[t] y`
(`T^[t-1] y` even), over `r = runs t y` runs,
`log (T^[t] y + 1) ≤ ρ^r log (y + 1)` and `K log 2 ≤ log (y + 1) (1 + ρ + ⋯ + ρ^(r-1))`. -/
theorem run_segment (ρ : ℝ) (hρ : log 3 ≤ ρ * log 2) : ∀ t y, y % 2 = 1 → T^[t] y % 2 = 1 →
    0 < t → T^[t - 1] y % 2 = 0 →
    log ((T^[t] y : ℝ) + 1) ≤ ρ ^ runs t y * log ((y : ℝ) + 1) ∧
      (oddCount t y : ℝ) * log 2 ≤ log ((y : ℝ) + 1) * ∑ i ∈ Finset.range (runs t y), ρ ^ i := by
  intro t
  induction t using Nat.strong_induction_on with
  | _ t ih =>
  intro y hy ht htpos hprev
  obtain ⟨k, j, -, hj1, hodd, hev, hjo⟩ := first_run hy
  have hk_le : k ≤ t - 1 := by
    by_contra h
    have := hodd (t - 1) (by omega)
    omega
  have hkt : k + j ≤ t := by
    by_contra h
    have := hev (t - k) (by omega)
    rw [show k + (t - k) = t by omega] at this
    omega
  obtain ⟨hk, hstep⟩ := run_log hodd hev ρ hρ
  have hoc : oddCount (k + j) y = k := by
    rw [(even_run hev).2, oddCount_of_odd hodd]
  have hrn : runs (k + j) y = 1 := runs_first hj1 hodd hev hjo
  have hρ0 : 0 ≤ ρ := by linarith [one_le_of_log_three hρ]
  rcases Nat.eq_or_lt_of_le hkt with heq | hlt
  · subst heq
    refine ⟨?_, ?_⟩
    · rw [hrn, pow_one]
      exact hstep
    · rw [hoc, hrn, Finset.sum_range_one, pow_zero, mul_one]
      exact hk
  · have hTt : T^[t - (k + j)] (T^[k + j] y) = T^[t] y := by
      rw [iter_add, show k + j + (t - (k + j)) = t by omega]
    have hrec := ih (t - (k + j)) (by omega) (T^[k + j] y) hjo (by rw [hTt]; exact ht)
      (by omega) (by rw [iter_add, show k + j + (t - (k + j) - 1) = t - 1 by omega]; exact hprev)
    rw [hTt] at hrec
    obtain ⟨hA, hB⟩ := hrec
    have hr : runs t y = 1 + runs (t - (k + j)) (T^[k + j] y) := by
      have := runs_add y (k + j) (t - (k + j))
      rwa [show k + j + (t - (k + j)) = t by omega, hrn] at this
    have hc : oddCount t y = k + oddCount (t - (k + j)) (T^[k + j] y) := by
      have := oddCount_add y (k + j) (t - (k + j))
      rwa [show k + j + (t - (k + j)) = t by omega, hoc] at this
    rw [hr, hc]
    generalize runs (t - (k + j)) (T^[k + j] y) = r at hA hB ⊢
    generalize oddCount (t - (k + j)) (T^[k + j] y) = c at hB ⊢
    refine ⟨?_, ?_⟩
    · calc log ((T^[t] y : ℝ) + 1) ≤ ρ ^ r * log ((T^[k + j] y : ℝ) + 1) := hA
        _ ≤ ρ ^ r * (ρ * log ((y : ℝ) + 1)) := mul_le_mul_of_nonneg_left hstep (pow_nonneg hρ0 r)
        _ = ρ ^ (1 + r) * log ((y : ℝ) + 1) := by ring
    · rw [add_comm 1 r, geom_succ]
      have hS : 0 ≤ ∑ i ∈ Finset.range r, ρ ^ i :=
        Finset.sum_nonneg (fun i _ => pow_nonneg hρ0 i)
      have h3 := mul_le_mul_of_nonneg_right hstep hS
      push_cast
      nlinarith

/-- **Simons and de Weger's Lemma 7, with `ρ ≥ log₂ 3`.** If `x` is the least member of a cycle
of length `p` with `K` odd members and `m` runs, and `log 3 ≤ ρ log 2`, then
`K log 2 ≤ log (x + 1) (1 + ρ + ⋯ + ρ^(m-1))`. -/
theorem lemma7 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)
    (hmin : ∀ i, x ≤ T^[i] x) (ρ : ℝ) (hρ : log 3 ≤ ρ * log 2) :
    (oddCount p x : ℝ) * log 2 ≤ log ((x : ℝ) + 1) * ∑ i ∈ Finset.range (runs p x), ρ ^ i :=
  (run_segment ρ hρ p x (least_odd hx hmin) (by rw [hper]; exact least_odd hx hmin) hp
    (least_pred_even hp hper hmin)).2

/-- `E P Q m = ∑_{j<m} P^j Q^(m-1-j)`, so that `E P Q m / Q^(m-1) = 1 + ρ + ⋯ + ρ^(m-1)` for
`ρ = P / Q`. -/
def E (P Q m : ℕ) : ℕ := ∑ j ∈ Finset.range m, P ^ j * Q ^ (m - 1 - j)

/-- **Lemma 7 in ℕ.** For `P / Q ≥ log₂ 3` (`3^Q ≤ 2^P`) and `x` the least member of a cycle
with `K` odd members and `m` runs: `2^(K Q^(m-1)) ≤ (x + 1)^(E P Q m)`. -/
theorem lemma7_nat {x p P Q : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)
    (hmin : ∀ i, x ≤ T^[i] x) (hQ : 0 < Q) (hPQ : 3 ^ Q ≤ 2 ^ P) :
    2 ^ (oddCount p x * Q ^ (runs p x - 1)) ≤ (x + 1) ^ E P Q (runs p x) := by
  have hm := one_le_runs hx hp hper hmin
  have hQr : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hρ : log 3 ≤ ((P : ℝ) / Q) * log 2 := by
    have h := Real.log_le_log (by positivity) (show (3 : ℝ) ^ Q ≤ (2 : ℝ) ^ P by exact_mod_cast hPQ)
    rw [Real.log_pow, Real.log_pow] at h
    rw [div_mul_eq_mul_div, le_div_iff₀ hQr]
    linarith
  have h7 := lemma7 hx hp hper hmin _ hρ
  have hsum : (∑ i ∈ Finset.range (runs p x), ((P : ℝ) / Q) ^ i) * (Q : ℝ) ^ (runs p x - 1) =
      (E P Q (runs p x) : ℝ) := by
    unfold E
    push_cast
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i hi
    have hi' := Finset.mem_range.mp hi
    have hq : (Q : ℝ) ^ (runs p x - 1) = (Q : ℝ) ^ i * (Q : ℝ) ^ (runs p x - 1 - i) := by
      rw [← pow_add, show i + (runs p x - 1 - i) = runs p x - 1 by omega]
    rw [hq, div_pow, ← mul_assoc, div_mul_cancel₀ _ (pow_ne_zero _ hQr.ne')]
  have key : ((oddCount p x : ℝ) * (Q : ℝ) ^ (runs p x - 1)) * log 2 ≤
      (E P Q (runs p x) : ℝ) * log ((x : ℝ) + 1) := by
    calc ((oddCount p x : ℝ) * (Q : ℝ) ^ (runs p x - 1)) * log 2
        = ((oddCount p x : ℝ) * log 2) * (Q : ℝ) ^ (runs p x - 1) := by ring
      _ ≤ (log ((x : ℝ) + 1) * ∑ i ∈ Finset.range (runs p x), ((P : ℝ) / Q) ^ i) *
            (Q : ℝ) ^ (runs p x - 1) := mul_le_mul_of_nonneg_right h7 (by positivity)
      _ = (E P Q (runs p x) : ℝ) * log ((x : ℝ) + 1) := by rw [mul_assoc, hsum, mul_comm]
  by_contra hcon
  push Not at hcon
  have hlt : ((x : ℝ) + 1) ^ E P Q (runs p x) < (2 : ℝ) ^ (oddCount p x * Q ^ (runs p x - 1)) := by
    exact_mod_cast hcon
  have := Real.log_lt_log (by positivity) hlt
  rw [Real.log_pow, Real.log_pow] at this
  push_cast at this
  linarith

/-- Lemma 7 with `ρ = 65 / 41` (`3^41 < 2^65`): `2^(K 41^(m-1)) ≤ (x + 1)^(E 65 41 m)`. -/
theorem lemma7_65_41 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hper : T^[p] x = x)
    (hmin : ∀ i, x ≤ T^[i] x) :
    2 ^ (oddCount p x * 41 ^ (runs p x - 1)) ≤ (x + 1) ^ E 65 41 (runs p x) :=
  lemma7_nat hx hp hper hmin (by norm_num) (by norm_num)

end Cycles
