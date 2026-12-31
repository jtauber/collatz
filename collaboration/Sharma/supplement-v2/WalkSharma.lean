import WalkPin

/-! Full-sequence fixed-prefix ratio. No Coarse, local limit estimate,
regularity hypothesis or assumption about a limiting law. -/
namespace OneBit.Geometric
open Filter Topology Cone
noncomputable section
variable {b x : ℝ} {g : Test}

/-- Complete a block at any of the allowed terminal heights. Truncation
is at the height after the first one, including the case a<1≤a+b. -/
theorem finish (hb : 1/2 ≤ b) (hu : b ≤ 1) (hg : ∀ x, 0 ≤ x → 0 < g x)
    (ord : Ordered g (V b)) (j : ℕ) (l : ℕ) (valid : (l:ℝ) ≤ j*b) :
    Tendsto (fun n => Z b (H b g n) (j*b-l) / H b g n (j*b-l))
      atTop (𝓝 (Z b (V b) (j*b-l) / V b (j*b-l))) := by
  have hp : 0 < b := by linarith
  obtain ⟨m,hm⟩ := exists_nat_gt (j*b-l)
  induction m generalizing l with
  | zero => push_cast at hm; linarith
  | succ m ih =>
    let x := j*b-l
    have hx : 0 ≤ x := sub_nonneg.mpr valid
    have pn (n : ℕ) := posH hp hg n hx
    have pv := posV hp hx
    rcases lt_or_ge (x-1) 0 with sm|ge
    · have eq (h : Test) (pos : 0 < h x) : Z b h x / h x = 1/(1+b) := by
        rw [next _ _ hx,dead _ _ sm]
        field_simp
        ring
      rw [eq _ pv]
      apply tendsto_const_nhds.congr
      exact fun n => (eq _ (pn n)).symm
    · have vl : (↑(l+1:ℕ):ℝ) ≤ j*b := by unfold x at ge; push_cast; linarith
      have z := ih (l+1) vl (by push_cast at hm ⊢; linarith)
      rw [show j*b-((l+1:ℕ):ℝ)=x-1 by unfold x; push_cast; ring] at z
      have r := down hb hu hg ord j l (by simpa using vl)
      have eq (h : Test) (p : 0 < h x) (q : 0 < h (x-1)) :
          Z b h x / h x = (1+b*(Z b h (x-1)/h (x-1) * (h (x-1)/h x)))/(1+b) := by
        rw [next _ _ hx]
        field_simp
      rw [eq _ pv (posV hp ge)]
      apply ((tendsto_const_nhds.add ((z.mul r).const_mul b)).div_const (1+b)).congr
      intro n
      exact (eq _ (pn n) (posH hp hg n ge)).symm

