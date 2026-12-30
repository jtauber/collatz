import RunPlan
import BandBounds

namespace Trade
open Cycles Terras RunBridge Top2p WindowTriple PackedTriple TripleCheck Finset Suffix Bands
set_option maxHeartbeats 32000000
set_option maxRecDepth 20000
set_option exponentiation.threshold 40000

def from74 (f : ℕ → ℕ) (j : ℕ) := 2972502+f (j-54)
def from122 (f : ℕ → ℕ) (j : ℕ) := 2972413+f (j-50)

/-- Any bound available at the old row-22 height works with both routes. -/
theorem entries {y N : ℕ} {f : ℕ → ℕ}
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y)
    (next : Fine y 532742806 f) :
    Envelope y 74 (from74 f) ∧ Envelope y 122 (from122 f) := by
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
  have e6261 := prunePrefix (e:=1915674) hy hN hu block6261 (by decide) (by decide) q0
  have e3766 := prunePrefix (e:=1152259) hy hN hu block3766 (by decide) (by decide) e6261
  have e2305 := prunePrefix (e:=705137) hy hN hu block2305 (by decide) (by decide) e3766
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
  simp only [← Nat.add_assoc, Nat.sub_sub] at Z high
  exact ⟨Z,high⟩

#print axioms entries
end Trade
