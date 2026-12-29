import LocalBounds
import Rows33

namespace Suffix
open Cycles Terras WindowTriple PackedTriple TripleCheck
set_option maxHeartbeats 30000000
set_option maxRecDepth 10000

private theorem moreChecks {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) :
    ∃ f g v, Envelope y 48 f ∧ Envelope y 81 g ∧ Envelope y 134 v ∧
      Pass38 81 f g ∧ Pass77 125 g v := by
  have table := rows33
  have r2 := restart (restart table)
  have tail := pair_tail hy hN hu (restart (restart (restart (restart r2))))
  obtain ⟨first,second⟩ := liftLocal hy hN hu tail
  refine ⟨_,_,_,first,second,pair_tail hy hN hu r2,?_,?_⟩
  · unfold Pass38
    decide +kernel
  · unfold Pass77
    decide +kernel

theorem runs_ge_82_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 82 ≤ runs p x := by
  refine finish38 (n:=81) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨f,g,_,F,G,_,test,_⟩ := moreChecks hy hN hu
  exact ⟨f,g,F,G,test⟩

theorem runs_ge_126_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 126 ≤ runs p x := by
  refine finish77 (n:=125) hx hp hc hreach hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨_,g,v,_,G,V,_,test⟩ := moreChecks hy hN hu
  exact ⟨g,v,fun a j hs => G a j (lt_trans hs (by decide : (2:ℕ)^77 < 2^81)),V,test⟩

#print axioms runs_ge_82_at_38
#print axioms runs_ge_126_at_71
end Suffix
