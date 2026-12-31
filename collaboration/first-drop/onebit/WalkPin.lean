import WalkRecord
namespace OneBit.Geometric
open Filter Topology Cone
noncomputable section

variable {b x : ℝ} {g : Test}

/-- There is a common sequence of horizons for all heights at prefix j.
The first clock of the array is shifted by m+1, the absolute one by
m+1+n+j+2, so the record length needed is exactly n+j. -/
theorem sparse (hb : 1/2 ≤ b) (hu : b ≤ 1) (j : ℕ) :
    ∃ k : ℕ → ℕ, (∀ n, 0 < k n) ∧ ∀ l : ℕ, (l:ℝ) ≤ j*b →
    Tendsto (fun n => H b pin (k n) (j*b-l) / H b pin (k n+j) 0)
      atTop (𝓝 (V b (j*b-l) / V b 0)) := by
  have hp : 0 < b := by linarith
  choose m e using fun n : ℕ => record hb hu (n+j)
  let k := fun n => m n+1+n+2
  let d (n : ℕ) := H b pin (k n+j) 0
  have ppin (s : ℕ) (hs : 0 < s) {y : ℝ} (hy : 0 ≤ y) : 0 < H b pin s y := by
    cases s with
    | zero => omega
    | succ i => exact pin_pos hp i hy
  have pd (n : ℕ) : 0 < d n := ppin _ (by unfold k; omega) le_rfl
  let W (n : ℕ) : ArrayFn := fun i x => B b pin (m n+1+i) x / d n
  have w (n : ℕ) : Killed b (W n) := by
    apply divide (F := fun i => B b pin (m n+1+i))
    constructor
    · exact fun i x hx => (killed hp pin).dead _ _ hx
    · exact fun i x hx => (killed hp pin).step (m n+1+i) x hx
  have v := posV hp (a := 0) le_rfl
  let A := 64 / V b 0 * 256 * 2
  have ha : 0 < A := by unfold A; positivity
  have env : ∀ᶠ n in atTop, Envelope (W n) (fun _ => liftV b) (n/2)
      (2*A*(1/V b 0)) := by
    apply Eventually.of_forall
    intro n
    apply growth_envelope ha.le (by positivity) _ (fun x hx => lift_linear hp hx)
    intro i _ x hx
    have recd : H b pin (m n+3) 0 ≤ 256*d n := by
      unfold d k
      rw [show m n+1+n+2+j=m n+(n+j)+3 by omega]
      exact e n
    have bd (y : ℝ) (hy : 0 ≤ y) :
        H b pin (m n+1+i) y ≤ A * d n * (y+1) := by
      apply (window hb hu (m n) i hy).trans
      have z := mul_le_mul (mul_le_mul_of_nonneg_left recd (show 0 ≤ 64/V b 0 by positivity))
        (show V b y ≤ 2*(y+1) by linarith [(rangeV hp hy).2]) (posV hp hy).le
        (mul_nonneg (by positivity) (mul_nonneg (by norm_num) (pd n).le))
      unfold A
      exact z.trans_eq (by ring)
    have h := z_upper hp (mul_nonneg ha.le (pd n).le) bd hx
    have p : 0 < B b pin (m n+1+i) x := posZ hp (fun _ h => ppin _ (by omega) h) hx
    change |B b pin (m n+1+i) x / d n| ≤ _
    rw [abs_of_pos (div_pos p (pd n)),div_le_iff₀ (pd n)]
    exact h.trans_eq (by ring)
  have st : Tendsto (fun n => W n (n+j+1) b) atTop (𝓝 1) := by
    have eq (n : ℕ) : W n (n+j+1) b = 1 := by
      have z : d n = B b pin (m n+1+(n+j+1)) b := by
        unfold d k
        rw [show m n+1+n+2+j=m n+1+(n+j+1)+1 by omega,unroll _ _ le_rfl,zero_add]
      exact (congrArg (fun u => u/d n) z.symm).trans (div_self (pd n).ne')
    simp_rw [eq]
    exact tendsto_const_nhds
  refine ⟨k,fun n => by unfold k; omega,?_⟩
  intro l valid
  have u := transfer hp hu (by positivity) w (lift_harmonic hp) env j l valid st
  rw [show b+j*b-l = j*b-l+b by ring] at u
  have ok : 0 ≤ j*b-l := sub_nonneg.mpr valid
  rw [liftV, ← harmonic hp ok] at u
  apply u.congr
  intro n
  rw [show k n = m n+1+(n+1)+1 by unfold k; omega, unroll _ _ ok (m n+1+(n+1))]
  rfl

theorem down (hb : 1/2 ≤ b) (hu : b ≤ 1) (hg : ∀ x, 0 ≤ x → 0 < g x)
    (ord : Ordered g (V b)) (j l : ℕ) (valid : (l:ℝ)+1 ≤ j*b) :
    Tendsto (fun n => H b g n (j*b-l-1) / H b g n (j*b-l))
      atTop (𝓝 (V b (j*b-l-1) / V b (j*b-l))) := by
  have hp : 0 < b := by linarith
  let a := j*b-l
  have u : 0 ≤ a-1 := by unfold a; linarith
  have t : 0 ≤ a := by linarith
  obtain ⟨k,pk,lim⟩ := sparse hb hu j
  have l1 := lim (l+1) (by push_cast; exact valid)
  rw [show j*b-((l+1:ℕ):ℝ) = a-1 by unfold a; push_cast; ring] at l1
  have l0 := lim l (by linarith)
  have vv := posV hp (a:=0) le_rfl
  have pp (n : ℕ) : 0 < H b pin (k n) a := by
    obtain ⟨r,h⟩ := Nat.exists_eq_succ_of_ne_zero (pk n).ne'
    rw [h]; exact pin_pos hp _ t
  have pz (n : ℕ) : 0 < H b pin (k n+j) 0 := by
    obtain ⟨r,h⟩ := Nat.exists_eq_succ_of_ne_zero (show k n+j ≠ 0 by have := pk n; omega)
    rw [h]; exact pin_pos hp _ le_rfl
  have z := l1.div l0 (div_pos (posV hp t) vv).ne'
  rw [div_div_div_cancel_right₀ vv.ne'] at z
  have sub : Tendsto (fun n => H b pin (k n) (a-1) / H b pin (k n) a) atTop
      (𝓝 (V b (a-1) / V b a)) := by
    apply z.congr
    intro n
    simp only [Pi.div_apply,div_div_div_cancel_right₀ (pz n).ne']
    rfl
  have gpos (n : ℕ) := posH hp hg n t
  apply tendsto_order.2
  constructor
  · intro y hy
    apply Eventually.of_forall
    intro n
    have r := order_V hp ord n _ u
    rw [sub_add_cancel] at r
    exact hy.trans_le ((div_le_div_iff₀ (posV hp t) (gpos n)).mpr
      (by linarith only [r]))
  · intro y hy
    obtain ⟨s,hs⟩ := (sub.eventually (gt_mem_nhds hy)).exists
    filter_upwards [eventually_ge_atTop (k s)] with n hn
    have r := iter_order hp (pin_le hg) hg n _ u
    have z' := pin_order hp hn _ u
    rw [sub_add_cancel] at r z'
    have pn : 0 < H b pin n a := by
      cases n with
      | zero => have := pk s; omega
      | succ i => exact pin_pos hp _ t
    change _ < y at hs
    exact lt_of_le_of_lt (le_trans (b := H b pin n (a-1)/H b pin n a)
      ((div_le_div_iff₀ (gpos n) pn).mpr (by linarith only [r]))
      ((div_le_div_iff₀ pn (pp s)).mpr (by linarith only [z']))) hs

#print axioms sparse
#print axioms down
end
end OneBit.Geometric
