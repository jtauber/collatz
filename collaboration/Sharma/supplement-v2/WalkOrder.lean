import WalkReduction
namespace OneBit.Geometric
open Filter Topology Cone
noncomputable section

def pin : Test := fun x => if x < 1 then 1 else 0
def Ordered (f g : Test) : Prop :=
  ∀ x : ℝ, 0 ≤ x → f (x+1)*g x ≤ g (x+1)*f x

variable {b x a : ℝ} {f g : Test}

theorem zpin (hb : 0 < b) (hx : 0 ≤ x) :
    Z b pin x = p b*q b^⌊x⌋₊ := by
  revert hx
  apply over (fun y => 0 ≤ y → Z b pin y = p b*q b^⌊y⌋₊) x
  · intro y h hy; linarith
  intro y hy ih _
  rw [next b pin hy]
  rcases lt_or_ge y 1 with h|h
  · rw [dead b _ (by linarith : y-1<0), Nat.floor_eq_zero.mpr h]
    simp [pin,h,p]
  rw [ih (by linarith), Nat.floor_sub_one]
  have e : ⌊y⌋₊-1+1 = ⌊y⌋₊ := Nat.sub_add_cancel (Nat.le_floor (by simpa using h))
  conv_rhs => rw [← e, pow_succ]
  rw [show pin y = 0 by simp [pin, not_lt.mpr h], zero_add]
  simp only [div_eq_mul_inv,q]
  ring

theorem pin_pos (hb : 0 < b) (n : ℕ) (hx : 0 ≤ x) : 0 < H b pin (n+1) x := by
  induction n generalizing x with
  | zero =>
    rw [H,T,ite_eq_right (not_lt.mpr hx),H,zpin hb (by linarith : 0 ≤ x+b)]
    unfold p q
    positivity
  | succ n ih =>
    rw [unroll _ _ hx]
    exact posZ hb (fun _ h => ih h) (by linarith : 0 ≤ x+b)

theorem z_order (hb : 0 < b) (o : Ordered f g) (pos : ∀ y, 0 ≤ y → 0 < g y) :
    Ordered (Z b f) (Z b g) := by
  have aux (y : ℝ) : 0 ≤ y → f (y+1)*Z b g y ≤ g (y+1)*Z b f y := by
    apply over (fun z => 0 ≤ z → f (z+1)*Z b g z ≤ g (z+1)*Z b f z)
    · intro z hz h; linarith
    intro z hz ih _
    have c : f (z+1)*Z b g (z-1) ≤ g (z+1)*Z b f (z-1) := by
      rcases lt_or_ge (z-1) 0 with l|l
      · simp [dead b _ l]
      have h := ih l
      rw [sub_add_cancel] at h
      apply le_of_mul_le_mul_left _ (pos z hz)
      linarith only [mul_le_mul_of_nonneg_right (o z hz) (posZ hb pos l).le,
        mul_le_mul_of_nonneg_left h (pos (z+1) (by linarith)).le]
    rw [next b f hz,next b g hz,← mul_div_assoc,← mul_div_assoc]
    apply div_le_div_of_nonneg_right _ (by positivity)
    linarith only [o z hz,mul_le_mul_of_nonneg_left c hb.le]
  intro y hy
  rw [next b f (by linarith : 0 ≤ y+1),next b g (by linarith : 0 ≤ y+1),
    add_sub_cancel_right, div_mul_eq_mul_div, div_mul_eq_mul_div]
  apply div_le_div_of_nonneg_right _ (by positivity)
  linarith only [aux y hy]

theorem iter_order (hb : 0 < b) (o : Ordered f g) (pos : ∀ y, 0 ≤ y → 0 < g y)
    (n : ℕ) : Ordered (H b f n) (H b g n) := by
  induction n with
  | zero => exact o
  | succ n ih =>
    intro x hx
    have e := z_order hb ih (fun _ h => posH hb pos n h) (x+b) (by linarith)
    rw [show x+b+1 = x+1+b by ring] at e
    simpa only [H,T,ite_eq_right (not_lt.mpr hx),
      ite_eq_right (not_lt.mpr (by linarith : 0 ≤ x+1))] using e

theorem pin_le (pos : ∀ y, 0 ≤ y → 0 < g y) : Ordered pin g := by
  intro x hx
  have h : 0 ≤ pin x := by unfold pin; split <;> norm_num
  rw [show pin (x+1) = 0 by simp [pin,not_lt.mpr (by linarith : 1 ≤ x+1)], zero_mul]
  exact mul_nonneg (pos (x+1) (by linarith)).le h

theorem Hadd (b : ℝ) (g : Test) (n m : ℕ) : H b g (n+m) = H b (H b g m) n := by
  induction n with
  | zero => simp [H]
  | succ n ih => rw [Nat.succ_add,H,H,ih]

theorem pin_order (hb : 0 < b) {n m : ℕ} (hm : n ≤ m) :
    Ordered (H b pin n) (H b pin m) := by
  obtain ⟨k,rfl⟩ := Nat.exists_eq_add_of_le hm
  cases k with
  | zero => exact fun _ _ => le_rfl
  | succ k =>
    rw [Hadd]
    exact iter_order hb (pin_le (fun _ h => pin_pos hb k h)) (fun _ h => pin_pos hb k h) n

theorem HV (hb : 0 < b) (m : ℕ) : H b (V b) m = V b := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [H, ih]
    ext x
    rcases lt_or_ge x 0 with h|h
    · simp [T,V,h]
    · rw [T,ite_eq_right (not_lt.mpr h),← harmonic hb h]

theorem incV (hb : 0 < b) (hx : 0 ≤ x) : V b x ≤ V b (x+1) := by
  rw [harmonic hb (a := x+1) (by linarith),next b _ (by linarith : 0 ≤ x+1+b)]
  rw [show x+1+b-1=x+b by ring, ← harmonic hb hx]
  apply (le_div_iff₀ (by positivity : 0 < 1+b)).2
  linarith [(rangeV hb hx).2,(rangeV hb (a:=x+1+b) (by linarith)).1]

theorem order_V (hb : 0 < b) (o : Ordered g (V b)) (n : ℕ) :
    Ordered (H b g n) (V b) := by
  have h := iter_order hb o (fun _ hy => posV hb hy) n
  rwa [HV hb] at h

theorem tilt_order (hb : 0 < b) {r : ℝ} (hr : 0 ≤ r) : Ordered (tilt r) (V b) := by
  intro x hx
  unfold tilt
  exact mul_le_mul (Real.exp_le_exp.mpr (by linarith)) (incV hb hx)
    (posV hb hx).le (Real.exp_pos _).le |>.trans_eq (mul_comm _ _)

#print axioms pin_order
#print axioms tilt_order
end
end OneBit.Geometric
