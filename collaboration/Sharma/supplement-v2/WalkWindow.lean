import WalkOrder
namespace OneBit.Geometric
open Filter Topology Cone
noncomputable section
variable {b x a : ℝ} {g h : Test}

theorem z_shift (hb : 0 < b) {δ A : ℝ} (hd : 0 ≤ δ) (ha : 0 ≤ A)
    (pos : ∀ y, 0 ≤ y → 0 < h y)
    (cmp : ∀ y, 0 ≤ y → g y ≤ A*h (y+δ)) (x : ℝ) :
    Z b g x ≤ A*Z b h (x+δ) := by
  apply over (fun y => Z b g y ≤ A*Z b h (y+δ)) x
  · intro y hy
    rw [dead _ _ hy]
    rcases lt_or_ge (y+δ) 0 with l|l
    · simp [dead b _ l]
    exact mul_nonneg ha (posZ hb pos l).le
  intro y hy ih
  rw [next b _ hy,next b _ (by linarith : 0 ≤ y+δ), ← mul_div_assoc,
    show y+δ-1=y-1+δ by ring]
  apply div_le_div_of_nonneg_right _ (by positivity)
  linarith only [cmp y hy, mul_le_mul_of_nonneg_left ih hb.le]

theorem range_q (hb : 1/2 ≤ b) (hu : b ≤ 1) :
    1/4 ≤ q b ∧ q b ≤ 1 ∧ 1/2 ≤ p b := by
  unfold q p
  have hh : 0 < 1+b := by linarith
  rw [le_div_iff₀ hh, div_le_iff₀ hh, le_div_iff₀ hh]
  constructor
  · linarith
  constructor <;> linarith

