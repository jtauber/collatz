import Bound95
import Rows33

namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

theorem runs_ge_96_of_caps (data : Common) (small : Cap 4 74 89)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 96 ≤ runs p x := by
  refine finishWith (n:=95) (B:=49) (C:=2644) hx hp hcyc hnt (by decide) (by decide)
    (.inr ⟨rfl,rfl⟩) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have rest := pair_tail hy hN hu afterFourteen
  obtain ⟨Z,G,_⟩ := liftFine hy hN hu data small rest
  have F := Escape.prepend (by decide) (by decide) Escape.clear49 Escape.pair49
    TripleCheck.max49.1 hy hN hu Z
  exact ⟨_,_,F,G,by unfold PassWith; decide +kernel⟩

#print axioms runs_ge_96_of_caps
end RunBridge
