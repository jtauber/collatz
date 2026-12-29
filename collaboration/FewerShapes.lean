import Mixed
import TwoCuts
import Q21

/-!
The two-cut argument needs only one additional pair row to discard
multiples 5 and 6. The larger table in Mixed is used for the run bounds.
-/
namespace ShapeStep
open Cycles Terras Real Suffix TripleCheck
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

theorem at_start_four {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hu : Unreachable (2^38-1) y) (hn : runs p y ≤ 88) :
    72057431991 ≤ oddCount p y ∨ ∃ x : ℕ, 1 ≤ x ∧ x ≤ 4 ∧
      p = x*10439860591 ∧ oddCount p y = x*6586818670 := by
  rcases at_start hy hp hc he hu hn with hk | ⟨x,h1,h6,hp',hk'⟩
  · exact Or.inl hk
  by_cases h4 : x ≤ 4
  · exact Or.inr ⟨x,h1,h4,hp',hk'⟩
  exfalso
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows rows38 (v:=[(1226406,8)]) (joinRow more38_1 rfl)
  have tail := pair_tail hy hN hu (restart (restart table))
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) tail
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  have step {f : ℕ → ℕ} (ef : Envelope y 48 f)
      (test : f 66 + f 44 < 5*6586818670) :=
    cut_gap (d:=66) hy hp hc he (by omega : 16 ≤ 2^38) hu hn (by decide) ef
      (test.trans_le (by omega))
  have hg := step env (by decide +kernel)
  have hnum : arcCharge (88-66) = 4366 := by decide +kernel
  rw [hk',hp',hnum] at hg
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  rcases (show x = 5 ∨ x = 6 by omega) with rfl | rfl <;>
    norm_num at hg <;> linarith only [hl,hh,hg]

theorem four_exceptions {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) (hn : runs p x ≤ 88) :
    72057431991 ≤ oddCount p x ∨ ∃ r : ℕ, 1 ≤ r ∧ r ≤ 4 ∧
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
  have result := at_start_four (least_odd hy hmin) hp hper (least_pred_even hp hper hmin)
    (hu.shift a) hr
  unfold y at result
  rw [oddCount_rotate hc a] at result
  exact result

#print axioms four_exceptions
end ShapeStep
