import Fine
import EscapeCheck49

/-!
The first three runs starting below 2^49 fit into the 74-bit row after
screening the short falls. The same 45-run cap chain used in Bound139
then gives 48 runs before the 37,692-bit pair-table entry.
-/
namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

theorem grow74 {y N j : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (hx : start y j < 2^49) : start y (j+3) < 2^74 :=
  Escape.grow (by decide) (by decide) Escape.clear49 Escape.pair49
    TripleCheck.max49.1 hy hN hu hx

theorem runs_ge_95_of_caps (data : Common) (small : Cap 4 74 89)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 95 ≤ runs p x := by
  refine finishWith (n:=94) (B:=49) (C:=2644) hx hp hcyc hnt (by decide) (by decide)
    (.inr ⟨rfl,rfl⟩) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨z,g,_,Z,G,_,_,test⟩ := fineChecks hy hN hu data small
  have F := Escape.prepend (by decide) (by decide) Escape.clear49 Escape.pair49
    TripleCheck.max49.1 hy hN hu Z
  exact ⟨_,_,F,G,test⟩

#print axioms grow74
#print axioms runs_ge_95_of_caps
end RunBridge
