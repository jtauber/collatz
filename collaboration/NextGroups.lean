import Transfer

/- A test for one more run at each floor without using Five74.
All three remaining residue checks are explicit hypotheses. -/
namespace Trade
open Suffix Cycles Terras
set_option maxHeartbeats 32000000

set_option Elab.async false
variable (h₁ : ok 601374787 919094643 3 1 = true)
    (h₂ : ok 601374787 919094643 3 2 = true)
    (h₃ : ok 1139015114 2041666041 2 1 = true)
include h₁ h₂ h₃

theorem nextFive : Plan 184020684525 5 5294083706 := by
  have a : row 601374787 919094643 3 = true := by
    rw [row,Bool.and_eq_true]
    refine ⟨by decide,peelGroup h₂ (peelGroup h₁ ?_)⟩
    decide +kernel
  have b : row 1139015114 2041666041 2 = true := by
    rw [row,Bool.and_eq_true]
    refine ⟨by decide,peelGroup h₃ ?_⟩
    decide +kernel
  have pairs : tableOK 184020684525 [(919094643,3),(2041666041,2)] = true := by
    refine joinRow a ?_
    refine joinRow b ?_
    rfl
  apply tablePlan pairs
  decide +kernel

theorem oneMore (start24 : Plan 532742806 24 1025072341) :
    Plan 532742806 29 6319156047 := by
  have fit : 532742806 + 179*1025072341 ≤ 184020684525 + 305*24 := by decide +kernel
  exact Plan.join (e:=532742806) (t:=184020684525) (r:=24) (s:=5)
    (P:=1025072341) (K:=5294083706) start24 (nextFive h₁ h₂ h₃) fit

theorem afterThree (start24 : Plan 532742806 24 1025072341) {x p : ℕ}
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    93 ≤ runs p x ∧
      ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 136 ≤ runs p x) := by
  have plan : Plan 532742806 29 lastLimit :=
    complete (oneMore h₁ h₂ h₃ start24) le_rfl (by decide +kernel)
  exact ⟨at38Last plan (by decide) (by decide) hx hp hc hnt,
    fun hr => at71Last plan (by decide) (by decide) hx hp hc hr hnt⟩

#print axioms oneMore
#print axioms afterThree
end Trade