theorem shiftK (hb : 1/2 ≤ b) (hu : b ≤ 1) {δ : ℝ} (hd : 0 ≤ δ) (hd' : δ ≤ 2)
    (n : ℕ) (hx : 0 ≤ x) : H b pin (n+1) x ≤ 16 * H b pin (n+1) (x+δ) := by
  have hp : 0 < b := by linarith
  induction n generalizing x with
  | zero =>
    have e : ∀ y, 0 ≤ y → H b pin 1 y = p b*q b^⌊y+b⌋₊ := by
      intro y hy
      rw [H,T,ite_eq_right (not_lt.mpr hy),H,zpin hp (by linarith : 0 ≤ y+b)]
    rw [e x hx,e _ (by linarith)]
    obtain ⟨hl,hh,hlp⟩ := range_q hb hu
    have pq : 0 < q b := by linarith
    have pp : 0 < p b := by linarith
    have lim : ⌊x+δ+b⌋₊ ≤ ⌊x+b⌋₊+2 := by
      have u := Nat.floor_le (show 0 ≤ x+δ+b by linarith)
      have v := Nat.lt_floor_add_one (x+b)
      by_contra! h
      have w : (↑(⌊x+b⌋₊+3 : ℕ) : ℝ) ≤ ⌊x+δ+b⌋₊ := by exact_mod_cast h
      push_cast at w
      linarith
    have h := pow_le_pow_of_le_one pq.le hh lim
    rw [pow_add] at h
    have q2 : 1 ≤ 16 * q b^2 := by nlinarith
    linarith only [mul_le_mul_of_nonneg_left h pp.le,
      mul_le_mul_of_nonneg_left q2 (show 0 ≤ p b*q b^⌊x+b⌋₊ by positivity)]
  | succ n ih =>
    rw [unroll _ _ hx,unroll _ _ (by linarith : 0 ≤ x+δ),show x+δ+b=x+b+δ by ring]
    exact z_shift hp hd (by norm_num) (fun _ h => pin_pos hp n h) (fun _ h => ih h) _

theorem one_up (hb : 0 < b) (hu : b ≤ 1) (n : ℕ) (hx : 0 ≤ x) :
    H b pin (n+1) (x+b) ≤ 2*H b pin (n+2) x := by
  have u := (killed hb pin).step n (x+b) (by linarith)
  have e : 0 ≤ B b pin (n+1) (x+b-1) := by
    rcases lt_or_ge (x+b-1) 0 with h|h
    · rw [(killed hb pin).dead _ _ h]
    exact (posZ hb (fun _ hy => pin_pos hb n hy) h).le
  rw [unroll _ _ (by linarith : 0 ≤ x+b),unroll _ _ hx (n+1)]
  have p := pin_pos hb (n+1) hx
  rw [unroll _ _ hx] at p
  linarith only [u,mul_nonneg hb.le e,mul_le_mul_of_nonneg_right hu p.le]

theorem shortK (hb : 1/2 ≤ b) (hu : b ≤ 1) (n : ℕ) (hx : 0 ≤ x) (h1 : x < 1) :
    H b pin (n+1) x ≤ 64*H b pin (n+3) 0 := by
  have hp : 0 < b := by linarith
  have t := shiftK hb hu (δ := b+b-x) (by linarith) (by linarith) n hx
  rw [show x+(b+b-x)=b+b by ring] at t
  have j := one_up hp hu (n+1) (x := 0) le_rfl
  rw [zero_add] at j
  linarith only [t,one_up hp hu n hp.le,j]

theorem step_bound (hb : 0 < b) {A : ℝ} (ha : 0 ≤ A)
    (o : Ordered g (V b)) (small : ∀ y, 0 ≤ y → y < 1 → g y ≤ A*V b y)
    (hx : 0 ≤ x) : g x ≤ A*V b x := by
  revert hx
  apply over (fun y => 0 ≤ y → g y ≤ A*V b y) x
  · intro y hy yy; linarith
  intro y hy ih _
  rcases lt_or_ge y 1 with l|l
  · exact small y hy l
  have h : 0 ≤ y-1 := by linarith
  have u := o _ h
  rw [sub_add_cancel] at u
  apply le_of_mul_le_mul_right _ (posV hb h)
  linarith only [u,mul_le_mul_of_nonneg_left (ih h) (posV hb hy).le]

theorem push_bound (hb : 0 < b) {A : ℝ} (ha : 0 ≤ A)
    (lim : ∀ y, 0 ≤ y → g y ≤ A*V b y) (i : ℕ) (hx : 0 ≤ x) :
    H b g i x ≤ A*V b x := by
  induction i generalizing x with
  | zero => exact lim _ hx
  | succ i ih =>
    rw [unroll _ _ hx,harmonic hb hx]
    have z := z_shift hb (δ:=0) le_rfl ha (fun _ h => posV hb h)
      (g := H b g i) (fun y h => by simpa using ih (x:=y) h) (x+b)
    rwa [add_zero] at z

theorem window (hb : 1/2 ≤ b) (hu : b ≤ 1) (m i : ℕ) (hx : 0 ≤ x) :
    H b pin (m+1+i) x ≤ (64 / V b 0 * H b pin (m+3) 0)*V b x := by
  have hp : 0 < b := by linarith
  have v0 := posV hp (a:=0) le_rfl
  have p0 := pin_pos hp (m+2) (x:=0) le_rfl
  let A := 64 / V b 0 * H b pin (m+3) 0
  have ha : 0 ≤ A := by unfold A; positivity
  have low (y : ℝ) (hy : 0 ≤ y) : V b 0 ≤ V b y := by
    have e (i : ℕ) (x y : ℝ) (hx : 0 ≤ x) (hxy : x ≤ y) :
        height b i x ≤ height b i y := by
      induction i generalizing x y with
      | zero => exact hxy
      | succ i ih =>
        rw [height,T,T,ite_eq_right (not_lt.mpr hx),ite_eq_right (not_lt.mpr (hx.trans hxy))]
        have nn (a : ℝ) (h : 0 ≤ a) : 0 ≤ height b i a := by
          have r : Monotone (fun k => height b k a) :=
            monotone_nat_of_le_succ (fun k => step_height hp k h)
          exact h.trans (r (Nat.zero_le i))
        have z : ∀ t, Z b (height b i) t ≤ Z b (height b i) (t+(y-x)) := by
          intro t
          apply over (fun a => Z b (height b i) a ≤ Z b (height b i) (a+(y-x)))
          · intro a ha'
            rw [dead _ _ ha']
            apply over (fun u => 0 ≤ Z b (height b i) u)
            · intro u hu'; rw [dead _ _ hu']
            · intro u hu' h'
              rw [next _ _ hu']
              exact div_nonneg (add_nonneg (nn _ hu') (mul_nonneg hp.le h')) (by positivity)
          · intro a ha' h'
            rw [next _ _ ha',next _ _ (by linarith : 0 ≤ a+(y-x)),
              show a+(y-x)-1=a-1+(y-x) by ring]
            exact div_le_div_of_nonneg_right
              (add_le_add (ih _ _ ha' (by linarith)) (mul_le_mul_of_nonneg_left h' hp.le))
              (by positivity)
        simpa [show x+b+(y-x)=y+b by ring] using z (x+b)
    exact le_of_tendsto_of_tendsto (converges hp le_rfl) (converges hp hy)
      (Eventually.of_forall (fun n => e n 0 y le_rfl hy))
  rw [Nat.add_comm (m+1),Hadd]
  apply push_bound hp ha _ i hx
  intro y hy
  apply step_bound hp ha (order_V hp (pin_le (fun _ h => posV hp h)) (m+1)) _ hy
  intro z hz h1
  apply (shortK hb hu m hz h1).trans
  have u := mul_le_mul_of_nonneg_left (low z hz) ha
  exact le_trans (le_of_eq (by unfold A; field_simp)) u

#print axioms window
end
end OneBit.Geometric
