import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! A direct comparison principle on the binary lattice. The clock counts
remaining ones. Down steps leave that clock unchanged. -/
namespace OneBit.Cone
open Filter Topology

abbrev ArrayFn := ℕ → ℝ → ℝ

structure Killed (b : ℝ) (F : ArrayFn) : Prop where
  dead : ∀ i x, x < 0 → F i x = 0
  step : ∀ i x, 0 ≤ x →
    (1+b)*F (i+1) x = F i (x+b) + b*F (i+1) (x-1)

def det (F G : ArrayFn) (i j : ℕ) (x y : ℝ) := F i x * G j y - G i x * F j y
def D (x y : ℝ) := (x+1)*(y+1)*(y-x)
def P (b x y : ℝ) := D x y * (x+y+3-b)
def op (b : ℝ) (f : ℝ → ℝ → ℝ) (x y : ℝ) :=
  f (x+b) (y+b) + b*f (x+b) (y-1) + b*f (x-1) (y+b) + b*b*f (x-1) (y-1)

theorem cubic (b x y : ℝ) :
    op b D x y = (1+b)^2 * (D x y - b*(y-x)) := by
  unfold op D
  ring

theorem quartic (b x y : ℝ) :
    op b (P b) x y = (1+b)^2 * P b x y := by
  unfold op P D
  ring

variable {b : ℝ} {F G : ArrayFn}

theorem expand (f : Killed b F) (g : Killed b G) (i j : ℕ) {x y : ℝ}
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (1+b)^2 * det F G (i+1) (j+1) x y =
      det F G i j (x+b) (y+b) + b*det F G i (j+1) (x+b) (y-1) +
      b*det F G (i+1) j (x-1) (y+b) + b*b*det F G (i+1) (j+1) (x-1) (y-1) := by
  unfold det
  rw [show ∀ a c d e : ℝ, (1+b)^2*(a*c-d*e) =
    ((1+b)*a)*((1+b)*c)-((1+b)*d)*((1+b)*e) by intros; ring,
    f.step i x hx, g.step j y hy, g.step i x hx, f.step j y hy]
  ring

theorem nonneg {x y : ℝ} (hb : b ≤ 1) (hx : -1 ≤ x) (h : x ≤ y) :
    0 ≤ D x y ∧ 0 ≤ P b x y := by
  have d : 0 ≤ D x y :=
    mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
  exact ⟨d, mul_nonneg d (by linarith)⟩

/-- Only the linear envelope of the two functions enters through this bound. -/
def Envelope (F G : ArrayFn) (m : ℕ) (C : ℝ) :=
  ∀ i j, m ≤ i → m ≤ j → ∀ x y, 0 ≤ x → x ≤ y →
    |det F G i j x y| ≤ C * ((x+1)*(y+1))

