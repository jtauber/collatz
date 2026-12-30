import NextGroups
import LateBounds
import FiveTransfer

namespace Trade
open Suffix Cycles Terras RunBridge

/-- The extra run from Five74 and the extra run from the two later pairs
can be used together. All four missing inputs are explicit. -/
theorem combined
    (h₁ : ok 601374787 919094643 3 1 = true)
    (h₂ : ok 601374787 919094643 3 2 = true)
    (h₃ : ok 1139015114 2041666041 2 1 = true)
    (five : Five74) {x p : ℕ}
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    94 ≤ runs p x ∧
      ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 137 ≤ runs p x) := by
  have plan : Plan 532742806 29 (lastLimit-2) :=
    complete (oneMore h₁ h₂ h₃ stage12) le_rfl (by decide +kernel)
  exact ⟨five38Last plan (by decide) (by decide) five hx hp hc hnt,
    fun hr => five71Last plan (by decide) (by decide) five hx hp hc hr hnt⟩

#check combined
#print axioms combined
end Trade
