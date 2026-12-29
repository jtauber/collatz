import Mathlib

/-!
# The window and the two floors

Stage B of `HERCHER91_PLAN.md` (S3 and S4): two lemmas about real sequences, with no Collatz
in them. Write `G r = 1 + ρ + ⋯ + ρ^(r-1)`.

* `max_window` (S3, the corrigendum's window): for `x` with period `m`, the window of `m₂`
  consecutive terms with the largest sum has `m · Σ_window x ≥ m₂ · Σ_cycle x`, and the term
  just before it is at most its last term. So along a chain `x (j+1) ≤ ρ x j` the window closes
  up: its first term is at most `ρ` times its last (`window_close`).
* `two_floors` (S4): if `y₀, …, y_(r-1)` is a chain `y (j+1) ≤ ρ y j` closed up by
  `y₀ ≤ ρ y_(r-1)`, with `ρ ≥ 1` and `Σ y ≥ v G r`, then every `y_j ≥ v`, and all but at most one
  are `≥ c v` with `c = (1 + ρ)/2`.
* `window_two_floors`: the two together, for a periodic chain; `sum_le_one_plus_rest` turns
  "one term is small, the rest are smaller" into a bound on a sum.

`two_floors` replaces the corrigendum's convexity argument. Its proof: on the cycle that the
chain closes up into, `y_(a+j) ≤ ρ^j y_a`, so `Σ y ≤ y_a G r` (first floor); and splitting the
cycle at `a` and `a + d` gives `Σ y ≤ y_a G d + y_(a+d) G (r-d)`, while
`c (G d + G (r-d)) ≤ G r`, so `y_a` and `y_(a+d)` are not both below `c v` (second floor).
-/

namespace Cycles

open Finset

/-! ### Sums along periodic sequences -/

/-- Moving a window of `m₂` terms on by one adds its next term and drops its first. -/
lemma window_succ (x : ℕ → ℝ) (m2 t : ℕ) :
    ∑ j ∈ range m2, x (t + 1 + j) + x t = ∑ j ∈ range m2, x (t + j) + x (t + m2) := by
  have h1 : ∑ j ∈ range (m2 + 1), x (t + j) = ∑ j ∈ range m2, x (t + j) + x (t + m2) :=
    sum_range_succ _ _
  have h2 : ∑ j ∈ range (m2 + 1), x (t + j) = ∑ j ∈ range m2, x (t + (j + 1)) + x (t + 0) :=
    sum_range_succ' _ _
  have h3 : ∑ j ∈ range m2, x (t + 1 + j) = ∑ j ∈ range m2, x (t + (j + 1)) :=
    sum_congr rfl (fun j _ => by rw [add_assoc, add_comm 1 j])
  rw [add_zero] at h2
  linarith

/-- A sum over a whole period does not depend on where it starts. -/
lemma sum_shift_period {x : ℕ → ℝ} {m : ℕ} (hx : ∀ j, x (j + m) = x j) (a : ℕ) :
    ∑ j ∈ range m, x (a + j) = ∑ j ∈ range m, x j := by
  induction a with
  | zero => simp
  | succ a ih =>
    have h := window_succ x m a
    rw [hx, ih] at h
    linarith

/-! ### S3: the window -/

/-- **The window** (S3). For `x` with period `m ≥ 1` and any `m₂` there is a start `s ≥ 1` with
`m₂ Σ_(j<m) x_j ≤ m Σ_(j<m₂) x_(s+j)` and `x_(s-1) ≤ x_(s+m₂-1)`: the window with the largest
sum. -/
theorem max_window {x : ℕ → ℝ} {m : ℕ} (hm : 0 < m) (hx : ∀ j, x (j + m) = x j) (m2 : ℕ) :
    ∃ s, 1 ≤ s ∧ (m2 : ℝ) * ∑ j ∈ range m, x j ≤ (m : ℝ) * ∑ j ∈ range m2, x (s + j) ∧
      x (s - 1) ≤ x (s + m2 - 1) := by
  set S : ℕ → ℝ := fun t => ∑ j ∈ range m2, x (t + j) with hS
  have hSper : Function.Periodic S m := fun t => by
    simp only [hS]
    exact sum_congr rfl (fun j _ => by rw [show t + m + j = t + j + m by omega, hx])
  obtain ⟨s0, -, hmax⟩ := (range m).exists_max_image S ⟨0, mem_range.mpr hm⟩
  have hmax' : ∀ t, S t ≤ S s0 := fun t => by
    rw [← hSper.map_mod_nat t]
    exact hmax _ (mem_range.mpr (Nat.mod_lt t hm))
  have htotal : ∑ t ∈ range m, S t = (m2 : ℝ) * ∑ j ∈ range m, x j := by
    simp only [hS]
    rw [sum_comm]
    have : ∀ j ∈ range m2, ∑ t ∈ range m, x (t + j) = ∑ t ∈ range m, x t := fun j _ => by
      rw [← sum_shift_period hx j]
      exact sum_congr rfl (fun t _ => by rw [add_comm])
    rw [sum_congr rfl this, sum_const, card_range, nsmul_eq_mul]
  have havg : ∑ t ∈ range m, S t ≤ (m : ℝ) * S s0 := by
    calc ∑ t ∈ range m, S t ≤ ∑ _t ∈ range m, S s0 := sum_le_sum (fun t _ => hmax' t)
      _ = (m : ℝ) * S s0 := by rw [sum_const, card_range, nsmul_eq_mul]
  refine ⟨s0 + m, by omega, ?_, ?_⟩
  · have h : S (s0 + m) = S s0 := hSper s0
    simp only [hS] at h
    rw [h]
    linarith
  · have hstep := window_succ x m2 (s0 + m - 1)
    rw [show s0 + m - 1 + 1 = s0 + m by omega] at hstep
    have h1 : S (s0 + m - 1) ≤ S (s0 + m) := by
      rw [hSper s0]
      exact hmax' _
    simp only [hS] at h1
    rw [show s0 + m + m2 - 1 = s0 + m - 1 + m2 by omega]
    linarith

/-- Along a chain `x (j+1) ≤ ρ x j` (`ρ ≥ 0`), the window closes up: `x_s ≤ ρ x_(s+m₂-1)`. -/
lemma window_close {x : ℕ → ℝ} {ρ : ℝ} (hρ : 0 ≤ ρ) (hstep : ∀ j, x (j + 1) ≤ ρ * x j)
    {s m2 : ℕ} (hs : 1 ≤ s) (hend : x (s - 1) ≤ x (s + m2 - 1)) : x s ≤ ρ * x (s + m2 - 1) := by
  have h := hstep (s - 1)
  rw [show s - 1 + 1 = s by omega] at h
  exact h.trans (mul_le_mul_of_nonneg_left hend hρ)

/-! ### S4: the two floors -/

/-- Along a chain `z (i+1) ≤ ρ z i` (`ρ ≥ 0`): `z_(a+j) ≤ ρ^j z_a`. -/
lemma chain_le {z : ℕ → ℝ} {ρ : ℝ} (hρ : 0 ≤ ρ) (hstep : ∀ i, z (i + 1) ≤ ρ * z i) (a : ℕ) :
    ∀ j, z (a + j) ≤ ρ ^ j * z a
  | 0 => by simp
  | j + 1 => by
    have ih := chain_le hρ hstep a j
    calc z (a + (j + 1)) = z (a + j + 1) := by rw [add_assoc]
      _ ≤ ρ * z (a + j) := hstep _
      _ ≤ ρ * (ρ ^ j * z a) := mul_le_mul_of_nonneg_left ih hρ
      _ = ρ ^ (j + 1) * z a := by ring

lemma sum_chain_le {z : ℕ → ℝ} {ρ : ℝ} (hρ : 0 ≤ ρ) (hstep : ∀ i, z (i + 1) ≤ ρ * z i)
    (a d : ℕ) : ∑ j ∈ range d, z (a + j) ≤ z a * ∑ j ∈ range d, ρ ^ j := by
  rw [mul_sum]
  exact sum_le_sum (fun j _ => by rw [mul_comm]; exact chain_le hρ hstep a j)

lemma one_le_geom {ρ : ℝ} (hρ : 0 ≤ ρ) {n : ℕ} (hn : 1 ≤ n) : 1 ≤ ∑ i ∈ range n, ρ ^ i := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  rw [sum_range_succ', pow_zero]
  have : 0 ≤ ∑ i ∈ range k, ρ ^ (i + 1) := sum_nonneg (fun i _ => pow_nonneg hρ _)
  linarith

/-- `G r = G d + ρ^d G (r-d)`. -/
lemma geom_split (ρ : ℝ) {d r : ℕ} (hd : d ≤ r) :
    ∑ i ∈ range r, ρ ^ i = ∑ i ∈ range d, ρ ^ i + ρ ^ d * ∑ i ∈ range (r - d), ρ ^ i := by
  have h := sum_range_add (fun i => ρ ^ i) d (r - d)
  rw [show d + (r - d) = r by omega] at h
  rw [h, mul_sum]
  congr 1
  exact sum_congr rfl (fun i _ => pow_add ρ d i)

/-- `c (G d + G (r-d)) ≤ G r` for `1 ≤ d < r`, `ρ ≥ 1` and `c = (1 + ρ)/2`. -/
lemma geom_two_floors {ρ : ℝ} (hρ : 1 ≤ ρ) {d r : ℕ} (hd : 1 ≤ d) (hdr : d < r) :
    (1 + ρ) / 2 * (∑ i ∈ range d, ρ ^ i + ∑ i ∈ range (r - d), ρ ^ i) ≤
      ∑ i ∈ range r, ρ ^ i := by
  rw [geom_split ρ hdr.le]
  set A := ∑ i ∈ range d, ρ ^ i
  set B := ∑ i ∈ range (r - d), ρ ^ i
  have hA : A * (ρ - 1) = ρ ^ d - 1 := geom_sum_mul ρ d
  have hB : 1 ≤ B := one_le_geom (by linarith) (by omega)
  have hQ : ρ ≤ ρ ^ d := le_self_pow₀ hρ (by omega)
  nlinarith [mul_nonneg (sub_nonneg.mpr hB) (show 0 ≤ 2 * ρ ^ d - 1 - ρ by linarith)]

/-- **Two floors, on a cycle.** If `z` has period `r ≥ 1`, `z (i+1) ≤ ρ z i` for every `i`
(`ρ ≥ 1`) and `v G r ≤ Σ_(j<r) z_j`, then every `z_a ≥ v`, and of two members `d` apart
(`1 ≤ d < r`) at least one is `≥ c v`, `c = (1 + ρ)/2`. -/
theorem two_floors_periodic {z : ℕ → ℝ} {r : ℕ} {ρ v : ℝ} (hr : 0 < r)
    (hper : ∀ i, z (i + r) = z i) (hρ : 1 ≤ ρ) (hstep : ∀ i, z (i + 1) ≤ ρ * z i)
    (hsum : v * ∑ i ∈ range r, ρ ^ i ≤ ∑ j ∈ range r, z j) :
    (∀ a, v ≤ z a) ∧
      ∀ a d, 1 ≤ d → d < r → (1 + ρ) / 2 * v ≤ z a ∨ (1 + ρ) / 2 * v ≤ z (a + d) := by
  have hρ0 : 0 ≤ ρ := by linarith
  have hrot := sum_shift_period hper
  have hlow : ∀ a, v ≤ z a := by
    intro a
    have h1 := sum_chain_le hρ0 hstep a r
    rw [hrot] at h1
    have hG := one_le_geom hρ0 hr
    by_contra h
    push Not at h
    have : z a * ∑ i ∈ range r, ρ ^ i < v * ∑ i ∈ range r, ρ ^ i :=
      mul_lt_mul_of_pos_right h (by linarith)
    linarith
  refine ⟨hlow, fun a d hd1 hdr => ?_⟩
  by_cases hv : v ≤ 0
  · left
    have := hlow a
    nlinarith
  push Not at hv
  by_contra hcon
  push Not at hcon
  obtain ⟨ha, had⟩ := hcon
  have hsplit : ∑ j ∈ range r, z (a + j) =
      ∑ j ∈ range d, z (a + j) + ∑ j ∈ range (r - d), z (a + d + j) := by
    have h := sum_range_add (fun j => z (a + j)) d (r - d)
    rw [show d + (r - d) = r by omega] at h
    rw [h]
    congr 1
    exact sum_congr rfl (fun j _ => by rw [add_assoc])
  rw [hrot] at hsplit
  have h1 := sum_chain_le hρ0 hstep a d
  have h2 := sum_chain_le hρ0 hstep (a + d) (r - d)
  have hkey := geom_two_floors hρ hd1 hdr
  set A := ∑ i ∈ range d, ρ ^ i
  set B := ∑ i ∈ range (r - d), ρ ^ i
  have hA0 : 0 ≤ A := sum_nonneg (fun i _ => pow_nonneg hρ0 i)
  have hB1 : 1 ≤ B := one_le_geom hρ0 (by omega)
  have e1 : z a * A ≤ (1 + ρ) / 2 * v * A := mul_le_mul_of_nonneg_right ha.le hA0
  have e2 : z (a + d) * B < (1 + ρ) / 2 * v * B := mul_lt_mul_of_pos_right had (by linarith)
  have e3 : v * ((1 + ρ) / 2 * (A + B)) ≤ v * ∑ i ∈ range r, ρ ^ i :=
    mul_le_mul_of_nonneg_left hkey hv.le
  nlinarith

lemma succ_mod_cases (i : ℕ) {r : ℕ} (hr : 0 < r) :
    (i % r + 1 < r ∧ (i + 1) % r = i % r + 1) ∨ (i % r = r - 1 ∧ (i + 1) % r = 0) := by
  have h1 := Nat.mod_add_div i r
  have h2 := Nat.mod_lt i hr
  have h3 : (i + 1) % r = (i % r + 1) % r := by
    conv_lhs => rw [← h1]
    rw [show i % r + r * (i / r) + 1 = i % r + 1 + r * (i / r) by ring, Nat.add_mul_mod_self_left]
  rcases Nat.lt_or_ge (i % r + 1) r with h | h
  · exact Or.inl ⟨h, by rw [h3, Nat.mod_eq_of_lt h]⟩
  · exact Or.inr ⟨by omega, by rw [h3, show i % r + 1 = r by omega, Nat.mod_self]⟩

/-- **Two floors** (S4). Let `y_0, …, y_(r-1)` (`r ≥ 1`) satisfy `y_(j+1) ≤ ρ y_j`,
`y_0 ≤ ρ y_(r-1)`, `ρ ≥ 1` and `Σ y_j ≥ v G r`. Then every `y_j ≥ v`, and every `y_j` but at
most one (`y_(j₀)`) is `≥ c v`, with `c = (1 + ρ)/2`. -/
theorem two_floors {y : ℕ → ℝ} {r : ℕ} {ρ v : ℝ} (hr : 0 < r) (hρ : 1 ≤ ρ)
    (hstep : ∀ j, j + 1 < r → y (j + 1) ≤ ρ * y j) (hclose : y 0 ≤ ρ * y (r - 1))
    (hsum : v * ∑ i ∈ range r, ρ ^ i ≤ ∑ j ∈ range r, y j) :
    (∀ j < r, v ≤ y j) ∧ ∃ j0 < r, ∀ j < r, j ≠ j0 → (1 + ρ) / 2 * v ≤ y j := by
  set z : ℕ → ℝ := fun i => y (i % r) with hz
  have hzy : ∀ j < r, z j = y j := fun j hj => by simp only [hz, Nat.mod_eq_of_lt hj]
  have hper : ∀ i, z (i + r) = z i := fun i => by simp only [hz, Nat.add_mod_right]
  have hzstep : ∀ i, z (i + 1) ≤ ρ * z i := fun i => by
    simp only [hz]
    rcases succ_mod_cases i hr with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · rw [h2]
      exact hstep _ h1
    · rw [h2, h1]
      exact hclose
  have hzsum : v * ∑ i ∈ range r, ρ ^ i ≤ ∑ j ∈ range r, z j := by
    rwa [sum_congr rfl (fun j hj => hzy j (mem_range.mp hj))]
  obtain ⟨hlow, hpair⟩ := two_floors_periodic hr hper hρ hzstep hzsum
  have hpair' : ∀ j k, j < r → k < r → j ≠ k →
      (1 + ρ) / 2 * v ≤ y j ∨ (1 + ρ) / 2 * v ≤ y k := by
    intro j k hj hk hjk
    rcases Nat.lt_or_gt_of_ne hjk with h | h
    · have := hpair j (k - j) (by omega) (by omega)
      rwa [show j + (k - j) = k by omega, hzy j hj, hzy k hk] at this
    · have := hpair k (j - k) (by omega) (by omega)
      rwa [show k + (j - k) = j by omega, hzy j hj, hzy k hk, or_comm] at this
  refine ⟨fun j hj => hzy j hj ▸ hlow j, ?_⟩
  by_cases hex : ∃ j0 < r, y j0 < (1 + ρ) / 2 * v
  · obtain ⟨j0, hj0, hlt⟩ := hex
    refine ⟨j0, hj0, fun j hj hne => ?_⟩
    rcases hpair' j j0 hj hj0 hne with h | h
    · exact h
    · linarith
  · push Not at hex
    exact ⟨0, hr, fun j hj _ => hex j hj⟩

/-- One term at most `A` and the other `r - 1` at most `B`: the sum is at most `A + (r-1) B`. -/
lemma sum_le_one_plus_rest {g : ℕ → ℝ} {r j0 : ℕ} {A B : ℝ} (hj0 : j0 < r) (hA : g j0 ≤ A)
    (hB : ∀ j < r, j ≠ j0 → g j ≤ B) : ∑ j ∈ range r, g j ≤ A + ((r - 1 : ℕ) : ℝ) * B := by
  have hmem : j0 ∈ range r := mem_range.mpr hj0
  rw [← add_sum_erase _ _ hmem]
  have hrest : ∑ j ∈ (range r).erase j0, g j ≤ ((range r).erase j0).card • B :=
    sum_le_card_nsmul _ _ _ (fun j hj =>
      hB j (mem_range.mp (mem_of_mem_erase hj)) (ne_of_mem_erase hj))
  rw [card_erase_of_mem hmem, card_range, nsmul_eq_mul] at hrest
  linarith

/-- **The window with two floors**, for a periodic chain: `x` with period `m ≥ 1`,
`x (j+1) ≤ ρ x j` for every `j` (`ρ ≥ 1`), and `1 ≤ m₂`. There is a window `s, …, s+m₂-1` with
`m₂ Σ_(j<m) x_j ≤ m Σ_window x`, and for every `v` with `v G m₂ ≤ Σ_window x`, every window
term is `≥ v` and all but at most one are `≥ c v`. -/
theorem window_two_floors {x : ℕ → ℝ} {m m2 : ℕ} {ρ : ℝ} (hm : 0 < m) (hm2 : 1 ≤ m2)
    (hx : ∀ j, x (j + m) = x j) (hρ : 1 ≤ ρ) (hstep : ∀ j, x (j + 1) ≤ ρ * x j) :
    ∃ s, (m2 : ℝ) * ∑ j ∈ range m, x j ≤ (m : ℝ) * ∑ j ∈ range m2, x (s + j) ∧
      ∀ v : ℝ, v * ∑ i ∈ range m2, ρ ^ i ≤ ∑ j ∈ range m2, x (s + j) →
        (∀ j < m2, v ≤ x (s + j)) ∧
          ∃ j0 < m2, ∀ j < m2, j ≠ j0 → (1 + ρ) / 2 * v ≤ x (s + j) := by
  obtain ⟨s, hs1, havg, hend⟩ := max_window hm hx m2
  refine ⟨s, havg, fun v hv => two_floors (y := fun j => x (s + j)) (by omega) hρ
    (fun j _ => by rw [← add_assoc]; exact hstep _) ?_ hv⟩
  have h := window_close (by linarith) hstep hs1 hend
  rwa [show s + m2 - 1 = s + (m2 - 1) by omega, ← add_zero s] at h

end Cycles
