import JointBounds
import Rows32
import Escape

/-! Preserve all the 1/306-bit increments instead of rounding up at
the end of each cap. The permitted height at the 852-bit row has
only 12 of these increments to spare. -/
namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

def Fine (y h : ℕ) (f : ℕ → ℕ) : Prop :=
  ∀ a j, Height (start y a) h → ∑ i ∈ range j, klen y (a+i) ≤ f j

theorem addFine {y N r B P e t : ℕ} {f : ℕ → ℕ}
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) (h : Cap r B P)
    (he : e ≤ 306*B) (hc : e+179*P ≤ t+305*r) (tail : Fine y t f) :
    Fine y e (fun j => P+f (j-r)) := by
  intro a j hs
  have hsum : ∑ i ∈ range r, klen y (a+i) ≤ P := by
    rw [← count_eq hy]
    exact h _ (start_odd hy a) (height_pow hs he)
  by_cases hj : j ≤ r
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (hsum.trans (Nat.le_add_right _ _))
  have hn : (e:ℝ)+179*(↑(∑ i ∈ range r, klen y (a+i) : ℕ):ℝ)
      ≤ (t:ℝ)+305*r := by
    exact_mod_cast (show e+179*(∑ i ∈ range r, klen y (a+i)) ≤ t+305*r by omega)
  have hh : Height (start y (a+r)) (t) := by
    unfold Height at *
    linarith only [hs,grow hy hN hu a r,
      mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]
  have htail := tail (a+r) (j-r) hh
  have split := sum_range_add (fun i => klen y (a+i)) r (j-r)
  rw [Nat.add_sub_of_le (by omega)] at split
  simp only [← Nat.add_assoc] at split
  rw [split]
  exact Nat.add_le_add hsum htail


def Pass138 (z g w : ℕ → ℕ) : Prop :=
  testCap 138 129 4640282259296926456 g = true ∧
  testCap 138 138 205632218873398596256 z = true ∧
  testCap 138 137 205632218873398596256 g = true ∧
  testCap 138 134 205632218873398596256 w = true ∧
  testCap 138 138 7941964418702608664581 w = true

def Pass94 (z g : ℕ → ℕ) : Prop :=
  let C := 2644
  let n := 94
  let f := fun j : ℕ => 60+z (j-3)
  testCap n (n-2) 72057431991 f = true ∧
  testCap n (n-16) 72057431991 g = true ∧
  testCap n n 137528045312 f = true ∧
  testCap n n (137528045312 + 753110839881) g = true ∧
  testCap n (n-8) (2*6586818670) f = true ∧
  C + f (n-4-1) + (C + f (n/2-1)) < 6586818670

/-- Feed *any* continuation at 37,692 bits through the same thirteen
caps. The two shorter paths share the last 41 runs of the long path. -/
theorem liftFine {y N : ℕ} {t : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (data : Common) (h74 : Cap 4 74 89)
    (rest : Envelope y 37692 t) :
    Envelope y 74 (fun j => 60818 + t (j-45)) ∧
    Envelope y 77 (fun j => 60816 + t (j-44)) ∧
    Envelope y 119 (fun j => 60729 + t (j-41)) := by
  obtain ⟨h125,h203,h333,h532,h852,h1371,h2228,h3499,h5582,h8903,h14197,h22633⟩ := data
  have tail : Fine y (306*37692) _ := fun a j hs => rest a j (height_pow hs le_rfl)
  have e22633 := addFine (e:=6840116) hy hN hu h22633 (by decide)
    (by decide +kernel) tail
  have e14197 := addFine (e:=4294398) hy hN hu h14197 (by decide)
    (by decide +kernel) e22633
  have e8903 := addFine (e:=2697022) hy hN hu h8903 (by decide)
    (by decide +kernel) e14197
  have e5582 := addFine (e:=1694821) hy hN hu h5582 (by decide)
    (by decide +kernel) e8903
  have e3499 := addFine (e:=1065835) hy hN hu h3499 (by decide)
    (by decide +kernel) e5582
  have e2228 := addFine (e:=664716) hy hN hu h2228 (by decide)
    (by decide +kernel) e3499
  have e1371 := addFine (e:=416821) hy hN hu h1371 (by decide)
    (by decide +kernel) e2228
  have e852 := addFine (e:=260700) hy hN hu h852 (by decide)
    (by decide +kernel) e1371
  have e532 := addFine (e:=162754) hy hN hu h532 (by decide)
    (by decide +kernel) e852
  have e333 := addFine (e:=100608) hy hN hu h333 (by decide)
    (by decide +kernel) e532
  have e203 := addFine (e:=61911) hy hN hu h203 (by decide)
    (by decide +kernel) e333
  have e125 := addFine (e:=37355) hy hN hu h125 (by decide)
    (by decide +kernel) e203
  have e74 := addFine (e:=22644) hy hN hu h74 (by decide)
    (by decide +kernel) e125
  have z : Envelope y 74 _ := fun a j hs => e74 a j (height_of_lt hs)
  have w : Envelope y 119 _ := fun a j hs => e125 a j (height_of_lt
    (hs.trans (by decide : (2:ℕ)^119 < 2^(37355/306))))
  have g := Escape.prepend77 hy hN hu w
  constructor
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using z
  constructor
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using g
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using w

theorem fineChecks {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (data : Common) (h74 : Cap 4 74 89) :
    ∃ z g w, Envelope y 74 z ∧ Envelope y 77 g ∧ Envelope y 119 w ∧ Pass138 z g w ∧ Pass94 z g := by
  have table := rows32
  have rest := pair_tail hy hN hu (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart table))))))))))))))
  obtain ⟨z,g,w⟩ := liftFine hy hN hu data h74 rest
  refine ⟨_,_,_,z,g,w,?_⟩
  unfold Pass138 Pass94
  decide +kernel

#print axioms fineChecks
end RunBridge
