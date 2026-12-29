import Window131
import WindowSound
import GroupSound

namespace WindowTriple
open Cycles Terras
set_option maxHeartbeats 6000000

theorem middle_sound {B H L a b m : ℕ} (h : middle B H L a b m = true) :
    TripleCheck.groupMiddle B H L a b m = true := by
  simp only [middle,Bool.and_eq_true,decide_eq_true_eq] at h
  simp only [TripleCheck.groupMiddle,Bool.and_eq_true,decide_eq_true_eq]
  exact ⟨h.1, test_sound h.1.2.1 h.1.2.2.1 h.1.2.2.2.2.2 h.2⟩

theorem certify {B K L G P : ℕ} (hg : 0 < G)
    (pair : FullModulus.checkPair B (P+1) = true)
    (rows : (List.range G).all (group B (K+1) L G P) = true) :
    TripleCheck.Upper B K := by
  intro y j hy hs
  have hp := Nat.le_of_lt_succ (FullModulus.two_runs pair hy hs)
  refine Nat.le_of_lt_succ (TripleCheck.grouped_sound (G:=G) (L:=L) hy hs hg hp ?_)
  simp only [group,List.all_eq_true,List.mem_range] at rows
  simp only [TripleCheck.groups,TripleCheck.groupTest,List.all_eq_true,List.mem_range]
  exact fun i hi k hk => middle_sound (rows i hi k hk)

theorem tight131 : TripleCheck.Upper 131 147 :=
  certify (by decide : 0 < 44) (P:=142) pair131 table131

theorem upper348 : TripleCheck.Upper 348 372 :=
  certify (by decide : 0 < 70) (P:=359) pair348 table348

#print axioms tight131
#print axioms upper348
end WindowTriple
