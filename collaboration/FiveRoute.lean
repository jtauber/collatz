import Bound96
import Bound140

/- The 123-bit five-run maximum of 146 would be one too large for
this route. A fractional input cutoff avoids the exceptional input.
Both numerical alternatives below are explicit hypotheses. -/
namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

def outlier := 6680008571780294605158096375355918107

def Five123 : Prop := ∀ x : ℕ, x%2=1 → x < 2^123 → 145 < count 5 x → x = outlier

theorem outlier_check : outlier%2=1 ∧ outlier < 2^123 ∧
    count 5 outlier = 146 ∧ Escape.walk 11 outlier ≤ 2 := by decide +kernel

/-- A direct search can stop below the only reported outlier. -/
def FiveCut : Prop := ∀ x : ℕ, x%2=1 → x < 9*2^119 → count 5 x ≤ 145

theorem cut_of_five (five : Five123) : FiveCut := by
  intro x hx hs
  by_contra! h
  have he := five x hx (hs.trans (by decide +kernel)) h
  rw [he] at hs
  exact (by decide +kernel : ¬outlier < 9*2^119) hs

theorem input_cut {x : ℕ} (h : Height x 37355) : x < 9*2^119 := by
  have ha := Real.log_le_log (by positivity)
    (show (2:ℝ)^19 ≤ 9^6 by norm_num)
  rw [Real.log_pow,Real.log_pow] at ha
  have hh : (x:ℝ)+1 ≤ 9*2^119 := by
    apply (Real.log_le_log_iff (by positivity) (by positivity)).mp
    rw [Real.log_mul (by positivity) (by positivity),Real.log_pow]
    unfold Height at h
    push_cast at h ha ⊢
    linarith only [h,ha,Real.log_pos (by norm_num : (1:ℝ)<2)]
  exact (show x+1 ≤ 9*2^119 by exact_mod_cast hh)

/-- Replace the 125-bit four-run cap. All other numerical inputs
agree with the 96 and 140 implications. -/
def RevisedWith (five : Prop) : Prop :=
  Cap 4 74 89 ∧
  five ∧
  Cap 4 203 223 ∧
  Cap 4 333 354 ∧
  Cap 4 532 554 ∧
  Cap 4 852 879 ∧
  Cap 3 1371 1390 ∧
  Cap 3 2228 2246 ∧
  Cap 3 3499 3519 ∧
  Cap 3 5582 5604 ∧
  Cap 3 8903 8929 ∧
  Cap 3 14197 14227 ∧
  Cap 3 22633 22660

abbrev Revised := RevisedWith Five123
abbrev CutData := RevisedWith FiveCut

theorem revised_to_cut (data : Revised) : CutData :=
  ⟨data.1,cut_of_five data.2.1,data.2.2⟩

