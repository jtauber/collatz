import Seventy
import Row25

/-!
Past the unique-shape step. For K in the large range the new table
covers the entire cycle. For the multiples of q21 we distinguish
the first one and apply the shifted test only there.
-/
namespace Suffix
open Cycles Terras Real TripleCheck Finset
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem exclude_later {y p n : ℕ} {f : ℕ → ℕ} (hy : y%2=1)
    (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hu : Unreachable (2^38-1) y) (hn : runs p y ≤ n)
    (env : Envelope y 48 f) (hn' : 24 ≤ n ∧ n ≤ 74)
    (test : f (n-8) + f (n/2) < 2*6586818670)
    {r : ℕ} (hr : 2 ≤ r) (ep : p = r*10439860591) (ek : oddCount p y = r*6586818670) :
    False := by
  have g := cut_gap (d:=n-8) hy hp hc he (by omega : 16 ≤ 2^38) hu hn
    (by omega) env (test.trans_le (by omega))
  rw [ek,ep,show n-(n-8)=8 by omega,show arcCharge 8 = 1650 by decide +kernel] at g
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  have hn8 : (↑(n-8:ℕ):ℝ) ≤ 66 := by exact_mod_cast (show n-8 ≤ 66 by omega)
  have hr' : (2:ℝ) ≤ r := by exact_mod_cast hr
  have hgap : (278:ℝ)/(100*2^38) ≤ 10439860591*log 2 - 6586818670*log 3 := by
    linarith only [hl,hh]
  norm_num at g
  linarith only [g,hn8, mul_le_mul_of_nonneg_left hgap (Nat.cast_nonneg (α:=ℝ) r),hr']

theorem runs_ge_71_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 71 ≤ runs p x := by
  have hN : 1024 ≤ 2^38 := by decide +kernel
  refine finish (N:=2^38) (n:=70) 7 63 4640282259296926456 hN (by decide +kernel)
    hx hp hc reach_38 hnt ?_
  intro y q hy hq hcy he hu hn _
  have table := extendRows rows38 (v:=[(1226406,8),(1827255,32),(2949080,32),(4647329,64)])
    (joinRow more38_1 (joinRow next38 (joinRow last38 (joinRow more38 rfl))))
  have tail := pair_tail hy hN hu (restart (restart table))
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) tail
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  rcases ShapeStep.at_start_four hy hq hcy he hu (by omega) with hk | ⟨r,h1,_,ep,ek⟩
  · have k2 := sharpen hy hq hcy he hN hu hn hk env
      70 217976794617 137528045312 1193652440098 753110839881
      (by decide +kernel) (by decide +kernel)
    exact advance hy hq hcy he hN hu hn k2 (restart table)
      70 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
      (by decide +kernel) (by decide +kernel)
  · exfalso
    by_cases h : r = 1
    · subst r
      exact exclude_first hy hq hcy he hu hn env (by decide) (by decide +kernel)
        (by omega) (by omega)
    exact exclude_later hy hq hcy he hu hn env (by decide) (by decide +kernel)
      (by omega) ep ek

#print axioms runs_ge_71_at_38
end Suffix
