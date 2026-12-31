import SharmaRL

/-! A corollary with an integer survival check and the original weights.
The partition function sums over positive valuations l+1 one step at a time.
prefixProbability is intended for surviving prefixes with w.length ≤ r. -/
namespace Sharma
open Filter Topology
open OneBit.Geometric hiding V
noncomputable section

def IntSurvives (w : List ℕ) : Prop :=
  (∀ a ∈ w, 0 < a) ∧ ∀ j, 0 < j → j ≤ w.length → 2^(w.take j).sum < 3^j

theorem int_iff (w : List ℕ) : IntSurvives w ↔ Survives w := by
  have E (j : ℕ) (hj : 0 < j) (le : j ≤ w.length) :
      2^(w.take j).sum < 3^j ↔ 0 ≤ heightOf (w.take j) := by
    let k := (w.take j).sum
    have ne : (2:ℕ)^k ≠ 3^j := by
      cases k with
      | zero =>
        have : 1 < (3:ℕ)^j := one_lt_pow₀ (by decide) hj.ne'
        simpa using this.ne
      | succ k =>
        intro h
        have u := congrArg (fun z : ℕ => z%2) h
        simp [pow_succ,Nat.pow_mod] at u
    have a : (2:ℕ)^k ≤ 3^j ↔ (2:ℝ)^k ≤ 3^j := by norm_cast
    change (2:ℕ)^k < 3^j ↔ _
    rw [lt_iff_le_and_ne,and_iff_left ne,a,
        ← Real.log_le_log_iff (by positivity) (by positivity),Real.log_pow,Real.log_pow]
    simp only [heightOf,List.length_take,min_eq_left le,unit,sub_nonneg,k]
  constructor
  · rintro ⟨p,h⟩
    refine ⟨p,?_⟩
    intro j le
    by_cases hj : 0 < j
    · exact (E j hj le).mp (h j hj le)
    have : j=0 := by omega
    simp [this,heightOf]
  · rintro ⟨p,h⟩
    exact ⟨p,fun j hj le => (E j hj le).mpr (h j le)⟩

def part : ℕ → ℝ → ℝ
  | 0 => fun _ => 1
  | n+1 => fun y => ∑ l ∈ Finset.range (⌊y/unit+beta⌋₊+1),
      (1/2:ℝ)^(l+1) * part n (step y l)

def prefixProbability (w : List ℕ) (r : ℕ) :=
  (1/2:ℝ)^w.sum * part (r-w.length) (heightOf w) / part r 0
def tiltedPrefix (w : List ℕ) :=
  (p beta)^w.length * (q beta)^(w.sum-w.length)
def factor := 2*p beta*Real.exp (-θ*(Real.log 3-unit))

theorem factor_pos : 0 < factor := by
  have hp := beta_range.1
  unfold factor p
  positivity

theorem exp_step : q beta*Real.exp (θ*unit) = 1/2 := by
  have h := (qrange beta_range.1).1
  rw [tilt_eq,Real.exp_neg,Real.exp_log (by positivity)]
  field_simp

theorem one_factor (l : ℕ) (y : ℝ) :
    mass l * Real.exp (-θ*step y l) =
    factor * Real.exp (-θ*y) * (1/2:ℝ)^(l+1) := by
  rw [mass_eq,show -θ*step y l =
    -θ*(Real.log 3-unit) + -θ*y + l*(θ*unit) by unfold step; ring,
    Real.exp_add,Real.exp_add,Real.exp_natCast_mul,pow_succ (1/2:ℝ) l]
  unfold factor
  have e : (q beta * Real.exp (θ*unit))^l = (1/2:ℝ)^l := by rw [exp_step]
  rw [mul_pow] at e
  rw [← e]
  ring

theorem change_law (n : ℕ) {y : ℝ} (hy : 0 ≤ y) :
    h n y = factor^n * Real.exp (-θ*y) * part n y := by
  induction n generalizing y with
  | zero => simp [h_zero,part]
  | succ n ih =>
    rw [h_succ n hy, part,Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro l hl
    have hz := (survives_step hy l).mp (Finset.mem_range.mp hl)
    rw [ih hz,pow_succ]
    linear_combination factor^n * part n (step y l) * one_factor l y

theorem partition_pos (n : ℕ) {y : ℝ} (hy : 0 ≤ y) :
    0 < part n y := by
  have u := h_pos n hy
  rw [change_law n hy] at u
  exact pos_of_mul_pos_right u (mul_nonneg (pow_nonneg factor_pos.le n) (Real.exp_pos _).le)

theorem prefix_factor (w : List ℕ) (pos : ∀ a ∈ w, 0 < a) :
    tiltedPrefix w * Real.exp (-θ * heightOf w) = factor^w.length * (1/2:ℝ)^w.sum := by
  let l := w.sum-w.length
  have ht : w.sum = w.length+l := by unfold l; have := length_le_sum pos; omega
  have e : -θ*heightOf w = w.length*(-θ*(Real.log 3-unit)) + l*(θ*unit) := by
    unfold heightOf
    rw [ht,Nat.cast_add]; ring
  change p beta^w.length * q beta^l * Real.exp _ = _
  rw [e,Real.exp_add,Real.exp_natCast_mul,Real.exp_natCast_mul,ht,pow_add]
  have z : factor * (1/2:ℝ) = p beta * Real.exp (-θ*(Real.log 3-unit)) := by
    unfold factor; ring
  calc
    _ = (p beta*Real.exp (-θ*(Real.log 3-unit)))^w.length *
        (q beta*Real.exp (θ*unit))^l := by rw [mul_pow,mul_pow]; ring
    _ = _ := by rw [exp_step,← z,mul_pow]; ring

/-- Exact change of measure at finite r, in the form of Sharma (19). -/
theorem marginal (w : List ℕ) (surv : IntSurvives w) (r : ℕ) (hr : w.length ≤ r) :
    prefixProbability w r = tiltedPrefix w * (h (r-w.length) (heightOf w) / h r 0) := by
  have s := (int_iff w).mp surv
  have hy : 0 ≤ heightOf w := by simpa using s.2 w.length le_rfl
  unfold prefixProbability
  rw [change_law _ hy,change_law r le_rfl,mul_zero,Real.exp_zero,mul_one,
    ← mul_div_assoc,show tiltedPrefix w *
      (factor^(r-w.length) * Real.exp (-θ*heightOf w) * part (r-w.length) (heightOf w)) =
        factor^r * ((1/2:ℝ)^w.sum*part (r-w.length) (heightOf w)) by
      have e : factor^(r-w.length)*factor^w.length = factor^r := by
        rw [← pow_add,Nat.sub_add_cancel hr]
      linear_combination factor^(r-w.length) * part (r-w.length) (heightOf w) *
        prefix_factor w s.1 + (1/2:ℝ)^w.sum * part (r-w.length) (heightOf w) * e]
  rw [mul_div_mul_left _ _ (pow_ne_zero _ factor_pos.ne')]

/-- Fixed-prefix convergence, the first assertion of Sharma's Theorem 6.3. -/
theorem prefix_limit (w : List ℕ) (surv : IntSurvives w) :
    Tendsto (prefixProbability w) atTop
      (𝓝 (tiltedPrefix w * (V (heightOf w) / V 0))) := by
  apply ((hypothesis_6_2 w ((int_iff w).mp surv)).const_mul (tiltedPrefix w)).congr'
  filter_upwards [eventually_ge_atTop w.length] with r hr
  exact (marginal w surv r hr).symm

#print axioms int_iff
#print axioms partition_pos
#print axioms marginal
#print axioms prefix_limit
end
end Sharma
