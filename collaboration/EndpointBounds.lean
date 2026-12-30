import EndpointGap
import ShortBlocks
import Quad43
import FiveRoute

namespace Suffix
open Cycles Terras Real RunBridge
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

def TwoTests (n : ℕ) (z g : ℕ → ℕ) : Prop :=
  let f := fun j : ℕ => 47+z (j-3)
  let l := fun j : ℕ => 59+z (j-4)
  BaseTests n f g ∧
  2644 + f (n-5-1) + (2644 + f (n/2-1)) < 6586818670 ∧
  2644 + l (4-1) + (2644 + l (n-4-1)) < 6586818670

/-- A 49-bit triple and a 43-bit quadruple meet the same continuation
height. Two low endpoints four runs apart would have to pay for a
short arc and an arc containing at most n-4 runs. -/
theorem finishEndpoints {x p n : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) (lo : 16 ≤ n) (hi : n ≤ 97)
    (build : ∀ y, y%2=1 → Unreachable (2^38-1) y →
      ∃ z g, Envelope y 74 z ∧ Envelope y 77 g ∧ TwoTests n z g) :
    n+1 ≤ runs p x := by
  refine finishFlexible hx hp hcyc hnt lo hi ?_
  intro y hy hu
  obtain ⟨z,g,Z,G,base,first,second⟩ := build y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have F := prefix49 hy hN hu Z
  have L := addCap hy hN hu Quad43.upper (le_refl 43) (by decide) Z
  refine ⟨_,_,fun a j hs => F a j (hs.trans (by decide : (2:ℕ)^48 < 2^49)),G,base,?_⟩
  intro hc he _ hn ep ek
  have hd := endpoint_gap (d:=n-5) (r:=4) hy hp hc he (by omega : 16 ≤ 2^38)
    hu hn (by omega) (by omega) ep.le (by decide : 49 ≤ 64) (by decide : 43 ≤ 64)
    F L (by rw [ek]; exact first) (by rw [ek]; exact second)
  rw [ek,ep,show arcCharge 4 = 874 by decide +kernel] at hd
  have nb : (↑(n-5:ℕ) : ℝ) ≤ 92 := by exact_mod_cast (show n-5 ≤ 92 by omega)
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  norm_num at hd
  linarith only [hd,hl,hh,nb]

theorem runs_ge_85_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 85 ≤ runs p x := by
  refine finishEndpoints (n:=84) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have rest := pair_tail hy hN hu afterSeven
  obtain ⟨G,_⟩ := quadRoutes hy hN hu rest
  refine ⟨_,_,fun a j hs => G a j (hs.trans (by decide : (2:ℕ)^74 < 2^77)),G,?_⟩
  unfold TwoTests
  decide +kernel

#print axioms finishEndpoints
#print axioms runs_ge_85_at_38
end Suffix

namespace RunBridge
open Cycles Terras Suffix
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

/-- The same 13 inputs as the earlier 96, with no five-run input. -/
theorem runs_ge_97_of_caps (data : Common) (small : Cap 4 74 89)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 97 ≤ runs p x := by
  refine finishEndpoints (n:=96) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have rest := pair_tail hy hN hu afterFourteen
  obtain ⟨Z,G,_⟩ := liftFine hy hN hu data small rest
  exact ⟨_,_,Z,G,by unfold TwoTests; decide +kernel⟩

theorem runs_ge_98_of_cut (data : CutData)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 98 ≤ runs p x := by
  refine finishEndpoints (n:=97) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have rest := pair_tail hy hN hu afterFourteen
  obtain ⟨Z,G,_⟩ := revisedRoutes hy hN hu data rest
  exact ⟨_,_,Z,G,by unfold TwoTests; decide +kernel⟩

#print axioms runs_ge_97_of_caps
#print axioms runs_ge_98_of_cut
end RunBridge