theorem cutoff {m i j : ℕ} {C R x y : ℝ} (env : Envelope F G m C)
    (hi : m ≤ i) (hj : m ≤ j) (hb : b ≤ 1) (hc : 0 ≤ C) (hr : 0 < R)
    (hx : 0 ≤ x) (gap : 1 ≤ y-x) :
    R * |det F G i j x y| ≤ C * P b x y + C * R^3 := by
  have hy : x ≤ y := by linarith
  have h := mul_le_mul_of_nonneg_left (env i j hi hj x y hx hy) hr.le
  have yy : 0 ≤ y := hx.trans hy
  by_cases sm : y+1 ≤ R
  · have h' := mul_le_mul_of_nonneg_left
      (mul_le_mul (show x+1 ≤ R by linarith) sm (by linarith) hr.le) hc
    have := mul_le_mul_of_nonneg_left h' hr.le
    linarith only [h, this, mul_nonneg hc (nonneg hb (by linarith) hy).2]
  · have hh : R ≤ (y-x)*(x+y+3-b) :=
      by simpa using mul_le_mul gap (show R ≤ x+y+3-b by linarith) hr.le (by linarith)
    have h' := mul_le_mul_of_nonneg_left hh
      (show 0 ≤ C*((x+1)*(y+1)) by positivity)
    unfold P D
    linarith only [h,h',show 0 ≤ C*R^3 by positivity]

noncomputable def budget (b C R : ℝ) (t : ℕ) (x y : ℝ) :=
  t*C*P b x y + C*R^3/b * D x y

theorem drift {x y C R : ℝ} (t : ℕ) (hb : 0 < b) (hc : 0 ≤ C) (hr : 0 < R)
    (gap : 1 ≤ y-x) :
    op b (budget b C R t) x y + (1+b)^2*(C*P b x y + C*R^3) ≤
      (1+b)^2 * budget b C R (t+1) x y := by
  have h : op b (budget b C R t) x y =
      t*C*op b (P b) x y + C*R^3/b * op b D x y := by
    unfold op budget
    ring
  rw [h, cubic, quartic]
  unfold budget
  push_cast
  -- After clearing b, the slack is a positive multiple of gap minus one.
  field_simp
  linarith only [show 0 ≤ C*R^3*b*(y-x-1) from mul_nonneg (by positivity) (by linarith)]

theorem compare {m : ℕ} {C R : ℝ} (f : Killed b F) (g : Killed b G)
    (env : Envelope F G m C) (hb : 0 < b) (hu : b ≤ 1) (hc : 0 ≤ C) (hr : 0 < R)
    (t i j : ℕ) {x y : ℝ} (hi : m+t ≤ i) (hj : m+t ≤ j)
    (hx : -1 ≤ x) (ij : j ≤ i)
    (align : x + i*(1+b) = y + j*(1+b)) :
    (t:ℝ) * R * |det F G i j x y| ≤ budget b C R t x y := by
  induction t generalizing i j x y with
  | zero => simp [budget, show 0 ≤ C*R^3/b * D x y from
      mul_nonneg (by positivity) (nonneg hu hx (show x ≤ y by
        have h : (j:ℝ) ≤ i := by exact_mod_cast ij
        linarith [mul_le_mul_of_nonneg_right h (show 0 ≤ 1+b by linarith)])).1]
  | succ t ih =>
    have hxy : x ≤ y := by
      have h : (j:ℝ) ≤ i := by exact_mod_cast ij
      linarith [mul_le_mul_of_nonneg_right h (show 0 ≤ 1+b by linarith)]
    have bp : 0 ≤ budget b C R (t+1) x y := by
      obtain ⟨hd,hp⟩ := nonneg hu hx hxy
      unfold budget
      positivity
    by_cases dead : x < 0
    · simpa [det, f.dead i x dead, g.dead i x dead] using bp
    by_cases eq : i = j
    · subst j
      have e : x = y := by linarith
      subst y
      simpa [det, mul_comm] using bp
    have liv : 0 ≤ x := le_of_not_gt dead
    have up := liv.trans hxy
    have ge : 1+b ≤ y-x := by
      have h : (j:ℝ)+1 ≤ i := by exact_mod_cast (show j+1 ≤ i by omega)
      linarith [mul_le_mul_of_nonneg_right h (show 0 ≤ 1+b by linarith)]
    have gap : 1 ≤ y-x := by linarith
    cases i with
    | zero => omega
    | succ i =>
      cases j with
      | zero => omega
      | succ j =>
        have small := cutoff env (show m ≤ i+1 by omega) (show m ≤ j+1 by omega)
          hu hc hr liv gap
        have dr := drift t hb hc hr gap
        clear bp
        push_cast at align
        have r₁ := ih i j (x := x+b) (y := y+b) (by omega) (by omega)
          (by linarith) (by omega) (by linarith)
        have r₂ := ih i (j+1) (x := x+b) (y := y-1) (by omega) (by omega)
          (by linarith) (by omega) (by push_cast; linarith)
        have r₃ := ih (i+1) j (x := x-1) (y := y+b) (by omega) (by omega)
          (by linarith) (by omega) (by push_cast; linarith)
        have r₄ := ih (i+1) (j+1) (x := x-1) (y := y-1) (by omega) (by omega)
          (by linarith) (by omega) (by push_cast; linarith)
        have hh := expand f g i j liv up
        have z : 0 < (1+b)^2 := by positivity
        have s : (1+b)^2 * |det F G (i+1) (j+1) x y| ≤
            |det F G i j (x+b) (y+b)| + b*|det F G i (j+1) (x+b) (y-1)| +
            b*|det F G (i+1) j (x-1) (y+b)| + b*b*|det F G (i+1) (j+1) (x-1) (y-1)| := by
          rw [← abs_of_pos z, ← abs_mul, hh]
          refine (abs_add_le _ _).trans (add_le_add
            ((abs_add_le _ _).trans (add_le_add (abs_add_le _ _) (le_refl _))) (le_refl _)) |>.trans ?_
          simp only [abs_mul, abs_of_pos hb, le_refl]
        apply le_of_mul_le_mul_left _ z
        refine le_trans ?_ dr
        unfold op
        push_cast
        linarith only [mul_le_mul_of_nonneg_left small z.le,
          mul_le_mul_of_nonneg_left s (show 0 ≤ (t:ℝ)*R by positivity),
          r₁, mul_le_mul_of_nonneg_left r₂ hb.le, mul_le_mul_of_nonneg_left r₃ hb.le,
          mul_le_mul_of_nonneg_left r₄ (mul_nonneg hb.le hb.le)]

#print axioms compare

/-- Multiplication by a scalar that can vary with the outer horizon. -/
theorem divide (f : Killed b F) (z : ℝ) : Killed b (fun i x => F i x / z) := by
  constructor
  · intro i x hx
    simp [f.dead i x hx]
  · intro i x hx
    rw [← mul_div_assoc, f.step i x hx, add_div, mul_div_assoc]

/-- At fixed neighbouring states, enough remaining depth kills the determinant
provided the boundary data have a uniform linear envelope in the far half. -/
theorem adjacent {C : ℝ} {A : ℕ → ArrayFn} (f : ∀ n, Killed b (A n)) (g : Killed b G)
    (env : ∀ᶠ n in atTop, Envelope (A n) G (n/2) C)
    (hb : 0 < b) (hu : b ≤ 1) (hc : 0 ≤ C) (r : ℕ) {x : ℝ} (hx : 0 ≤ x) :
    Tendsto (fun n => det (A n) G (n+r+1) (n+r) (x-1) (x+b)) atTop (𝓝 0) := by
  rw [Metric.tendsto_nhds]
  intro ε he
  let y := x-1
  let z := x+b
  obtain ⟨hd,hp⟩ := nonneg hu (show -1 ≤ y by unfold y; linarith)
    (show y ≤ z by unfold y z; linarith)
  let R := C*P b y z / ε + 1
  have hr : 0 < R := by unfold R; positivity
  have eq : R * ε = C*P b y z + ε := by unfold R; field_simp
  obtain ⟨T,ht⟩ := exists_nat_gt (C*R^3/b * D y z / ε)
  filter_upwards [env, eventually_ge_atTop (2*T)] with n en hn
  rw [Real.dist_eq, sub_zero]
  have bd := compare (f n) g en hb hu hc hr (n/2) (n+r+1) (n+r)
    (x := y) (y := z) (by omega) (by omega) (by unfold y; linarith)
    (by omega) (by unfold y z; push_cast; ring)
  have ht' : C*R^3/b * D y z < (↑(n/2 : ℕ) : ℝ)*ε :=
    (div_lt_iff₀ he).mp (ht.trans_le (by exact_mod_cast (show T ≤ n/2 by omega)))
  change |det (A n) G (n+r+1) (n+r) y z| < ε
  by_contra! h
  have h' := mul_le_mul_of_nonneg_left h
    (show 0 ≤ (↑(n/2 : ℕ) : ℝ)*R by positivity)
  unfold budget at bd
  linarith only [ht',bd,h',congrArg (fun u : ℝ => (↑(n/2 : ℕ) : ℝ)*u) eq]

#print axioms adjacent
end OneBit.Cone