theorem ups (hb : 1/2 ≤ b) (hu : b ≤ 1) (hg : ∀ x, 0 ≤ x → 0 < g x)
    (ord : Ordered g (V b)) (j : ℕ) :
    Tendsto (fun n => H b g n (j*b) / H b g (n+j) 0)
      atTop (𝓝 (V b (j*b) / V b 0)) := by
  have hp : 0 < b := by linarith
  induction j with
  | zero =>
    simp only [Nat.cast_zero,zero_mul,Nat.add_zero,div_self (posV hp (a:=0) le_rfl).ne']
    exact tendsto_const_nhds.congr (fun n => (div_self (posH hp hg n le_rfl).ne').symm)
  | succ j ih =>
    have h : 0 ≤ j*b := by positivity
    have z := finish hb hu hg ord (j+1) 0 (by push_cast; positivity)
    simp only [Nat.cast_add,Nat.cast_one,add_mul,one_mul,Nat.cast_zero,sub_zero,
      ← harmonic hp h] at z
    have v := (ih.comp (tendsto_add_atTop_nat 1)).div z
      (div_pos (posV hp h) (posV hp (a:=j*b+b) (by positivity))).ne'
    rw [div_div_div_cancel_left₀ _ _ (posV hp h).ne'] at v
    rw [show (↑(j+1:ℕ):ℝ)*b = j*b+b by push_cast; ring]
    apply v.congr
    intro n
    simp only [Function.comp_def, Pi.div_apply]
    rw [show n+1+j=n+(j+1) by omega,unroll _ _ h n]
    have p := posH hp hg (n+1) h
    rw [unroll _ _ h n] at p
    exact div_div_div_cancel_left₀ _ _ p.ne'

theorem fixed (hb : 1/2 ≤ b) (hu : b ≤ 1) (hg : ∀ x, 0 ≤ x → 0 < g x)
    (ord : Ordered g (V b)) (j l : ℕ) (valid : (l:ℝ) ≤ j*b) :
    Tendsto (fun n => H b g n (j*b-l) / H b g (n+j) 0)
      atTop (𝓝 (V b (j*b-l) / V b 0)) := by
  have hp : 0 < b := by linarith
  induction l with
  | zero => simpa using ups hb hu hg ord j
  | succ l ih =>
    push_cast at valid
    have v : (l:ℝ) ≤ j*b := by linarith
    have a := (down hb hu hg ord j l valid).mul (ih v)
    rw [div_mul_div_cancel₀ (posV hp (sub_nonneg.mpr v)).ne'] at a
    rw [show j*b-((l+1:ℕ):ℝ)=j*b-l-1 by push_cast; ring]
    apply a.congr
    intro n
    rw [div_mul_div_cancel₀ (posH hp hg n (sub_nonneg.mpr v)).ne']

theorem full_sequence (hb : 1/2 ≤ b) (hu : b ≤ 1) (hg : ∀ x, 0 ≤ x → 0 < g x)
    (ord : Ordered g (V b)) (j l : ℕ) (valid : (l:ℝ) ≤ j*b) :
    Tendsto (fun r : ℕ => H b g (r-j) (j*b-l) / H b g r 0)
      atTop (𝓝 (V b (j*b-l) / V b 0)) := by
  have t : Tendsto (fun r : ℕ => r-j) atTop atTop := by
    apply tendsto_atTop.2
    intro m
    filter_upwards [eventually_ge_atTop (m+j)] with r hr
    omega
  apply ((fixed hb hu hg ord j l valid).comp t).congr'
  filter_upwards [eventually_ge_atTop j] with r hr
  simp only [Function.comp_def,Nat.sub_add_cancel hr]

theorem beta_half : 1/2 ≤ beta := by
  have p := Real.log_pos (by norm_num : (1:ℝ) < 2)
  have e := Real.log_lt_log (by norm_num : (0:ℝ) < 2*2*2)
    (by norm_num : (2:ℝ)*2*2 < 3*3)
  rw [Real.log_mul (by norm_num) (by norm_num),Real.log_mul (by norm_num) (by norm_num),
    Real.log_mul (by norm_num) (by norm_num)] at e
  unfold beta
  rw [le_sub_iff_add_le,le_div_iff₀ p]
  linarith

theorem rate_nonneg : 0 ≤ -Real.log (2*q beta) := by
  obtain ⟨h,h'⟩ := beta_range
  have qpos : 0 < q beta := by unfold q; positivity
  apply neg_nonneg.mpr
  apply Real.log_nonpos (by positivity)
  unfold q
  rw [← mul_div_assoc,div_le_iff₀ (by positivity : 0 < 1+beta)]
  linarith

/-- Fixed-prefix ratio for the concrete tilted geometric walk. l is the
sum of the valuations minus their number. No analytic hypotheses. -/
theorem sharma (j l : ℕ) (valid : (l:ℝ) ≤ j*beta) :
    Tendsto (fun r : ℕ => H beta reward (r-j) (j*beta-l) / H beta reward r 0)
      atTop (𝓝 (V beta (j*beta-l) / V beta 0)) :=
  full_sequence beta_half beta_range.2.le (fun _ _ => Real.exp_pos _)
    (tilt_order beta_range.1 rate_nonneg) j l valid

#print axioms sharma
end
end OneBit.Geometric
