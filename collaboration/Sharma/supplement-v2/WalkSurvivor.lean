import WalkGeometric
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace OneBit.Geometric
open Filter Topology Cone
noncomputable section

variable {b x a : ℝ} {g h : Test}

def q (b : ℝ) := b/(1+b)
def p (b : ℝ) := 1/(1+b)

/-- Exact geometric probabilities with a closed lower boundary. -/
theorem sum_Z (hb : 0 < b) (g : Test) (hx : 0 ≤ x) :
    Z b g x = ∑ l ∈ Finset.range (⌊x⌋₊+1), p b * q b ^ l * g (x-l) := by
  revert hx
  apply over (fun y => 0 ≤ y →
    Z b g y = ∑ l ∈ Finset.range (⌊y⌋₊+1), p b * q b ^ l * g (y-l)) x
  · intro y hy yy; linarith
  intro y hy ih _
  rw [next b g hy, Finset.sum_range_succ']
  rcases lt_or_ge (y-1) 0 with l|l
  · rw [dead b g l, Nat.floor_eq_zero.mpr (by linarith)]
    simp [p,div_eq_mul_inv,mul_comm]
  rw [ih l, Nat.floor_sub_one, Nat.sub_add_cancel (Nat.le_floor (by norm_num; linarith : (↑(1:ℕ):ℝ) ≤ y))]
  have e : ∀ i : ℕ, p b*q b^(i+1)*g (y-↑(i+1 : ℕ)) =
      q b * (p b*q b^i*g (y-1-i)) := by
    intro i
    rw [show y-↑(i+1 : ℕ) = y-1-i by push_cast; ring, pow_succ]
    ring
  simp_rw [e, ← Finset.mul_sum]
  simp only [pow_zero,mul_one,Nat.cast_zero,sub_zero]
  unfold p q
  field_simp
  ring

def H (b : ℝ) (g : Test) : ℕ → Test
  | 0 => g
  | n+1 => T b (H b g n)

def B (b : ℝ) (g : Test) (n : ℕ) := Z b (H b g n)
def tilt (rate : ℝ) : Test := fun x => Real.exp (-rate*x)

theorem weighted (hb : 0 < b) (g : Test) (ha : 0 ≤ a) (n : ℕ) :
    H b g (n+1) a = ∑ l ∈ Finset.range (⌊a+b⌋₊+1),
       p b * q b ^ l * H b g n (a+b-l) := by
  rw [H,T,ite_eq_right (not_lt.mpr ha),sum_Z hb _ (by linarith : 0 ≤ a+b)]

theorem unroll (b : ℝ) (g : Test) (ha : 0 ≤ a) (n : ℕ) :
    H b g (n+1) a = B b g n (a+b) := by
  rw [H,T,ite_eq_right (not_lt.mpr ha)]
  rfl

theorem killed (hb : 0 < b) (g : Test) : Killed b (B b g) := by
  constructor
  · intro n x hx
    exact dead _ _ hx
  · intro n x hx
    unfold B
    rw [next b _ hx, mul_div_cancel₀ _ (by positivity : 1+b ≠ 0), unroll _ _ hx]
    rfl

theorem posZ (hb : 0 < b) (hg : ∀ x, 0 ≤ x → 0 < g x) (hx : 0 ≤ x) :
    0 < Z b g x := by
  have t := mono hb (g := fun _ => 0) (h := g) (fun y hy => (hg y hy).le) (x-1)
  have z : Z b (fun _ => 0) (x-1) = 0 := by
    apply over (fun y => Z b (fun _ => 0) y = 0)
    · exact fun y hy => dead _ _ hy
    · intro y hy ih; rw [next _ _ hy,ih]; simp
  rw [z] at t
  rw [next _ _ hx]
  exact div_pos (add_pos_of_pos_of_nonneg (hg _ hx) (mul_nonneg hb.le t)) (by positivity)

theorem posH (hb : 0 < b) (hg : ∀ x, 0 ≤ x → 0 < g x)
    (n : ℕ) (ha : 0 ≤ a) : 0 < H b g n a := by
  induction n generalizing a with
  | zero => exact hg a ha
  | succ n ih =>
    rw [unroll _ _ ha]
    exact posZ hb (fun _ h => ih h) (by linarith : 0 ≤ a+b)

theorem posV (hb : 0 < b) (ha : 0 ≤ a) : 0 < V b a := by
  have u := ge_of_tendsto (converges hb ha)
    (eventually_atTop.2 ⟨1,fun n hn =>
      (show Monotone (fun i => height b i a) from
        monotone_nat_of_le_succ (fun i => step_height hb i ha)) hn⟩)
  apply lt_of_lt_of_le _ u
  change 0 < T b id a
  rw [T,ite_eq_right (not_lt.mpr ha),next _ _ (by linarith : 0 ≤ a+b)]
  have l : 0 ≤ Z b id (a+b-1) := by
    apply over (fun y => 0 ≤ Z b id y)
    · intro y hy; rw [dead _ _ hy]
    · intro y hy ih
      rw [next _ _ hy,id_eq]
      positivity
  rw [id_eq]
  positivity

def liftV (b x : ℝ) := Z b (V b) x / V b 0

theorem lift_harmonic (hb : 0 < b) : Harmonic b (liftV b) := by
  have z : Killed b (fun _ => Z b (V b)) := by
    constructor
    · exact fun _ _ h => dead _ _ h
    · intro i x hx
      rw [next b _ hx, mul_div_cancel₀ _ (by positivity : 1+b ≠ 0), ← harmonic hb hx]
  refine ⟨divide z (V b 0), fun x hx => div_pos
    (posZ hb (fun _ h => posV hb h) hx) (posV hb le_rfl), ?_⟩
  have e := harmonic hb (a := 0) le_rfl
  rw [zero_add] at e
  exact (congrArg (fun y => y / V b 0) e.symm).trans (div_self (posV hb le_rfl).ne')

theorem lift_linear (hb : 0 < b) (hx : 0 ≤ x) :
    |liftV b x| ≤ (1/V b 0)*(x+1) := by
  rw [abs_of_pos ((lift_harmonic hb).pos x hx)]
  have e := mono hb (g := V b) (h := fun y => y+(1+b)) (fun _ h => (rangeV hb h).2) x
  unfold liftV
  rw [div_mul_eq_mul_div,one_mul]
  apply div_le_div_of_nonneg_right _ (posV hb le_rfl).le
  exact e.trans (by linarith [(affine hb (le_refl (1+b)) x).2 hx])

#print axioms weighted
#print axioms lift_harmonic
#print axioms lift_linear
end
end OneBit.Geometric
