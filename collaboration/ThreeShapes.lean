import Shared

/-!
For 88 runs, eliminate the fourth multiple as well. The last 63
positions of a 70-run interval use the stronger height threshold.
-/
namespace ShapeStep
open Cycles Terras Real Suffix TripleCheck
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem at_start_three {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hu : Unreachable (2^38-1) y) (hn : runs p y ≤ 88) :
    72057431991 ≤ oddCount p y ∨ ∃ x : ℕ, 1 ≤ x ∧ x ≤ 3 ∧
      p = x*10439860591 ∧ oddCount p y = x*6586818670 := by
  rcases at_start_four hy hp hc he hu hn with hk | ⟨x,h1,h4,ep,ek⟩
  · exact Or.inl hk
  by_cases h3 : x ≤ 3
  · exact Or.inr ⟨x,h1,h3,ep,ek⟩
  exfalso
  obtain rfl : x = 4 := by omega
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := sharedRows
  have tail := pair_tail hy hN hu (restart (restart (restart table)))
  have third := prepend hy hN hu (B:=131) (P:=152) (fun hs => upper131 hy hs)
    (by decide +kernel) tail
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  have hm : 0 < runs p y := by
    have e := pos_runs hy hp hc he
    by_contra! h0
    rw [show runs p y = 0 by omega,pos_zero] at e
    omega
  have hg := tier_gap (d:=70) (b:=63) hy hp hc he (by omega : 16 ≤ 2^38) hu
    (Nat.two_pow_pos 48) (Nat.two_pow_pos 134) hm hn ek.ge
    (cap_of_table hy hN hu (restart (restart table)) (by decide +kernel))
    (cap env (by decide +kernel))
  rw [ek,ep,show arcCharge (88-70) = 3590 by decide +kernel] at hg
  norm_num at hg
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  linarith only [hl,hh,hg]

theorem three_exceptions {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) (hn : runs p x ≤ 88) :
    72057431991 ≤ oddCount p x ∨ ∃ r : ℕ, 1 ≤ r ∧ r ≤ 3 ∧
      p = r*10439860591 ∧ oddCount p x = r*6586818670 := by
  obtain ⟨a, ha⟩ := exists_least hp hc
  let y := T^[a] x
  have hper : T^[p] y = y := by
    unfold y
    rw [iter_add, add_comm, ← iter_add, hc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i
    unfold y
    rw [iter_add]
    exact ha (a+i)
  have hu := unreachable_of_reaches_one hx reach_38 hnt
  have hy : 0 < y := by
    have := hu.floor a
    unfold y
    omega
  have hr : runs p y ≤ 88 := by
    unfold y
    rwa [runs_rotate hc a]
  have result := at_start_three (least_odd hy hmin) hp hper (least_pred_even hp hper hmin)
    (hu.shift a) hr
  unfold y at result
  rw [oddCount_rotate hc a] at result
  exact result

#print axioms three_exceptions
end ShapeStep
