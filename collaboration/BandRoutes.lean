import BandCore
import BandPairs
import DualBounds
import Local74

namespace Bands
open Cycles Terras RunBridge Top2p WindowTriple PackedTriple TripleCheck Finset Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 20000
set_option exponentiation.threshold 40000

def Escape3 (B K : ℕ) : Prop :=
  ∀ x : ℕ, x%2=1 → x < 2^B → K < count 3 x → ∃ j, T^[j] x = 1

set_option linter.defProp false in
def tail22 := restart (restart (restart (restart (restart (restart (restart (restart afterFourteen)))))))

private def cost {h : ℕ} {u : List (ℕ × ℕ)} (_ : tableOK h u = true) (j : ℕ) :=
  arcBound j h u

def after122 (j : ℕ) := 2972413 + cost tail22 (j-50)

/-- Precision recovered in the pair rows pays for the excess in the
three-run bounds. Both starting heights share the same continuation. -/
theorem joint {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y)
    (a : Escape3 2305 2503) (b : Escape3 3766 4270) (c : Escape3 6261 7546) :
    Envelope y 122 after122 ∧
    ∃ z g w d e, Envelope y 74 z ∧ Envelope y 77 g ∧ Envelope y 119 w ∧
      Envelope y 9322 d ∧ Envelope y 5847 e ∧
      TwoTests 89 z g ∧ ProfileTest 132 z g w d e := by
  have next := fun i j => arc_le hy hN hu j i _ _ tail22
  have q10 := prunePrefix (e:=333842858) hy hN hu
    (pairEscape (K:=1107496) pair1090990) (by decide) (by decide) next
  have q9 := prunePrefix (e:=209718245) hy hN hu
    (pairEscape (K:=693437) pair685354) (by decide) (by decide) q10
  have q8 := prunePrefix (e:=131859583) hy hN hu
    (pairEscape (K:=434968) pair430914) (by decide) (by decide) q9
  have q7 := prunePrefix (e:=82969386) hy hN hu
    (pairEscape (K:=273133) pair271142) (by decide) (by decide) q8
  have q6 := prunePrefix (e:=52234801) hy hN hu
    (pairEscape (K:=171705) pair170702) (by decide) (by decide) q7
  have q5 := prunePrefix (e:=32899115) hy hN hu
    (pairEscape (K:=108024) pair107514) (by decide) (by decide) q6
  have q4 := prunePrefix (e:=20726651) hy hN hu
    (pairEscape (K:=68006) pair67735) (by decide) (by decide) q5
  have q3 := prunePrefix (e:=13059796) hy hN hu
    (pairEscape (K:=42835) pair42680) (by decide) (by decide) q4
  have q2 := prunePrefix (e:=8229375) hy hN hu
    (pairEscape (K:=26989) pair26894) (by decide) (by decide) q3
  have q1 := prunePrefix (e:=5184837) hy hN hu
    (pairEscape (K:=17012) pair16944) (by decide) (by decide) q2
  have q0 := prunePrefix (e:=3265493) hy hN hu
    (pairEscape (K:=10726) pair10672) (by decide) (by decide) q1
  have e6261 := prunePrefix (e:=1915674) hy hN hu c (by decide) (by decide) q0
  have e3766 := prunePrefix (e:=1152259) hy hN hu b (by decide) (by decide) e6261
  have e2305 := prunePrefix (e:=705137) hy hN hu a (by decide) (by decide) e3766
  have e1444 := prunePrefix (e:=440953) hy hN hu
    (pruneFromPairs (K:=1481) (L:=21) (by decide : 0 < 145) cachedPair1444 longCheck)
    (by decide) (by decide) e2305
  have e905 := addFine (e:=274682) hy hN hu Triple905.upper (by decide) (by decide) e1444
  have e563 := addFine (e:=170166) hy hN hu (cap3_of_upper upper563)
    (by decide) (by decide) e905
  have e348 := addFine (e:=104493) hy hN hu (cap3_of_upper upper348)
    (by decide) (by decide) e563
  have e214 := addFine (e:=63522) hy hN hu (cap3_of_upper upper217)
    (by decide) (by decide) e348
  have e125 := addFine (e:=37355) hy hN hu DualQuad.upper125 (by decide) (by decide) e214
  have e74 := addFine (e:=306*74) hy hN hu Local74.upper le_rfl (by decide) e125
  have Z : Envelope y 74 _ := fun i j hs => e74 i j (height_of_lt hs)
  have high : Envelope y 122 _ := fun i j hs => e125 i j (height_of_lt hs)
  have W : Envelope y 119 _ := fun i j hs =>
    high i j (hs.trans (by decide : (2:ℕ)^119 < 2^122))
  have hhigh : Envelope y 122 after122 := by
    simp only [← Nat.add_assoc, Nat.sub_sub] at high
    exact high
  refine And.intro hhigh ?_
  have G := Escape.prepend77 hy hN hu W
  refine ⟨_,_,_,_,_,Z,G,W,pair_tail hy hN hu (restart afterTen),
    pair_tail hy hN hu afterTen,?_,?_⟩
  · unfold TwoTests
    decide +kernel
  · unfold ProfileTest
    decide +kernel

theorem routes {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y)
    (a : Escape3 2305 2503) (b : Escape3 3766 4270) (c : Escape3 6261 7546) :
    ∃ z g w d e, Envelope y 74 z ∧ Envelope y 77 g ∧ Envelope y 119 w ∧
      Envelope y 9322 d ∧ Envelope y 5847 e ∧
      TwoTests 89 z g ∧ ProfileTest 132 z g w d e :=
  (joint hy hN hu a b c).2

#print axioms joint
end Bands
