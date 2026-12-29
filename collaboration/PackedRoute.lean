import PackedSound
import PackedTable
import GroupSound

/-! The packed test implies the original finite test, including every
small-q modulus and the final check covering all larger shifts. -/
namespace PackedTriple
open Cycles Terras
set_option maxHeartbeats 6000000
set_option maxRecDepth 10000

theorem middle_sound {B H L a b m : ℕ} (h : middle B H L a b m = true) :
    TripleCheck.groupMiddle B H L a b m = true := by
  simp only [middle,Bool.and_eq_true,decide_eq_true_eq] at h
  simp only [TripleCheck.groupMiddle,Bool.and_eq_true,decide_eq_true_eq]
  exact ⟨h.1, shifts_sound h.1.2.1 h.1.2.2.1 h.2⟩

theorem groups_sound {B H L G P : ℕ} (h : (List.range G).all (check B H L G P) = true) :
    TripleCheck.groups B H L G P = true := by
  simp only [check,List.all_eq_true,List.mem_range] at h
  simp only [TripleCheck.groups,TripleCheck.groupTest,List.all_eq_true,List.mem_range]
  exact fun i hi j hj => middle_sound (h i hi j hj)

theorem upper217 : TripleCheck.Upper 217 234 := by
  intro y j hy hs
  have hp := Nat.le_of_lt_succ (FullModulus.two_runs pair217 hy hs)
  exact Nat.le_of_lt_succ (TripleCheck.grouped_sound hy hs (by decide) hp
    (groups_sound table217))

#print axioms upper217
end PackedTriple
