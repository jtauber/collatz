import WalkSharma
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Topology.Algebra.InfiniteSum.ENNReal
namespace OneBit.Geometric
open Filter Topology
noncomputable section

variable {b x a : ℝ} {g f : Test}

/-- The first number of extra zeros causing immediate exit from a. -/
def firstLost (b a : ℝ) : ℕ := ⌊a+b⌋₊+1
def loss (b a : ℝ) : ℝ := q b ^ firstLost b a * ((firstLost b a : ℝ)-a)

theorem lost_iff (hb : 0 < b) (ha : 0 ≤ a) (l : ℕ) :
    a+b-l < 0 ↔ firstLost b a ≤ l := by
  rw [sub_neg,firstLost, Nat.succ_le_iff,Nat.floor_lt (by linarith : 0 ≤ a+b)]

theorem qrange (hb : 0 < b) : 0 < q b ∧ q b < 1 := by
  unfold q
  exact ⟨by positivity, (div_lt_iff₀ (by positivity : 0 < 1+b)).2 (by linarith)⟩

/-- Literal probability-weighted overshoot summed over the killing jumps.
The height after l extra zeros is a+b-l. -/
theorem sum_loss (hb : 0 < b) (a : ℝ) :
    HasSum (fun i : ℕ => p b*q b^(firstLost b a+i) *
      (((firstLost b a+i:ℕ):ℝ)-(a+b))) (loss b a) := by
  let L := firstLost b a
  obtain ⟨h,h'⟩ := qrange hb
  have g := hasSum_geometric_of_lt_one h.le h'
  have r := hasSum_coe_mul_geometric_of_norm_lt_one
    (show ‖q b‖ < 1 by rw [Real.norm_eq_abs,abs_of_pos h]; exact h')
  have e := (((g.mul_left ((L:ℝ)-(a+b))).add r).mul_left (p b*q b^L))
  have z : p b*q b^L * (((L:ℝ)-(a+b))*(1-q b)⁻¹ + q b/(1-q b)^2) = loss b a := by
    have eq : 1-q b = 1/(1+b) := by unfold q; field_simp; ring
    rw [eq]
    change _ = q b^L * ((L:ℝ)-a)
    unfold p q
    field_simp
    ring
  rw [← z]
  convert e using 1
  funext i
  simp only [Nat.cast_add,pow_add,L]
  ring

theorem affine_exact (hb : 0 < b) (hx : 0 ≤ x) :
    Z b id x = x-b + q b^(⌊x⌋₊+1) * ((⌊x⌋₊:ℝ)+1+b-x) := by
  revert hx
  apply over (fun y => 0 ≤ y →
    Z b id y = y-b + q b^(⌊y⌋₊+1) * ((⌊y⌋₊:ℝ)+1+b-y)) x
  · intro y h hy; linarith
  intro y hy ih _
  rw [next b id hy,id_eq]
  rcases lt_or_ge y 1 with h|h
  · rw [dead b _ (by linarith : y-1<0), Nat.floor_eq_zero.mpr h]
    simp only [Nat.cast_zero, Nat.zero_add, pow_one, q]
    field_simp
    ring
  have w : 1 ≤ ⌊y⌋₊ := Nat.le_floor (by simpa using h)
  rw [ih (by linarith),Nat.floor_sub_one,Nat.cast_sub w,Nat.sub_add_cancel w,
    Nat.cast_one,pow_succ]
  generalize q b ^ ⌊y⌋₊ = t
  unfold q
  field_simp
  ring

theorem loss_step (hb : 0 < b) (ha : 0 ≤ a) :
    height b 1 a = a+loss b a := by
  rw [height,T,ite_eq_right (not_lt.mpr ha),height,affine_exact hb (by linarith : 0 ≤ a+b)]
  unfold loss firstLost
  push_cast
  ring

theorem z_add (b : ℝ) {u : Test} (e : ∀ y, 0 ≤ y → u y = f y + g y) (x : ℝ) :
    Z b u x = Z b f x + Z b g x := by
  apply over (fun y => Z b u y = Z b f y + Z b g y) x
  · intro y h; simp [dead b _ h]
  · intro y h ih
    rw [next b u h,next b f h,next b g h,ih,e y h]
    ring

theorem increments (hb : 0 < b) (n : ℕ) (ha : 0 ≤ a) :
    height b (n+1) a = height b n a + H b (loss b) n a := by
  induction n generalizing a with
  | zero => exact loss_step hb ha
  | succ n ih =>
    change T b (height b (n+1)) a = T b (height b n) a + T b (H b (loss b) n) a
    simp only [T,ite_eq_right (not_lt.mpr ha)]
    exact z_add b (fun _ h => ih h) _

/-- Sum over first exit at time n+1, with n surviving transitions. -/
theorem mean_loss (hb : 0 < b) (ha : 0 ≤ a) :
    HasSum (fun n => H b (loss b) n a) (V b a-a) := by
  have nn (n : ℕ) : 0 ≤ H b (loss b) n a := by
    linarith [step_height hb n ha, increments hb n ha]
  rw [hasSum_iff_tendsto_nat_of_nonneg nn]
  have z (m : ℕ) :
      ∑ n ∈ Finset.range m, H b (loss b) n a = height b m a - a := by
    induction m with
    | zero => simp [height]
    | succ m ih => rw [Finset.sum_range_succ, ih, increments hb m ha]; ring
  simp_rw [z]
  exact (converges hb ha).sub_const a

def overshoot (b a : ℝ) := ∑' n, H b (loss b) n a

theorem sharmaV (hb : 0 < b) (ha : 0 ≤ a) : V b a = a + overshoot b a := by
  unfold overshoot
  rw [(mean_loss hb ha).tsum_eq]
  ring

#print axioms sum_loss
#print axioms mean_loss
#print axioms sharmaV
end
end OneBit.Geometric
