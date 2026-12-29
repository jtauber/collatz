import Cycles.Runs
import Cycles.Floor

/-!
# The run starts of a cycle, as a sequence

Stage A of `HERCHER91_PLAN.md` (S1 and S2). From a run start `y` (an odd member whose
predecessor is even), the trajectory splits into *blocks*: a run of odd steps, then even steps,
up to and including the step that enters the next run (`blockLen`). The block positions are
`pos y j` and the run starts `start y j = T^[pos y j] y`; run `j` has `klen y j` odd steps.

For a cycle of length `p` through the run start `y`, with `m = runs p y` runs:

* `pos_runs`: the `m`-th block ends exactly at `p`, so `start_period`:
  `start y (j + m) = start y j`, and `sum_klen`: `∑_{j<m} klen y j = oddCount p y`;
* `klen_log` (Lemma 8): `klen y j · log 2 ≤ log (start y j + 1)`;
* `start_log` (Lemma 20, with `ρ ≥ log₂ 3`): `log (start y (j+1) + 1) ≤ ρ log (start y j + 1)`;
* `cor5_runs` (Corollary 5, one run at a time): `2^p ∏_{j<m} s_j ≤ 3^K ∏_{j<m} (s_j + 1)`, so
  `lam_le_sum_inv`: `p log 2 − K log 3 ≤ ∑_{j<m} 1 / s_j`.

