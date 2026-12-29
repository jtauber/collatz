import WindowRoute
import Window563
import Finish38
import Finish71

namespace Suffix
open Cycles Terras WindowTriple PackedTriple TripleCheck
set_option maxHeartbeats 30000000
set_option maxRecDepth 10000

theorem upper563 : TripleCheck.Upper 563 589 :=
  certify (by decide : 0 < 113) (P:=578) pair563 table563

theorem runs_ge_80_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 80 ≤ runs p x := by
  refine finish38 (n:=79) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)
  have r2 := restart (restart table)
  have tail := pair_tail hy hN hu (restart (restart (restart (restart r2))))
  have sixth := prepend hy hN hu (B:=563) (P:=589) (fun hs => upper563 hy hs)
    (by decide +kernel) tail
  have fifth := prepend hy hN hu (B:=348) (P:=372) (fun hs => upper348 hy hs)
    (by decide +kernel) sixth
  have fourth := prepend hy hN hu (B:=214) (P:=234)
    (fun hs => Upper.restrict (b:=214) upper217 (by decide) hy hs) (by decide +kernel) fifth
  have third := prepend hy hN hu (B:=131) (P:=147) (fun hs => tight131 hy hs)
    (by decide +kernel) fourth
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have first := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  refine ⟨_,_,first,second,?_⟩
  unfold Pass38
  decide +kernel

theorem runs_ge_124_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 124 ≤ runs p x := by
  refine finish71 (n:=123) hx hp hc hreach hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  have table := extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)
  have r2 := restart (restart table)
  have tail := pair_tail hy hN hu (restart (restart (restart (restart r2))))
  have sixth := prepend hy hN hu (B:=563) (P:=589) (fun hs => upper563 hy hs)
    (by decide +kernel) tail
  have fifth := prepend hy hN hu (B:=348) (P:=372) (fun hs => upper348 hy hs)
    (by decide +kernel) sixth
  have fourth := prepend hy hN hu (B:=214) (P:=234)
    (fun hs => Upper.restrict (b:=214) upper217 (by decide) hy hs) (by decide +kernel) fifth
  have third := prepend hy hN hu (B:=131) (P:=147) (fun hs => tight131 hy hs)
    (by decide +kernel) fourth
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  refine ⟨_,_,second,pair_tail hy hN hu r2,?_⟩
  unfold Pass71
  decide +kernel

#print axioms upper563
#print axioms runs_ge_80_at_38
#print axioms runs_ge_124_at_71
end Suffix
