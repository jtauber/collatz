import TenRise.Arcs

/-! Bound the total excess over each successive reciprocal threshold.
Each comparison rotates the sum separately, so only the lowest threshold
needs a local estimate on four consecutive positions. -/
namespace TenRise
open Cycles Terras RunBridge Suffix Finset Trade Real
set_option maxRecDepth 40000
set_option maxHeartbeats 12000000
set_option exponentiation.threshold 40000

-- Index 43 denotes the intermediate threshold 3·2^42 in this module.
def level (B : ℕ) := if B=43 then cutoff else 2^B
theorem posLevel (B : ℕ) : 0 < level B := by
  unfold level; split
  · decide
  · positivity

def Above (y m B t : ℕ) := ∃ a : ℕ, ∀ i < m-t, level B ≤ start y (a+i)

noncomputable def rate (B : ℕ) : ℝ := 1 / ↑(level B : ℕ)
noncomputable def extra (y B i : ℕ) := max (gterm y i - rate B) 0
noncomputable def total (y m B : ℕ) := ∑ i ∈ range m, extra y B i

variable {y p B L t : ℕ}

theorem onComplement (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (H : Above y (runs p y) B t) :
    ∃ a : ℕ, total y (runs p y) B =
      ∑ i ∈ range (min (runs p y) t), extra y B (a+i) := by
  obtain ⟨b,hb⟩ := H
  let m := runs p y
  have sp := start_period hy hp hc he
  have per (i : ℕ) : extra y B (i+m) = extra y B i := by
    simp only [extra,gterm,klen,m,sp]
  have z : ∑ i ∈ range (m-t), extra y B (b+i) = 0 := by
    refine sum_eq_zero fun i hi => ?_
    have h : gterm y (b+i) ≤ rate B := (gterm_le_inv hy _).trans
      (one_div_le_one_div_of_le (by exact_mod_cast posLevel B) (by exact_mod_cast hb i (mem_range.mp hi)))
    exact max_eq_right (sub_nonpos.mpr h)
  refine ⟨b+(m-t),?_⟩
  have e := sum_range_add (fun i => extra y B (b+i)) (m-t) (min m t)
  rw [show m-t+min m t=m by omega,z,zero_add,sum_shift_period per] at e
  simpa only [total,m,← Nat.add_assoc] using e

theorem layer (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (H : Above y (runs p y) B t) (h : level L ≤ level B) :
    total y (runs p y) B ≤ total y (runs p y) L + t * (rate L - rate B) := by
  have dr : 0 ≤ rate L - rate B := sub_nonneg.mpr (one_div_le_one_div_of_le
    (by exact_mod_cast posLevel L) (by exact_mod_cast h))
  obtain ⟨a,e⟩ := onComplement hy hp hc he H
  have sp := start_period hy hp hc he
  have per (i : ℕ) : extra y L (i+runs p y) = extra y L i := by
    simp only [extra,gterm,klen,sp]
  let w := min (runs p y) t
  rw [e]
  calc
    _ ≤ ∑ i ∈ range w, (extra y L (a+i) + (rate L - rate B)) := by
      refine sum_le_sum fun i _ => max_le ?_ (add_nonneg (le_max_right _ _) dr)
      have := le_max_left (gterm y (a+i)-rate L) (0:ℝ)
      unfold extra
      linarith
    _ ≤ total y (runs p y) L + t * (rate L - rate B) := by
      rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, total, ← sum_shift_period per a]
      exact add_le_add (sum_le_sum_of_subset_of_nonneg (range_mono (min_le_left _ _))
        (fun i _ _ => le_max_right _ _)) (mul_le_mul_of_nonneg_right
          (by exact_mod_cast (show w ≤ t from min_le_right _ _)) dr)

theorem whole (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (B : ℕ) (hn : runs p y ≤ 106) :
    ShapeStep.gap p (oddCount p y) ≤ total y (runs p y) B + 106 * rate B := by
  apply (lam_le_sum_g hy hp hc he).trans
  calc
    _ ≤ ∑ i ∈ range (runs p y), (extra y B i + rate B) := by
      exact sum_le_sum fun i _ => sub_le_iff_le_add.mp (le_max_left _ _)
    _ ≤ _ := by
      rw [sum_add_distrib,sum_const,card_range,nsmul_eq_mul]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_right (by exact_mod_cast hn)
        (by unfold rate; exact one_div_nonneg.mpr (by positivity)))

private theorem fourReal (a b c d : ℝ)
    (ha : a ≤ rate 38) (hb : b ≤ rate 38) (hc : c ≤ rate 38) (hd : d ≤ rate 38)
    (ab : a+b ≤ 486 / (324 * 2^38)) (cd : c+d ≤ 486 / (324 * 2^38))
    (all : a+b+c+d ≤ 874 / (324 * 2^38)) :
    max (a-rate 43) 0 + max (b-rate 43) 0 + max (c-rate 43) 0 + max (d-rate 43) 0
      ≤ 874 / (324 * 2^38) - 4 * rate 43 := by
  -- With a missing term, at most one pair and one singleton are charged.
  norm_num [rate,level,cutoff] at *
  simp only [max_def]
  split_ifs <;> linarith

theorem four (hy : y%2=1) (hu : Unreachable (2^38-1) y)
    (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hm : 98 ≤ runs p y) (H : Above y (runs p y) 43 4) :
    total y (runs p y) 43 ≤ 874 / (324 * 2^38) - 4 * rate 43 := by
  obtain ⟨a,e⟩ := onComplement hy hp hc he H
  have one (i : ℕ) : gterm y i ≤ rate 38 := by
    have low := hu.floor (pos y i)
    change 2^38-1 < start y i at low
    exact (gterm_le_inv hy i).trans (one_div_le_one_div_of_le (by exact_mod_cast posLevel 38)
      (by exact_mod_cast (show level 38 ≤ start y i by change 2^38 ≤ _; omega)))
  have two (b : ℕ) : gterm y b + gterm y (b+1) ≤ 486 / (324 * 2^38) := by
    have h := arcCharge_le hy (by decide : 16 ≤ 2^38) hu b 2
    rw [show arcCharge 2 = 486 by decide +kernel] at h
    norm_num [sum_range_succ] at h ⊢; exact h
  have h := arcCharge_le hy (by decide : 16 ≤ 2^38) hu a 4
  rw [show arcCharge 4 = 874 by decide +kernel] at h
  rw [e,min_eq_right (by omega)]
  simp only [sum_range_succ, range_zero, sum_empty, zero_add, Nat.add_zero, extra]
  exact fourReal _ _ _ _ (one _) (one _) (one _) (one _) (two _) (two (a+2))
    (by norm_num [sum_range_succ] at h ⊢; exact h)

theorem singleGap (hy : y%2=1) (hu : Unreachable (2^38-1) y)
    (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hm : 98 ≤ runs p y) (hn : runs p y ≤ 106)
    (J : Clear y (runs p y) 4) (D : NineRise.High y (runs p y) 46 7)
    (A : NineRise.High y (runs p y) 49 11) (Z : NineRise.High y (runs p y) 64 14) :
    ShapeStep.gap p (oddCount p y) < 2777123 / (1000000 * 2^38) := by
  have u := four hy hu hp hc he hm J
  have v := layer (B:=46) hy hp hc he D (by decide : level 43 ≤ level 46)
  have w := layer (B:=49) hy hp hc he A (by decide : level 46 ≤ level 49)
  have z := layer (B:=64) hy hp hc he Z (by decide : level 49 ≤ level 64)
  have g := whole hy hp hc he 64 hn
  norm_num [rate,level,cutoff] at u v w z g ⊢
  linarith only [u,v,w,z,g]

theorem largeGap (hy : y%2=1)
    (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hn : runs p y ≤ 106)
    (J : Clear y (runs p y) 0) (D : NineRise.High y (runs p y) 46 3)
    (A : NineRise.High y (runs p y) 49 7) (Z : NineRise.High y (runs p y) 74 15) :
    ShapeStep.gap p (oddCount p y) < 82032 / (1000000 * 2^38) := by
  obtain ⟨_,u⟩ := onComplement (B:=43) hy hp hc he J
  have v := layer (B:=46) hy hp hc he D (by decide : level 43 ≤ level 46)
  have w := layer (B:=49) hy hp hc he A (by decide : level 46 ≤ level 49)
  have z := layer (B:=74) hy hp hc he Z (by decide : level 49 ≤ level 74)
  have g := whole hy hp hc he 74 hn
  norm_num [rate,level,cutoff] at u v w z g ⊢
  linarith only [u,v,w,z,g]

end TenRise
