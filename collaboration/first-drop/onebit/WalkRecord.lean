import WalkWindow
namespace OneBit.Geometric
open Filter Topology Cone
noncomputable section
variable {b x : ℝ}

/-- Paying for one last geometric jump from all heights up to s. -/
theorem price (hb : 1/2 ≤ b) (hu : b ≤ 1) (s : ℕ) (hx : 0 ≤ x) (le : x ≤ s) :
    x + 2 ≤ 4^(2*s+3) * H b pin 1 x := by
  have hp : 0 < b := by linarith
  rw [H,T,ite_eq_right (not_lt.mpr hx),H,zpin hp (by linarith : 0 ≤ x+b)]
  obtain ⟨hl,hh,hlp⟩ := range_q hb hu
  have pq : 0 < q b := by linarith
  have d : ⌊x+b⌋₊ ≤ s+1 := by
    have e : (⌊x+b⌋₊:ℝ) ≤ (↑(s+1:ℕ):ℝ) := by
      push_cast; linarith [Nat.floor_le (show 0 ≤ x+b by linarith)]
    exact_mod_cast e
  have h : (1/4:ℝ)^(s+2) ≤ p b*q b^⌊x+b⌋₊ := by
    rw [pow_succ']
    exact mul_le_mul (by linarith : (1/4:ℝ) ≤ p b)
      ((pow_le_pow_left₀ (by norm_num) hl _).trans (pow_le_pow_of_le_one pq.le hh d))
      (by positivity) (by linarith)
  have w (i : ℕ) : (i:ℝ)+2 ≤ 4^(i+1) := by
    induction i with
    | zero => norm_num
    | succ i ih => rw [pow_succ]; push_cast; linarith
  refine (add_le_add_left le 2).trans ?_
  apply (w s).trans
  apply le_trans _ (mul_le_mul_of_nonneg_left h (show (0:ℝ) ≤ 4^(2*s+3) by positivity))
  rw [show 2*s+3=s+1+(s+2) by omega,pow_add (4:ℝ) (s+1) (s+2), mul_assoc, ← mul_pow]
  norm_num

def cost (n : ℕ) (x : ℝ) := x^3 + 6*n*x

theorem drift_cost (hb : 0 < b) (hu : b ≤ 1) (n : ℕ) {u : ℝ} (h : 0 ≤ u) :
    cost n (u+b) + b*cost (n+1) (u-1) ≤ (1+b)*cost (n+1) u := by
  have bb : b^2 ≤ 1 := by nlinarith
  unfold cost
  push_cast
  linarith only [mul_le_mul_of_nonneg_right bb h, mul_le_mul_of_nonneg_right hu h,
    mul_le_mul_of_nonneg_left bb hb.le, hb]

/-- Comparison with a growing cubic. All n-step estimates are finite. -/
theorem moment (hb : 1/2 ≤ b) (hu : b ≤ 1) (s n : ℕ) (hx : 0 ≤ x) :
    (s:ℝ)^2*V b x ≤ (s:ℝ)^2*4^(2*s+3)*H b pin (n+1) x + cost n (x+3) := by
  have hp : 0 < b := by linarith
  induction n generalizing x with
  | zero =>
    have hv : V b x ≤ x+2 := by linarith [(rangeV hp hx).2]
    simp only [cost, Nat.cast_zero, mul_zero, zero_mul, add_zero]
    rcases le_total x (s:ℝ) with le|le
    · linarith only [mul_le_mul_of_nonneg_left (hv.trans (price hb hu s hx le))
        (sq_nonneg (s:ℝ)),show 0 ≤ (x+3)^3 by positivity]
    · have h : (s:ℝ)^2 ≤ (x+3)^2 :=
        pow_le_pow_left₀ (by positivity) (by linarith) _
      have hh := mul_le_mul h (show V b x ≤ x+3 by linarith) (posV hp hx).le (sq_nonneg _)
      linarith only [hh, mul_nonneg (show 0 ≤ (s:ℝ)^2*4^(2*s+3) by positivity)
        (pin_pos hp 0 hx).le]
  | succ n ih =>
    let A : ℝ := (s:ℝ)^2*4^(2*s+3)
    have h (y : ℝ) : -1 ≤ y →
        (s:ℝ)^2*Z b (V b) y ≤ A*Z b (H b pin (n+1)) y + cost (n+1) (y+3-b) := by
      apply over (fun z => -1 ≤ z →
        (s:ℝ)^2*Z b (V b) z ≤ A*Z b (H b pin (n+1)) z + cost (n+1) (z+3-b))
      · intro z hz lo
        rw [dead b _ hz,dead b _ hz,mul_zero,mul_zero,zero_add]
        have : 0 ≤ z+3-b := by linarith
        unfold cost
        positivity
      intro z hz prev _
      have dr := drift_cost hp hu n (show 0 ≤ z+3-b by linarith)
      rw [sub_add_cancel,show z+3-b-1=z-1+3-b by ring] at dr
      have u := prev (by linarith)
      have v := ih hz
      change (s:ℝ)^2*V b z ≤ A*H b pin (n+1) z + _ at v
      rw [next b _ hz,next b _ hz,← mul_div_assoc,← mul_div_assoc,
        div_le_iff₀ (by positivity : 0 < 1+b), add_mul,
        div_mul_cancel₀ _ (by positivity : 1+b ≠ 0)]
      linarith only [dr,v,mul_le_mul_of_nonneg_left u hp.le]
    rw [harmonic hp hx,unroll _ _ hx (n+1)]
    have r := h (x+b) (by linarith)
    rw [show x+b+3-b=x+3 by ring] at r
    exact r

/-- No prescribed length can have a 256-fold drop everywhere. -/
theorem record (hb : 1/2 ≤ b) (hu : b ≤ 1) (L : ℕ) :
    ∃ m : ℕ, H b pin (m+3) 0 ≤ 256 * H b pin (m+L+3) 0 := by
  have hp : 0 < b := by linarith
  by_contra! h
  have drop (s : ℕ) : (256:ℝ)^s*H b pin (s*L+3) 0 ≤ H b pin 3 0 := by
    induction s with
    | zero => simp
    | succ s ih =>
      rw [Nat.succ_mul, pow_succ, mul_assoc]
      exact (mul_le_mul_of_nonneg_left (h (s*L)).le (by positivity)).trans ih
  have u := posV hp (a:=0) le_rfl
  obtain ⟨s,hs⟩ := exists_nat_gt ((64*H b pin 3 0 + 63 + 18*L) / V b 0 + 1)
  have p := pin_pos hp 2 (x:=0) le_rfl
  have q : 0 < 64*H b pin 3 0 + 63 + 18*L := by positivity
  have hs' : 1 ≤ (s:ℝ) := by linarith [div_pos q u]
  have z : 64*H b pin 3 0 + 63 + 18*L < s * V b 0 :=
    (div_lt_iff₀ u).mp (by linarith)
  have pow (r : ℕ) : (r:ℝ) ≤ 16^r := by
    induction r with
    | zero => norm_num
    | succ r ih =>
      have : (1:ℝ) ≤ 16^r := one_le_pow₀ (by norm_num)
      rw [pow_succ]; push_cast; linarith
  have g : (s:ℝ)*4^(2*s+3) ≤ 64*256^s := by
    rw [pow_add,pow_mul]
    have w := mul_le_mul_of_nonneg_right (pow s) (show 0 ≤ ((4:ℝ)^2)^s by positivity)
    rw [← mul_pow] at w
    norm_num at w ⊢
    linarith only [w]
  have j := moment hb hu s (s*L+2) (x:=0) le_rfl
  unfold cost at j
  push_cast at j
  have v := mul_le_mul_of_nonneg_right g (pin_pos hp (s*L+2) (x:=0) le_rfl).le
  have y : (s:ℝ)*4^(2*s+3)*H b pin (s*L+3) 0 ≤ 64*H b pin 3 0 := by
    linarith only [v,drop s]
  have sp : 0 < (s:ℝ) := by linarith
  linarith only [j,hs',mul_lt_mul_of_pos_left z sp,mul_le_mul_of_nonneg_left y sp.le]

#print axioms record
end
end OneBit.Geometric
