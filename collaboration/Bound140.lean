import Bound139
import Rows33

namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 12000

theorem runs_ge_140_of_caps (data : Common) (small : Cap 4 74 89)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 140 ≤ runs p x := by
  refine finishProfile (n:=139) hx hp hcyc hreach hnt (by decide) (by decide)
    (by decide +kernel) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  have rest := pair_tail hy hN hu afterFourteen
  obtain ⟨Z,G,W⟩ := liftFine hy hN hu data small rest
  refine ⟨_,_,_,_,_,Z,G,W,pair_tail hy hN hu (restart afterTen),pair_tail hy hN hu afterTen,?_⟩
  unfold ProfileTest
  decide +kernel

#print axioms runs_ge_140_of_caps
end RunBridge
