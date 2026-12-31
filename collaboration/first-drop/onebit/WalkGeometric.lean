import WalkTransfer
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Topology.Order.MonotoneConvergence

/-! Kill below zero. At a surviving start a, the valuation l+1 has probability
p q^l where p = 1/(1+b), q=b/(1+b). The height becomes a+b-l.
All sums inside a single transition are finite. -/
namespace OneBit.Geometric
open Filter Topology Cone
noncomputable section

abbrev Test := ℝ → ℝ
def run (b : ℝ) (g : Test) : ℕ → Test
  | 0 => fun _ => 0
  | n+1 => fun x => if x < 0 then 0 else (g x + b*run b g n (x-1))/(1+b)

def Z (b : ℝ) (g : Test) (x : ℝ) := run b g (⌊x⌋₊+1) x
def T (b : ℝ) (g : Test) (a : ℝ) := if a < 0 then 0 else Z b g (a+b)

variable {b x a : ℝ} {g h : Test}

theorem stable (b : ℝ) (g : Test) (n : ℕ) {x : ℝ} (hn : x < n) :
    run b g (n+1) x = run b g n x := by
  induction n generalizing x with
  | zero => simp [run, show x < 0 by simpa using hn]
  | succ n ih =>
    have e := ih (x := x-1) (by push_cast at hn; linarith)
    change (if x < 0 then 0 else (g x + b*run b g (n+1) (x-1))/(1+b)) = _
    rw [e]
    rfl

theorem enough (b : ℝ) (g : Test) (n : ℕ) {x : ℝ} (hn : x < n) :
    Z b g x = run b g n x := by
  have flat (i j : ℕ) (hi : x < i) (le : i ≤ j) :
      run b g i x = run b g j x := by
    induction j, le using Nat.le_induction with
    | base => rfl
    | succ j hj ih =>
      rw [stable b g j (hi.trans_le (by exact_mod_cast hj)), ih]
  have lt : x < (↑(⌊x⌋₊+1 : ℕ) : ℝ) := by simpa using Nat.lt_floor_add_one x
  rcases le_total (⌊x⌋₊+1) n with h|h
  · exact flat _ _ lt h
  · exact (flat _ _ hn h).symm

theorem dead (b : ℝ) (g : Test) {x : ℝ} (hx : x < 0) : Z b g x = 0 := by
  simp [Z, run, hx]

theorem next (b : ℝ) (g : Test) {x : ℝ} (hx : 0 ≤ x) :
    Z b g x = (g x + b*Z b g (x-1))/(1+b) := by
  obtain ⟨n,hn⟩ := exists_nat_gt x
  rw [enough b g (n+1) (by push_cast; linarith : x < ((n+1:ℕ):ℝ)),
      enough b g n (by linarith : x-1 < n)]
  simp only [run, ite_eq_right (not_lt.mpr hx)]

theorem over (p : ℝ → Prop) (x : ℝ) (neg : ∀ y, y < 0 → p y)
    (step : ∀ y, 0 ≤ y → p (y-1) → p y) : p x := by
  obtain ⟨n,h⟩ := exists_nat_gt x
  induction n generalizing x with
  | zero => exact neg _ (by simpa using h)
  | succ n ih =>
    rcases lt_or_ge x 0 with l|l
    · exact neg _ l
    exact step _ l (ih (x-1) (by push_cast at h; linarith))

theorem mono (hb : 0 < b) (le : ∀ x, 0 ≤ x → g x ≤ h x) (x : ℝ) :
    Z b g x ≤ Z b h x := by
  apply over (fun y => Z b g y ≤ Z b h y) x
  · intro y hy
    rw [dead b g hy,dead b h hy]
  · intro y hy ih
    rw [next b g hy,next b h hy]
    exact div_le_div_of_nonneg_right
      (add_le_add (le _ hy) (mul_le_mul_of_nonneg_left ih hb.le)) (by positivity)

theorem zlim {u : ℕ → Test} (hu : ∀ x, 0 ≤ x → Tendsto (fun n => u n x) atTop (𝓝 (g x)))
    (b x : ℝ) : Tendsto (fun n => Z b (u n) x) atTop (𝓝 (Z b g x)) := by
  apply over (fun y => Tendsto (fun n => Z b (u n) y) atTop (𝓝 (Z b g y))) x
  · intro y hy
    simp only [dead _ _ hy]
    exact tendsto_const_nhds
  · intro y hy ih
    simp only [next _ _ hy]
    exact ((hu y hy).add (ih.const_mul b)).div_const _

