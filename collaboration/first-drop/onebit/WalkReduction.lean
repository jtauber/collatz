import WalkSurvivor
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! Hypothesis 6.2 reduced to a one-sided comparison, with no assumed
limit, oscillating prefactor, harmonic function or two-walk estimate. -/
namespace OneBit.Geometric
open Filter Topology Cone
noncomputable section

/-- A coarse finite-height envelope. Only a fixed multiplicative comparison
is needed. No closeness to one is assumed. -/
def Coarse (b : ℝ) (g : Test) : Prop :=
  ∃ A : ℝ, 0 < A ∧ ∃ N : ℕ, ∀ r m : ℕ, N ≤ r → r ≤ 4*m →
    ∀ x : ℝ, 0 ≤ x → H b g m x ≤ A * H b g r 0 * (x+1)

variable {b : ℝ} {g : Test}

theorem z_upper (hb : 0 < b) {A : ℝ} (ha : 0 ≤ A)
    (bound : ∀ x, 0 ≤ x → g x ≤ A*(x+1)) {x : ℝ} (hx : 0 ≤ x) :
    Z b g x ≤ A*(x+1) := by
  revert hx
  apply over (fun y => 0 ≤ y → Z b g y ≤ A*(y+1)) x
  · intro y hy yy; linarith
  intro y hy ih _
  have f : Z b g (y-1) ≤ A*(y+1) := by
    rcases lt_or_ge (y-1) 0 with l|l
    · rw [dead b g l]; positivity
    exact (ih l).trans (mul_le_mul_of_nonneg_left (by linarith) ha)
  rw [next _ _ hy,div_le_iff₀ (by positivity : 0 < 1+b)]
  linarith only [bound y hy,mul_le_mul_of_nonneg_left f hb.le]

theorem ratio_shift (hb : 0 < b) (hu : b ≤ 1) (hg : ∀ x, 0 ≤ x → 0 < g x)
    (bc : Coarse b g) (j l : ℕ) (valid : (l:ℝ) ≤ j*b) :
    Tendsto (fun n : ℕ => H b g (n+2) (j*b-l) / H b g (n+j+2) 0)
      atTop (𝓝 (V b (j*b-l) / V b 0)) := by
  obtain ⟨A,ha,N,lim⟩ := bc
  let d (n : ℕ) := H b g (n+j+2) 0
  have pd (n : ℕ) : 0 < d n := posH hb hg _ le_rfl
  let W (n : ℕ) : ArrayFn := fun i x => B b g i x / d n
  have w (n : ℕ) : Killed b (W n) := divide (killed hb g) _
  have v := posV hb (a := 0) le_rfl
  have env : ∀ᶠ n in atTop, Envelope (W n) (fun _ => liftV b) (n/2)
      (2*A*(1/V b 0)) := by
    filter_upwards [eventually_ge_atTop (N+j+5)] with n hn
    apply growth_envelope ha.le (by positivity) _ (fun x hx => lift_linear hb hx)
    intro i hi x hx
    have bd := lim (n+j+2) i (by omega) (by omega)
    have h := z_upper hb (show 0 ≤ A*d n from mul_nonneg ha.le (pd n).le) bd hx
    have p : 0 < B b g i x := posZ hb (fun _ h => posH hb hg i h) hx
    change |B b g i x / d n| ≤ _
    rw [abs_of_pos (div_pos p (pd n)),div_le_iff₀ (pd n)]
    exact h.trans_eq (by ring)
  have st : Tendsto (fun n => W n (n+j+1) b) atTop (𝓝 1) := by
    have eq (n : ℕ) : W n (n+j+1) b = 1 := by
      have z : d n = B b g (n+j+1) b := by
        unfold d
        rw [unroll b g (a := 0) le_rfl (n+j+1),zero_add]
      exact (congrArg (fun u => u/d n) z.symm).trans (div_self (pd n).ne')
    simp_rw [eq]
    exact tendsto_const_nhds
  have u := transfer hb hu (by positivity) w (lift_harmonic hb) env j l valid st
  rw [show b+j*b-l = j*b-l+b by ring] at u
  have ok : 0 ≤ j*b-l := sub_nonneg.mpr valid
  rw [liftV, ← harmonic hb ok] at u
  apply u.congr
  intro n
  rw [unroll _ _ ok (n+1)]

theorem ratio (hb : 0 < b) (hu : b ≤ 1) (hg : ∀ x, 0 ≤ x → 0 < g x)
    (bc : Coarse b g) (j l : ℕ) (valid : (l:ℝ) ≤ j*b) :
    Tendsto (fun r : ℕ => H b g (r-j) (j*b-l) / H b g r 0)
      atTop (𝓝 (V b (j*b-l) / V b 0)) := by
  have u := ratio_shift hb hu hg bc j l valid
  have t : Tendsto (fun r : ℕ => r-(j+2)) atTop atTop := by
    apply tendsto_atTop.2
    intro m
    filter_upwards [eventually_ge_atTop (m+j+2)] with r hr
    omega
  apply (u.comp t).congr'
  filter_upwards [eventually_ge_atTop (j+2)] with r hr
  simp only [Function.comp_def,show r-(j+2)+2 = r-j by omega,
    show r-(j+2)+j+2 = r by omega]

def beta : ℝ := Real.log 3 / Real.log 2 - 1
def reward := tilt (-Real.log (2*q beta))

theorem beta_range : 0 < beta ∧ beta < 1 := by
  have h : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have e : Real.log 3 < 2 * Real.log 2 := by
    have w := Real.log_lt_log (by norm_num : (0:ℝ) < 3) (by norm_num : (3:ℝ) < 2*2)
    rw [Real.log_mul (by norm_num) (by norm_num)] at w
    linarith
  have e' := Real.log_lt_log (by norm_num : (0:ℝ) < 2) (by norm_num : (2:ℝ) < 3)
  unfold beta
  rw [sub_pos,lt_div_iff₀ h,sub_lt_iff_lt_add,div_lt_iff₀ h]
  constructor <;> linarith

/-- l is the sum of the j valuations minus j. The ratio is conditional
only on the coarse bound for the specified geometric kernel. -/
theorem sharma_of_coarse (bc : Coarse beta reward) (j l : ℕ) (valid : (l:ℝ) ≤ j*beta) :
    Tendsto (fun r : ℕ => H beta reward (r-j) (j*beta-l) / H beta reward r 0)
      atTop (𝓝 (V beta (j*beta-l) / V beta 0)) :=
  ratio beta_range.1 beta_range.2.le (fun _ _ => Real.exp_pos _) bc j l valid

#print axioms sharma_of_coarse
end
end OneBit.Geometric
