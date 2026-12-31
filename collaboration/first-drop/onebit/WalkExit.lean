import WalkOvershoot
namespace OneBit.Geometric
open Filter Topology
noncomputable section

variable {b x a : ℝ} {g f : Test}

theorem z_scale (b c x : ℝ) (g : Test) :
    Z b (fun y => c*g y) x = c*Z b g x := by
  apply over (fun y => Z b (fun z => c*g z) y = c*Z b g y) x
  · intro y h; simp [dead b _ h]
  · intro y h ih
    rw [next b _ h,next b g h,ih]
    ring

theorem upper (hb : 0 < b) {A C : ℝ} (n : ℕ)
    (bound : ∀ y, 0 ≤ y → f y ≤ A*g y + C*V b y) (hx : 0 ≤ x) :
    H b f n x ≤ A*H b g n x + C*V b x := by
  induction n generalizing x with
  | zero => exact bound _ hx
  | succ n ih =>
    rw [unroll _ _ hx,unroll _ _ hx,harmonic hb hx]
    have z := mono hb (g := H b f n) (h := fun y => A*H b g n y + C*V b y)
      (fun _ h => ih h) (x+b)
    rw [z_add b (f := fun y => A*H b g n y) (g := fun y => C*V b y)
      (fun _ _ => rfl),z_scale,z_scale] at z
    exact z

/-- Total mass of the geometric law. -/
theorem law (hb : 0 < b) : HasSum (fun l : ℕ => p b*q b^l) 1 := by
  obtain ⟨hl,hu⟩ := qrange hb
  have t := (hasSum_geometric_of_lt_one hl.le hu).mul_left (p b)
  rw [show 1-q b=p b by unfold q p; field_simp; ring,
    mul_inv_cancel₀ (by unfold p; positivity : p b ≠ 0)] at t
  exact t

/-- Vanishing survival probability. Inside any fixed height cutoff,
the next step has positive expected overshoot bounded away from zero.
Above that cutoff the harmonic function controls the mass. -/
theorem exit_certain (hb : 0 < b) (ha : 0 ≤ a) :
    Tendsto (fun n => H b (fun _ => 1) n a) atTop (𝓝 0) := by
  obtain ⟨hl,hu⟩ := qrange hb
  have vp := posV hb ha
  have lo (y : ℝ) (hy : 0 ≤ y) : b < (firstLost b y : ℝ)-y := by
    have e := (lost_iff hb hy (firstLost b y)).mpr le_rfl
    linarith
  have lp (y : ℝ) (hy : 0 ≤ y) : 0 ≤ loss b y :=
    mul_nonneg (by positivity) (hb.trans (lo y hy)).le
  apply tendsto_order.2
  constructor
  · intro y hy
    exact Eventually.of_forall (fun n => hy.trans
      (posH hb (g := fun _ => 1) (fun _ _ => one_pos) n ha))
  intro ε he
  let C := ε / (2*V b a)
  have cp : 0 < C := by unfold C; positivity
  let m := firstLost b (1/C)
  let A := 1/(q b^m*b)
  have ap : 0 < A := by unfold A; positivity
  have bd (y : ℝ) (hy : 0 ≤ y) : 1 ≤ A*loss b y + C*V b y := by
    rcases le_total y (1/C) with l|l
    · have le : firstLost b y ≤ m :=
        Nat.add_le_add_right (Nat.floor_mono (add_le_add_left l b)) _
      have u : q b^m*b ≤ loss b y :=
        mul_le_mul (pow_le_pow_of_le_one hl.le hu.le le) (lo y hy).le hb.le (by positivity)
      have h := mul_le_mul_of_nonneg_left u ap.le
      rw [show A*(q b^m*b)=1 by unfold A; field_simp] at h
      exact h.trans (le_add_of_nonneg_right (mul_nonneg cp.le (posV hb hy).le))
    have h := (div_le_iff₀ cp).mp (l.trans (rangeV hb hy).1)
    rw [mul_comm] at h
    exact h.trans (le_add_of_nonneg_left (mul_nonneg ap.le (lp y hy)))
  have lim : Tendsto (fun n => H b (loss b) n a) atTop (𝓝 0) :=
    (mean_loss hb ha).summable.tendsto_atTop_zero
  have sm : A*0+C*V b a < ε := by
    rw [mul_zero,zero_add,show C*V b a=ε/2 by unfold C; field_simp]
    linarith
  have ev := ((lim.const_mul A).add_const (C*V b a)).eventually (gt_mem_nhds sm)
  exact ev.mono (fun n h => (upper hb (f := fun _ => 1) n bd ha).trans_lt h)

#print axioms law
#print axioms exit_certain
end
end OneBit.Geometric