/-- An affine sandwich. Neither optional stopping nor a limiting survival
estimate is required. The shift 1+b pays for the geometric overshoot. -/
theorem affine (hb : 0 < b) {c : ℝ} (hc : 1+b ≤ c) (x : ℝ) :
    x-b ≤ Z b id x ∧ (0 ≤ x → Z b (fun y => y+c) x ≤ x-b+c) := by
  apply over (fun y => y-b ≤ Z b id y ∧
    (0 ≤ y → Z b (fun z => z+c) y ≤ y-b+c)) x
  · intro y hy
    rw [dead b id hy]
    exact ⟨by linarith,fun a => by linarith⟩
  · intro y hy ih
    have up : Z b (fun z => z+c) (y-1) ≤ y-1-b+c := by
      rcases lt_or_ge (y-1) 0 with l|l
      · rw [dead _ _ l]; linarith
      exact ih.2 l
    rw [next b id hy, next b (fun z => z+c) hy]
    simp only [id_eq]
    constructor
    · apply (le_div_iff₀ (by positivity : 0 < 1+b)).2
      linarith only [mul_le_mul_of_nonneg_left ih.1 hb.le]
    · intro _
      apply (div_le_iff₀ (by positivity : 0 < 1+b)).2
      linarith only [mul_le_mul_of_nonneg_left up hb.le]

def height (b : ℝ) : ℕ → Test
  | 0 => id
  | n+1 => T b (height b n)

theorem step_height (hb : 0 < b) (n : ℕ) {a : ℝ} (ha : 0 ≤ a) :
    height b n a ≤ height b (n+1) a := by
  induction n generalizing a with
  | zero =>
    simp only [height,T,ite_eq_right (not_lt.mpr ha),id_eq]
    simpa using (affine hb (le_refl (1+b)) (a+b)).1
  | succ n ih =>
    change T b (height b n) a ≤ T b (height b (n+1)) a
    simp only [T, ite_eq_right (not_lt.mpr ha)]
    exact mono hb (fun _ h => ih h) _

theorem bounded (hb : 0 < b) (n : ℕ) (ha : 0 ≤ a) :
    height b n a ≤ a+(1+b) := by
  induction n generalizing a with
  | zero => simp [height]; linarith
  | succ n ih =>
    rw [height,T,ite_eq_right (not_lt.mpr ha)]
    exact le_trans (mono hb (g := height b n) (h := fun y => y+(1+b))
      (fun y h => ih h) _) (by
        simpa using (affine hb (le_refl (1+b)) (a+b)).2 (by linarith))

def V (b a : ℝ) := if a < 0 then 0 else ⨆ n, height b n a

theorem converges (hb : 0 < b) (ha : 0 ≤ a) :
    Tendsto (fun n => height b n a) atTop (𝓝 (V b a)) := by
  rw [V,ite_eq_right (not_lt.mpr ha)]
  exact tendsto_atTop_ciSup (monotone_nat_of_le_succ (fun i => step_height hb i ha))
    ⟨_, by rintro _ ⟨n,rfl⟩; exact bounded hb n ha⟩

theorem harmonic (hb : 0 < b) (ha : 0 ≤ a) :
    V b a = Z b (V b) (a+b) := by
  have p := (converges hb ha).comp (tendsto_add_atTop_nat 1)
  simp only [Function.comp_def, height, T, ite_eq_right (not_lt.mpr ha)] at p
  exact tendsto_nhds_unique p (zlim (fun _ h => converges hb h) b (a+b))

theorem rangeV (hb : 0 < b) (ha : 0 ≤ a) :
    a ≤ V b a ∧ V b a ≤ a+(1+b) := by
  have hl : ∀ n, a ≤ height b n a := by
    intro n
    induction n with
    | zero => exact le_rfl
    | succ n ih => exact ih.trans (step_height hb n ha)
  exact ⟨ge_of_tendsto (converges hb ha) (Eventually.of_forall hl),
    le_of_tendsto (converges hb ha) (Eventually.of_forall (fun n => bounded hb n ha))⟩

#print axioms harmonic
#print axioms rangeV
end
end OneBit.Geometric
