import BandRoutes
import BandProfile
import Falls77

namespace Bands
open Cycles Terras RunBridge Finset Suffix
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

/-- The five exceptional inputs are already certified to converge.
Exhaustiveness is the remaining hypothesis. -/
theorem fiveEscape (five : Five74) (x : ℕ) (hx : x%2=1)
    (hs : x < 2^74) (ht : 90 < count 5 x) : ∃ j, T^[j] x = 1 := by
  by_contra! hnt
  have hu : Unreachable (2^38-1) x :=
    unreachable_of_reaches_one (by omega) reach_38 hnt
  have H := highFive_check
  rw [List.all_eq_true] at H
  have val := H x (five x hx hs ht)
  rw [decide_eq_true_eq,Escape.walk_eq] at val
  have lo := hu.floor (2^10)
  omega

private theorem restartAt (y a r : ℕ) :
    start (start y a) r = start y (a+r) := by
  induction r with
  | zero => rw [start_zero,Nat.add_zero]
  | succ r ih => rw [start_succ, ih, ← Nat.add_assoc, start_succ]

/-- At 77 bits use the height test. At 74 bits use the count test.
Both enter the same continuation without assuming the 71-bit floor. -/
theorem prepend {y N : ℕ} {w : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (five : Five74) (W : Envelope y 122 w) :
    Envelope y 74 (fun j => 90+w (j-5)) ∧
    Envelope y 77 (fun j => 97+w (j-4)) := by
  have tail : Fine y (306*122) w := fun a j hs => W a j (height_pow hs le_rfl)
  have f := prunePrefix (e:=306*74) hy hN hu (fiveEscape five) le_rfl (by decide) tail
  refine ⟨fun a j hs => f a j (height_of_lt hs),?_⟩
  intro a j hs
  have small : ∑ i ∈ range 4, klen y (a+i) ≤ 97 := by
    rw [← count_eq hy]
    exact Quad77.upper _ (start_odd hy a) hs
  by_cases hj : j ≤ 4
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (small.trans (Nat.le_add_right _ _))
  have hl := Falls77.land_four hN _ (start_odd hy a) hs (hu.shift (pos y a))
  rw [restartAt] at hl
  have hit := W (a+4) (j-4) hl
  have split := sum_range_add (fun i => klen y (a+i)) 4 (j-4)
  rw [Nat.add_sub_of_le (by omega)] at split
  simp only [← Nat.add_assoc] at split
  rw [split]
  exact Nat.add_le_add small hit

theorem next38 (five : Five74)
    (a : Escape3 2305 2503) (b : Escape3 3766 4270) (c : Escape3 6261 7546)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 91 ≤ runs p x := by
  refine finishEndpoints (n:=90) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨Z,G⟩ := prepend hy hN hu five (joint hy hN hu a b c).1
  exact ⟨_,_,Z,G,by unfold TwoTests; decide +kernel⟩

theorem next71 (five : Five74)
    (a : Escape3 2305 2503) (b : Escape3 3766 4270) (c : Escape3 6261 7546)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 134 ≤ runs p x := by
  refine finishFive (n:=133) hx hp hc hreach hnt (by decide) (by decide)
    (by decide +kernel) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  have W := (joint hy hN hu a b c).1
  obtain ⟨Z,G⟩ := prepend hy hN hu five W
  have E : Envelope y 119 after122 := fun i j hs => W i j
    (hs.trans (by decide : (2:ℕ)^119 < 2^122))
  refine ⟨_,_,_,_,_,Z,G,E,pair_tail hy hN hu (restart afterTen),
    pair_tail hy hN hu afterTen,?_⟩
  unfold WideProfileTest
  decide +kernel

/-- Use the same alternative entry at the higher table supplied by
Common. No five-run search at 122 bits is needed in this implication. -/
theorem runs_ge_98_of_common_five (data : Common) (five : Five74)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x := by
  refine finishEndpoints (n:=97) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨W,_⟩ := landTail hy hN hu data (pair_tail hy hN hu afterFourteen)
  obtain ⟨Z,G⟩ := prepend hy hN hu five W
  exact ⟨_,_,Z,G,by unfold TwoTests; decide +kernel⟩

#print axioms runs_ge_98_of_common_five
#print axioms next38
#print axioms next71
end Bands
