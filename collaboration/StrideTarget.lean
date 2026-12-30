import StrideJoint
import CombinedSteps

/-! A concrete two-row target, independent of Five74. No result here
assumes a positive answer to the finite test unless explicitly stated. -/
namespace Trade
open Suffix Cycles Terras RunBridge
set_option Elab.async false
set_option maxHeartbeats 32000000

theorem first26 (h₁ : ok 601374787 919094643 3 1 = true)
    (h₂ : ok 601374787 919094643 3 2 = true) :
    Plan 532742806 26 1944166983 := by
  have a : row 601374787 919094643 3 = true := by
    rw [row,Bool.and_eq_true]
    refine ⟨by decide,peelGroup h₂ (peelGroup h₁ ?_)⟩
    decide +kernel
  exact Plan.join (e:=532742806) (t:=306*601374787) (r:=24) (s:=2)
    (P:=1025072341) (K:=919094642) stage12 (Plan.ofPair a) (by decide +kernel)

def strideTarget := Stride.joint 227803023 2 1500075522 5 3133408308 3

theorem stage30 (p : Plan 532742806 26 1944166983) (test : strideTarget = true) :
    Plan 532742806 30 6577650811 := by
  obtain ⟨a,b⟩ := Stride.joint_sound (t:=227803023) (m:=2)
    (H:=1500075522) (G:=5) (J:=3133408308) (F:=3) test
  have q : Plan 532742806 28 3444242504 :=
    Plan.join (e:=532742806) (t:=306*1139015115) (r:=26) (s:=2)
      (P:=1944166983) (K:=1500075521) p (Plan.ofPair a) (by decide +kernel)
  exact Plan.join (e:=532742806) (t:=306*2050227207) (r:=28) (s:=2)
    (P:=3444242504) (K:=3133408307) q (Plan.ofPair b) (by decide +kernel)

theorem push (p₁ : Plan 532742806 26 1944166983) (test : strideTarget = true)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    94 ≤ runs p x ∧ (Five74 → 95 ≤ runs p x) ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) →
      137 ≤ runs p x ∧ (Five74 → 138 ≤ runs p x)) := by
  have a : Plan 532742806 30 lastLimit :=
    complete (stage30 p₁ test) le_rfl (by decide +kernel)
  have b : Plan 532742806 30 (lastLimit-2) :=
    complete (stage30 p₁ test) le_rfl (by decide +kernel)
  exact ⟨at38Last a (by decide) (by decide) hx hp hc hnt,
    fun five => five38Last b (by decide) (by decide) five hx hp hc hnt,
    fun hr => ⟨at71Last a (by decide) (by decide) hx hp hc hr hnt,
      fun five => five71Last b (by decide) (by decide) five hx hp hc hr hnt⟩⟩

#print axioms stage30
#print axioms push
end Trade
