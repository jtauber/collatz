import WalkExit

/-! S. Sharma, arXiv:2612.47507v1, §§4.1 and 6.1–6.2.
Here a valuation is a positive natural number. Its step in the original
units is log 3 - valuation * log 2. Expectations are discrete sums.
The final theorem takes an arbitrary literal surviving prefix. -/
namespace Sharma
open Filter Topology
open OneBit.Geometric hiding V
noncomputable section

def unit : ℝ := Real.log 2
def κ : ℝ := Real.log 3 / unit
def θ : ℝ := Real.log (κ/(κ-1)) / unit - 1
def heightOf (w : List ℕ) : ℝ := w.length * Real.log 3 - w.sum * unit

def Survives (w : List ℕ) : Prop :=
  (∀ a ∈ w, 0 < a) ∧ ∀ j ≤ w.length, 0 ≤ heightOf (w.take j)

/-- The tilted mass of valuation l+1. -/
def mass (l : ℕ) : ℝ := (1/κ)*((κ-1)/κ)^l
def step (y : ℝ) (l : ℕ) := y + Real.log 3 - ((l:ℝ)+1)*unit

/-- Weighted survivor expectation and height plus expected first-exit
overshoot. The factor unit converts both heights and overshoots. -/
def h (n : ℕ) (y : ℝ) := H beta reward n (y/unit)
def V (y : ℝ) := y + unit * overshoot beta (y/unit)

theorem unit_pos : 0 < unit := Real.log_pos (by norm_num)
theorem kb : κ = 1+beta := by unfold κ beta unit; ring

theorem mass_eq (l : ℕ) : mass l = p beta * q beta ^ l := by
  unfold mass
  rw [kb,add_sub_cancel_left]
  rfl

theorem mass_one : HasSum mass 1 := by
  rw [show mass = fun l => p beta*q beta^l from funext mass_eq]
  exact law beta_range.1

theorem tilt_eq : θ * unit = -Real.log (2*q beta) := by
  have hp := beta_range.1
  have hu := unit_pos
  unfold θ
  rw [kb,add_sub_cancel_left,sub_mul,div_mul_cancel₀ _ hu.ne',one_mul,
    show (1+beta)/beta = (q beta)⁻¹ by unfold q; rw [inv_div],
    Real.log_inv,Real.log_mul (by norm_num) (by unfold q; positivity)]
  unfold unit
  ring

theorem h_zero (y : ℝ) : h 0 y = Real.exp (-θ*y) := by
  change Real.exp (-(-Real.log (2*q beta))*(y/unit)) = _
  rw [← tilt_eq]
  have hu := unit_pos
  congr 1
  field_simp

theorem step_eq (y : ℝ) (l : ℕ) : step y l / unit = y/unit+beta-l := by
  change (y+Real.log 3-((l:ℝ)+1)*unit)/unit = _
  rw [sub_div,add_div,mul_div_cancel_right₀ _ unit_pos.ne']
  change y/unit+κ-((l:ℝ)+1) = _
  rw [kb]
  ring

theorem survives_step {y : ℝ} (hy : 0 ≤ y) (l : ℕ) :
    l < ⌊y/unit+beta⌋₊+1 ↔ 0 ≤ step y l := by
  rw [Nat.lt_succ_iff, Nat.le_floor_iff (by have := unit_pos; have := beta_range.1; positivity)]
  rw [← sub_nonneg, ← step_eq, le_div_iff₀ unit_pos,zero_mul]

/-- At every live starting height h sums precisely the surviving
transitions, with the original tilted probabilities and terminal weight. -/
theorem h_succ (n : ℕ) {y : ℝ} (hy : 0 ≤ y) :
    h (n+1) y = ∑ l ∈ Finset.range (⌊y/unit+beta⌋₊+1), mass l * h n (step y l) := by
  unfold h
  rw [weighted beta_range.1 _ (div_nonneg hy unit_pos.le)]
  simp_rw [step_eq,mass_eq]

theorem V_eq {y : ℝ} (hy : 0 ≤ y) :
    V y = unit*OneBit.Geometric.V beta (y/unit) := by
  rw [sharmaV beta_range.1 (div_nonneg hy unit_pos.le),mul_add,
    mul_div_cancel₀ _ unit_pos.ne']
  rfl

theorem V_pos {y : ℝ} (hy : 0 ≤ y) : 0 < V y := by
  rw [V_eq hy]
  exact mul_pos unit_pos (posV beta_range.1 (div_nonneg hy unit_pos.le))

theorem h_pos (n : ℕ) {y : ℝ} (hy : 0 ≤ y) : 0 < h n y :=
  posH beta_range.1 (fun _ _ => Real.exp_pos _) n (div_nonneg hy unit_pos.le)

theorem length_le_sum {w : List ℕ} (p : ∀ a ∈ w, 0 < a) : w.length ≤ w.sum := by
  induction w with
  | nil => simp
  | cons a w ih =>
    have u := p a (by simp)
    have v := ih (fun z hz => p z (by simp [hz]))
    simp only [List.length_cons,List.sum_cons]
    omega

/-- Hypothesis 6.2 (RL), along the full sequence of horizons. -/
theorem hypothesis_6_2 (w : List ℕ) (surv : Survives w) :
    Tendsto (fun r : ℕ => h (r-w.length) (heightOf w) / h r 0)
      atTop (𝓝 (V (heightOf w) / V 0)) := by
  have hy : 0 ≤ heightOf w := by simpa using surv.2 w.length le_rfl
  have hu := unit_pos
  have e : heightOf w / unit = w.length*beta-((w.sum-w.length:ℕ):ℝ) := by
    rw [heightOf,sub_div,mul_div_cancel_right₀ _ hu.ne',mul_div_assoc,
      Nat.cast_sub (length_le_sum surv.1)]
    change (w.length : ℝ)*κ-w.sum = _
    rw [kb]
    ring
  have ok : ((w.sum-w.length:ℕ):ℝ) ≤ w.length * beta := by
    have d := div_nonneg hy hu.le
    rw [e] at d
    exact sub_nonneg.mp d
  rw [V_eq hy,V_eq le_rfl,mul_div_mul_left _ _ hu.ne']
  unfold h
  simp only [zero_div,e]
  exact sharma _ _ ok

#print axioms mass_one
#print axioms h_succ
#print axioms V_eq
#print axioms hypothesis_6_2
end
end Sharma