/-- Preserve the exact incoming height until the five-run test. -/
private theorem fiveFine {y N : ℕ} {f : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (five : FiveCut) (tail : Fine y 61911 f) :
    Fine y 37355 (fun j => 145+f (j-5)) := by
  intro a j hs
  have hsum : ∑ i ∈ range 5, klen y (a+i) ≤ 145 := by
    rw [← count_eq hy]
    exact five _ (start_odd hy a) (input_cut hs)
  by_cases hj : j ≤ 5
  · exact (sum_le_sum_of_subset_of_nonneg (range_mono hj) (by intros; omega)).trans
      (hsum.trans (Nat.le_add_right _ _))
  have hn : (37355:ℝ)+179*(↑(∑ i ∈ range 5, klen y (a+i) : ℕ):ℝ)
      ≤ (61911:ℝ)+305*5 := by
    exact_mod_cast (show 37355+179*(∑ i ∈ range 5, klen y (a+i)) ≤ 61911+305*5 by omega)
  have hh : Height (start y (a+5)) (61911) := by
    unfold Height at *
    have hg := grow hy hN hu a 5
    push_cast at hs hg hn ⊢
    linarith only [hs,hg,
      mul_le_mul_of_nonneg_right hn (Real.log_pos (by norm_num : (1:ℝ)<2)).le]
  have htail := tail (a+5) (j-5) hh
  have split := sum_range_add (fun i => klen y (a+i)) 5 (j-5)
  rw [Nat.add_sub_of_le (by omega)] at split
  simp only [← Nat.add_assoc] at split
  rw [split]
  exact Nat.add_le_add hsum htail

theorem revisedRoutes {y N : ℕ} {t : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (data : CutData) (rest : Envelope y 37692 t) :
    Envelope y 74 (fun j => 60819+t (j-46)) ∧
    Envelope y 77 (fun j => 60817+t (j-45)) ∧
    Envelope y 119 (fun j => 60730+t (j-42)) ∧
    Envelope y 5582 (fun j => 51420+t (j-12)) := by
  obtain ⟨h74,five,h203,h333,h532,h852,h1371,h2228,h3499,h5582,h8903,h14197,h22633⟩ := data
  have tail : Fine y (306*37692) _ := fun a j hs => rest a j (height_pow hs le_rfl)
  have e22633 := addFine (e:=6853387) hy hN hu h22633 (by decide)
    (by decide +kernel) tail
  have e14197 := addFine (e:=4307669) hy hN hu h14197 (by decide)
    (by decide +kernel) e22633
  have e8903 := addFine (e:=2710293) hy hN hu h8903 (by decide)
    (by decide +kernel) e14197
  have e5582 := addFine (e:=1708092) hy hN hu h5582 (by decide)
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
  have e123 := fiveFine hy hN hu five e203
  have e74 := addFine (e:=22644) hy hN hu h74 (by decide) (by decide +kernel) e123
  have z : Envelope y 74 _ := fun a j hs => e74 a j (height_of_lt hs)
  have w : Envelope y 119 _ := fun a j hs => e123 a j (height_of_lt
    (hs.trans (by decide : (2:ℕ)^119 < 2^(37355/306))))
  have g := Escape.prepend77 hy hN hu w
  have d : Envelope y 5582 _ := fun a j hs => e5582 a j (height_of_lt hs)
  refine ⟨?_,?_,?_,?_⟩
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using z
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using g
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using w
  · simpa only [← Nat.add_assoc, Nat.sub_sub] using d

theorem runs_ge_97_of_cut (data : CutData)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 97 ≤ runs p x := by
  refine finishWith (n:=96) (B:=49) (C:=2644) hx hp hcyc hnt (by decide) (by decide)
    (.inr ⟨rfl,rfl⟩) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have rest := pair_tail hy hN hu afterFourteen
  obtain ⟨Z,G,_⟩ := revisedRoutes hy hN hu data rest
  have F := Escape.prepend (by decide) (by decide) Escape.clear49 Escape.pair49
    TripleCheck.max49.1 hy hN hu Z
  exact ⟨_,_,F,G,by unfold PassWith; decide +kernel⟩

theorem runs_ge_141_of_cut (data : CutData)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x := by
  refine finishStaged (n:=140) hx hp hcyc hreach hnt (by decide) (by decide)
    (by decide +kernel) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  have rest := pair_tail hy hN hu afterFourteen
  obtain ⟨Z,G,W,D⟩ := revisedRoutes hy hN hu data rest
  refine ⟨_,_,_,_,_,2^93,Z,G,W,pair_tail hy hN hu (restart afterTen),
    pair_tail hy hN hu afterTen,?_,.inr ⟨le_rfl,_,D,by decide +kernel⟩⟩
  unfold ProfileTest
  decide +kernel

theorem runs_ge_97_of_revised (data : Revised)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 97 ≤ runs p x :=
  runs_ge_97_of_cut (revised_to_cut data) hx hp hcyc hnt

theorem runs_ge_141_of_revised (data : Revised)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 141 ≤ runs p x :=
  runs_ge_141_of_cut (revised_to_cut data) hx hp hcyc hreach hnt

#print axioms runs_ge_97_of_revised
#print axioms runs_ge_141_of_revised
#print axioms input_cut
#print axioms outlier_check
#print axioms revisedRoutes
#print axioms runs_ge_97_of_cut
#print axioms runs_ge_141_of_cut
end RunBridge