* `start_floor`: every run start is a member of the cycle (`start y j = T^[pos y j] y`), so with
  `Unreachable X0 y` (from Barina's verification, `X0 = 2^71 - 1`) every `s_j > X0`.
-/

namespace Cycles

open Terras Real

/-! ### One block -/

open Classical in
/-- The first step from `y` that enters a run, or `0` if there is none. -/
noncomputable def firstEnter (y : ℕ) : ℕ :=
  if h : ∃ i, enters (T^[i] y) = 1 then Nat.find h else 0

/-- The block from `y`: its steps up to and including the first one that enters a run. -/
noncomputable def blockLen (y : ℕ) : ℕ := firstEnter y + 1

lemma one_le_blockLen (y : ℕ) : 1 ≤ blockLen y := by unfold blockLen; omega

/-- From an odd `y` the block is `k ≥ 1` odd steps, then `j ≥ 1` even ones, ending at an odd
member. -/
lemma block_spec {y : ℕ} (hy : y % 2 = 1) : ∃ k j, 1 ≤ k ∧ 1 ≤ j ∧
    (∀ i < k, T^[i] y % 2 = 1) ∧ (∀ i < j, T^[k + i] y % 2 = 0) ∧ T^[k + j] y % 2 = 1 ∧
    blockLen y = k + j := by
  obtain ⟨k, j, hk1, hj1, hodd, hev, hjo⟩ := first_run hy
  refine ⟨k, j, hk1, hj1, hodd, hev, hjo, ?_⟩
  have hent : enters (T^[k + j - 1] y) = 1 := by
    have h1 := hev (j - 1) (by omega)
    rw [show k + (j - 1) = k + j - 1 by omega] at h1
    have h2 : T (T^[k + j - 1] y) % 2 = 1 := by
      rw [T_iterate_succ, show k + j - 1 + 1 = k + j by omega]
      exact hjo
    unfold enters
    rw [ite_eq_left ⟨h1, h2⟩]
  have hex : ∃ i, enters (T^[i] y) = 1 := ⟨_, hent⟩
  have hmin : ∀ i < k + j - 1, ¬enters (T^[i] y) = 1 := by
    intro i hi he
    unfold enters at he
    by_cases hc : T^[i] y % 2 = 0 ∧ T (T^[i] y) % 2 = 1
    · obtain ⟨h1, h2⟩ := hc
      rw [T_iterate_succ] at h2
      by_cases hik : i < k
      · have := hodd i hik
        omega
      · have := hev (i + 1 - k) (by omega)
        rw [show k + (i + 1 - k) = i + 1 by omega] at this
        omega
    · rw [ite_eq_right hc] at he
      omega
  have hfind : Nat.find hex = k + j - 1 := (Nat.find_eq_iff hex).mpr ⟨hent, hmin⟩
  unfold blockLen firstEnter
  rw [dite_eq_left hex, hfind]
  omega

lemma block_odd {y : ℕ} (hy : y % 2 = 1) : T^[blockLen y] y % 2 = 1 := by
  obtain ⟨k, j, -, -, -, -, hjo, hb⟩ := block_spec hy
  rwa [hb]

lemma block_runs {y : ℕ} (hy : y % 2 = 1) : runs (blockLen y) y = 1 := by
  obtain ⟨k, j, -, hj1, hodd, hev, hjo, hb⟩ := block_spec hy
  rw [hb]
  exact runs_first hj1 hodd hev hjo

/-- Inside a block, an odd member follows an odd one: no run starts strictly inside. -/
lemma block_inner {y o : ℕ} (hy : y % 2 = 1) (h0 : 0 < o) (h1 : o < blockLen y)
    (ho : T^[o] y % 2 = 1) : T^[o - 1] y % 2 = 1 := by
  obtain ⟨k, j, -, -, hodd, hev, -, hb⟩ := block_spec hy
  by_cases hok : o < k
  · exact hodd _ (by omega)
  · have := hev (o - k) (by omega)
    rw [show k + (o - k) = o by omega] at this
    omega

/-- Even steps halve. -/
lemma even_steps_eq {y k : ℕ} : ∀ {j : ℕ}, (∀ i < j, T^[k + i] y % 2 = 0) →
    2 ^ j * T^[k + j] y = T^[k] y
  | 0, _ => by simp
  | j + 1, hev => by
    have h := two_mul_T_of_even (hev j (by omega))
    have ih := even_steps_eq (j := j) (fun i hi => hev i (by omega))
    rw [← add_assoc, ← T_iterate_succ, pow_succ, mul_assoc, h, ih]

/-- Corollary 5 for one block from an odd `y` to the next run start `y'`, with `k` odd steps:
`2^(blockLen) y' ≤ 3^k (y + 1)`. -/
lemma block_cor5 {y : ℕ} (hy : y % 2 = 1) :
    2 ^ blockLen y * T^[blockLen y] y ≤ 3 ^ oddCount (blockLen y) y * (y + 1) := by
  obtain ⟨k, j, -, -, hodd, hev, -, hb⟩ := block_spec hy
  have hoc : oddCount (k + j) y = k := by rw [(even_run hev).2, oddCount_of_odd hodd]
  have hrun := odd_run hodd
  have hhalf := even_steps_eq hev
  rw [hb, hoc, pow_add, mul_assoc, hhalf, ← hrun]
  exact Nat.mul_le_mul_left _ (Nat.le_succ _)

/-- Lemmas 8 and 20 for one block: `k log 2 ≤ log (y + 1)`, and the next run start `y'` has
`log (y' + 1) ≤ ρ log (y + 1)`. -/
lemma block_log {y : ℕ} (hy : y % 2 = 1) (ρ : ℝ) (hρ : log 3 ≤ ρ * log 2) :
    (oddCount (blockLen y) y : ℝ) * log 2 ≤ log ((y : ℝ) + 1) ∧
      log ((T^[blockLen y] y : ℝ) + 1) ≤ ρ * log ((y : ℝ) + 1) := by
  obtain ⟨k, j, -, -, hodd, hev, -, hb⟩ := block_spec hy
  have hoc : oddCount (k + j) y = k := by rw [(even_run hev).2, oddCount_of_odd hodd]
  rw [hb, hoc]
  exact run_log hodd hev ρ hρ

/-! ### Run starts -/

/-- `pos y j`: where the `j`-th block from `y` starts. -/
noncomputable def pos (y : ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => pos y j + blockLen (T^[pos y j] y)

/-- `start y j`: the `j`-th run start from `y`. -/
noncomputable def start (y j : ℕ) : ℕ := T^[pos y j] y

/-- `klen y j`: the number of odd steps of the `j`-th run from `y`. -/
noncomputable def klen (y j : ℕ) : ℕ := oddCount (blockLen (start y j)) (start y j)

@[simp] lemma pos_zero (y : ℕ) : pos y 0 = 0 := rfl

@[simp] lemma start_zero (y : ℕ) : start y 0 = y := rfl

lemma pos_succ (y j : ℕ) : pos y (j + 1) = pos y j + blockLen (start y j) := rfl

lemma start_succ (y j : ℕ) : start y (j + 1) = T^[blockLen (start y j)] (start y j) :=
  (iter_add (pos y j) (blockLen (start y j)) y).symm

lemma le_pos (y : ℕ) : ∀ j, j ≤ pos y j
  | 0 => le_rfl
  | j + 1 => by
    have := le_pos y j
    have := one_le_blockLen (start y j)
    rw [pos_succ]
    omega

lemma start_odd {y : ℕ} (hy : y % 2 = 1) : ∀ j, start y j % 2 = 1
  | 0 => hy
  | j + 1 => by
    rw [start_succ]
    exact block_odd (start_odd hy j)

lemma runs_pos {y : ℕ} (hy : y % 2 = 1) : ∀ j, runs (pos y j) y = j
  | 0 => rfl
  | j + 1 => by
    rw [pos_succ, runs_add, runs_pos hy j]
    exact congrArg (j + ·) (block_runs (start_odd hy j))

lemma oddCount_pos (y : ℕ) : ∀ j, oddCount (pos y j) y = ∑ i ∈ Finset.range j, klen y i
  | 0 => rfl
  | j + 1 => by
    rw [pos_succ, oddCount_add, oddCount_pos y j, Finset.sum_range_succ]
    rfl

/-! ### Around a cycle -/

/-- For a cycle of length `p` through the run start `y`, the blocks end exactly at `p` after
`runs p y` of them. -/
theorem pos_runs {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) : pos y (runs p y) = p := by
  classical
  have hex : ∃ j, p < pos y (j + 1) := ⟨p, by have := le_pos y (p + 1); omega⟩
  have hlt : p < pos y (Nat.find hex + 1) := Nat.find_spec hex
  have hle : pos y (Nat.find hex) ≤ p := by
    rcases Nat.eq_zero_or_pos (Nat.find hex) with h0 | h0
    · rw [h0, pos_zero]
      omega
    · have := Nat.find_min hex (show Nat.find hex - 1 < Nat.find hex by omega)
      rw [show Nat.find hex - 1 + 1 = Nat.find hex by omega] at this
      omega
  set j := Nat.find hex
  have hblk : p - pos y j < blockLen (start y j) := by
    rw [pos_succ] at hlt
    omega
  have heq : pos y j = p := by
    by_contra hne
    have hTo : T^[p - pos y j] (start y j) = y := by
      unfold start
      rw [iter_add, show pos y j + (p - pos y j) = p by omega, hper]
    have hodd := block_inner (start_odd hy j) (by omega) hblk (by rw [hTo]; exact hy)
    have hT1 : T^[p - pos y j - 1] (start y j) = T^[p - 1] y := by
      unfold start
      rw [iter_add, show pos y j + (p - pos y j - 1) = p - 1 by omega]
    rw [hT1] at hodd
    omega
  have hr : runs p y = j := by
    rw [← heq]
    exact runs_pos hy j
  rw [hr, heq]

lemma pos_add_period {y p m : ℕ} (hper : T^[p] y = y) (hm : pos y m = p) :
    ∀ j, pos y (j + m) = pos y j + p
  | 0 => by rw [zero_add, hm, pos_zero, zero_add]
  | j + 1 => by
    rw [show j + 1 + m = j + m + 1 by omega, pos_succ, pos_succ]
    unfold start
    rw [pos_add_period hper hm j, Function.iterate_add_apply, hper]
    omega

/-- The run starts of a cycle repeat with period `m = runs p y`. -/
theorem start_period {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) (j : ℕ) : start y (j + runs p y) = start y j := by
  unfold start
  rw [pos_add_period hper (pos_runs hy hp hper hpred) j, Function.iterate_add_apply, hper]

/-- The odd steps of the runs add up to `K`. -/
theorem sum_klen {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) :
    ∑ j ∈ Finset.range (runs p y), klen y j = oddCount p y := by
  rw [← oddCount_pos y, pos_runs hy hp hper hpred]

/-- **Lemma 8** for every run: `k_j log 2 ≤ log (s_j + 1)`. -/
theorem klen_log {y : ℕ} (hy : y % 2 = 1) (j : ℕ) :
    (klen y j : ℝ) * log 2 ≤ log ((start y j : ℝ) + 1) :=
  (block_log (start_odd hy j) 2 (by
    have : log 3 ≤ log 4 := Real.log_le_log (by norm_num) (by norm_num)
    rw [show (4 : ℝ) = 2 ^ 2 by norm_num, Real.log_pow] at this
    push_cast at this
    linarith)).1

/-- **Lemma 20** for every run, with `ρ ≥ log₂ 3`: `log (s_(j+1) + 1) ≤ ρ log (s_j + 1)`. -/
theorem start_log {y : ℕ} (hy : y % 2 = 1) (ρ : ℝ) (hρ : log 3 ≤ ρ * log 2) (j : ℕ) :
    log ((start y (j + 1) : ℝ) + 1) ≤ ρ * log ((start y j : ℝ) + 1) := by
  rw [start_succ]
  exact (block_log (start_odd hy j) ρ hρ).2

/-- The floor for every run start: `X0 < s_j`. -/
lemma start_floor {X0 y : ℕ} (h : Unreachable X0 y) (j : ℕ) : X0 < start y j :=
  h.floor (pos y j)

/-- Lemma 8 summed round the cycle: `K log 2 ≤ ∑_{j<m} log (s_j + 1)`. -/
theorem sum_log_start {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) :
    (oddCount p y : ℝ) * log 2 ≤ ∑ j ∈ Finset.range (runs p y), log ((start y j : ℝ) + 1) := by
  rw [← sum_klen hy hp hper hpred]
  push_cast
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum (fun j _ => klen_log hy j)

/-! ### Corollary 5, one run at a time -/

lemma cor5_pos {y : ℕ} (hy : y % 2 = 1) : ∀ j,
    2 ^ pos y j * ∏ i ∈ Finset.range j, start y (i + 1) ≤
      3 ^ oddCount (pos y j) y * ∏ i ∈ Finset.range j, (start y i + 1)
  | 0 => by simp
  | j + 1 => by
    have ih := cor5_pos hy j
    have hb := block_cor5 (start_odd hy j)
    rw [← start_succ] at hb
    rw [pos_succ, oddCount_add, Finset.prod_range_succ, Finset.prod_range_succ]
    change 2 ^ (pos y j + blockLen (start y j)) *
        ((∏ i ∈ Finset.range j, start y (i + 1)) * start y (j + 1)) ≤
      3 ^ (oddCount (pos y j) y + oddCount (blockLen (start y j)) (start y j)) *
        ((∏ i ∈ Finset.range j, (start y i + 1)) * (start y j + 1))
    calc 2 ^ (pos y j + blockLen (start y j)) *
          ((∏ i ∈ Finset.range j, start y (i + 1)) * start y (j + 1))
        = (2 ^ pos y j * ∏ i ∈ Finset.range j, start y (i + 1)) *
            (2 ^ blockLen (start y j) * start y (j + 1)) := by ring
      _ ≤ (3 ^ oddCount (pos y j) y * ∏ i ∈ Finset.range j, (start y i + 1)) *
            (3 ^ oddCount (blockLen (start y j)) (start y j) * (start y j + 1)) :=
          Nat.mul_le_mul ih hb
      _ = _ := by ring

lemma prod_shift (f : ℕ → ℕ) (m : ℕ) (h : f m = f 0) :
    ∏ i ∈ Finset.range m, f (i + 1) = ∏ i ∈ Finset.range m, f i := by
  rcases m with _ | m
  · rfl
  · rw [Finset.prod_range_succ, Finset.prod_range_succ', h]

/-- **Corollary 5, one run at a time**, in ℕ: `2^p ∏_{j<m} s_j ≤ 3^K ∏_{j<m} (s_j + 1)`. -/
theorem cor5_runs {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) :
    2 ^ p * ∏ j ∈ Finset.range (runs p y), start y j ≤
      3 ^ oddCount p y * ∏ j ∈ Finset.range (runs p y), (start y j + 1) := by
  have h := cor5_pos hy (runs p y)
  rwa [pos_runs hy hp hper hpred,
    prod_shift (start y) _ (by simpa using start_period hy hp hper hpred 0)] at h

lemma log_succ_sub_log_le {s : ℝ} (hs : 0 < s) : log (s + 1) - log s ≤ 1 / s := by
  rw [← Real.log_div (by positivity) hs.ne']
  have h1 := Real.log_le_sub_one_of_pos (show 0 < (s + 1) / s by positivity)
  have h2 : (s + 1) / s - 1 = 1 / s := by field_simp; ring
  linarith

/-- **Corollary 5, one run at a time**: `Λ = p log 2 − K log 3 ≤ ∑_{j<m} 1 / s_j`. -/
theorem lam_le_sum_inv {y p : ℕ} (hy : y % 2 = 1) (hp : 0 < p) (hper : T^[p] y = y)
    (hpred : T^[p - 1] y % 2 = 0) :
    (p : ℝ) * log 2 - (oddCount p y : ℝ) * log 3 ≤
      ∑ j ∈ Finset.range (runs p y), 1 / (start y j : ℝ) := by
  have hpos : ∀ j, (0 : ℝ) < start y j := fun j => by
    have := start_odd hy j
    exact_mod_cast (show 0 < start y j by omega)
  have h := cor5_runs hy hp hper hpred
  have hR : (2 : ℝ) ^ p * ∏ j ∈ Finset.range (runs p y), (start y j : ℝ) ≤
      (3 : ℝ) ^ oddCount p y * ∏ j ∈ Finset.range (runs p y), ((start y j : ℝ) + 1) := by
    exact_mod_cast h
  have hP : 0 < ∏ j ∈ Finset.range (runs p y), (start y j : ℝ) :=
    Finset.prod_pos (fun j _ => hpos j)
  have hl := Real.log_le_log (by positivity) hR
  rw [Real.log_mul (by positivity) hP.ne', Real.log_mul (by positivity) (by positivity),
    Real.log_pow, Real.log_pow,
    Real.log_prod (fun j _ => (hpos j).ne'),
    Real.log_prod (fun j _ => (show (start y j : ℝ) + 1 ≠ 0 by linarith [hpos j]))] at hl
  have hsum : ∑ j ∈ Finset.range (runs p y), (log ((start y j : ℝ) + 1) - log (start y j : ℝ)) ≤
      ∑ j ∈ Finset.range (runs p y), 1 / (start y j : ℝ) :=
    Finset.sum_le_sum (fun j _ => log_succ_sub_log_le (hpos j))
  rw [Finset.sum_sub_distrib] at hsum
  linarith

end Cycles
