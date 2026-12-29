import Frontier
import Row26
import Row27
import TripleRoute

/-!
One table at both floors. At the 38-bit floor we take three initial
triples, requiring nine runs to reach the original table's fourth row.
At 71 bits we use two initial triples to reach that same row.
-/
namespace Suffix
open Cycles Terras Real TripleCheck Finset
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem sharedRows : tableOK (306*49)
    ([(62,16),(93,80),(146,128),(233,96),(368,224),(589,112),
     (930,256),(1474,256),(2340,256),(3721,224),(5945,128),(9463,128),
     (15065,128),(23984,128),(38186,128),(60797,128),(96801,128),(156010,64),
     (251537,48),(409984,32),(672096,24)]
      ++ [(1226406,8),(1827255,32),(2949080,32),(4647329,64),(7433187,64),(11889038,64)]) = true := by
  exact extendRows rows38 (v:=[(1226406,8),(1827255,32),(2949080,32),(4647329,64),(7433187,64),(11889038,64)])
    (joinRow more38_1 (joinRow next38 (joinRow last38 (joinRow more38
      (joinRow row38_26 (joinRow row38_27 rfl))))))

theorem runs_ge_74_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 74 ≤ runs p x := by
  have hN : 1024 ≤ 2^38 := by decide +kernel
  refine finish (N:=2^38) (n:=73) 7 63 4640282259296926456 hN (by decide +kernel)
    hx hp hc reach_38 hnt ?_
  intro y q hy hq hcy he hu hn _
  have table := sharedRows
  have tail := pair_tail hy hN hu (restart (restart (restart table)))
  have third := prepend hy hN hu (B:=131) (P:=152) (fun hs => upper131 hy hs)
    (by decide +kernel) tail
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  rcases ShapeStep.at_start_four hy hq hcy he hu (by omega) with hk | ⟨r,h1,_,ep,ek⟩
  · have k2 := sharpen hy hq hcy he hN hu hn hk env
      73 217976794617 137528045312 1193652440098 753110839881
      (by decide +kernel) (by decide +kernel)
    exact advance hy hq hcy he hN hu hn k2 (restart table)
      73 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
      (by decide +kernel) (by decide +kernel)
  · exfalso
    by_cases h : r = 1
    · subst r
      exact exclude_first hy hq hcy he hu hn env (by decide) (by decide +kernel)
        (by omega) (by omega)
    exact exclude_later hy hq hcy he hu hn env (by decide) (by decide +kernel)
      (by omega) ep ek

#print axioms runs_ge_74_at_38
end Suffix
