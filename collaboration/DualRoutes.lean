import Caps1444

/- Two successive four-run estimates. An orbit starting at 77 bits
can enter the same continuation after only three runs by ruling
out the exceptional fast rises that subsequently visit the floor. -/
namespace Suffix
open Cycles Terras RunBridge Top2p WindowTriple PackedTriple TripleCheck Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 40000

theorem dualRoutes {y N : ℕ} {t : ℕ → ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (small : Cap 4 74 93) (middle : Cap 4 125 153)
    (rest : Fine y 705887 t) :
    Envelope y 74 (fun j => 3856+t (j-23)) ∧
    Envelope y 119 (fun j => 3763+t (j-19)) := by
  have e1444 := prunePrefix (e:=441669) hy hN hu
    (pruneFromPairs (K:=1481) (L:=21) (by decide : 0 < 145) cachedPair1444 longCheck)
    (by decide) (by decide) rest
  have e905 := addFine (e:=275398) hy hN hu Triple905.upper (by decide)
    (by decide +kernel) e1444
  have e563 := addFine (e:=170882) hy hN hu (cap3_of_upper upper563)
    (by decide) (by decide +kernel) e905
  have e348 := addFine (e:=105209) hy hN hu (cap3_of_upper upper348)
    (by decide) (by decide +kernel) e563
  have e214 := addFine (e:=64238) hy hN hu (cap3_of_upper upper217)
    (by decide) (by decide +kernel) e348
  have e125 := addFine (e:=38071) hy hN hu middle (by decide) (by decide) e214
  have e74 := addFine (e:=306*74) hy hN hu small le_rfl (by decide) e125
  have z : Envelope y 74 _ := fun a j hs => e74 a j (height_of_lt hs)
  have w : Envelope y 119 _ := fun a j hs => e125 a j (height_of_lt
    (hs.trans (by decide : (2:ℕ)^119 < 2^(38071/306))))
  exact ⟨by simpa only [← Nat.add_assoc, Nat.sub_sub] using z,
    by simpa only [← Nat.add_assoc, Nat.sub_sub] using w⟩

private theorem dualChecks {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (small : Cap 4 74 93) (middle : Cap 4 125 153) :
    ∃ z g w b c, Envelope y 74 z ∧ Envelope y 77 g ∧ Envelope y 119 w ∧
      Envelope y 9322 b ∧ Envelope y 5847 c ∧
      TwoTests 86 z g ∧ ProfileTest 129 z g w b c := by
  have next := fun a j => arc_le hy hN hu j a _ _ (restart afterSeven)
  obtain ⟨Z,W⟩ := dualRoutes hy hN hu small middle next
  have G := Escape.prepend77 hy hN hu W
  refine ⟨_,_,_,_,_,Z,G,W,pair_tail hy hN hu (restart afterTen),
    pair_tail hy hN hu afterTen,?_,?_⟩
  · unfold TwoTests
    decide +kernel
  · unfold ProfileTest
    decide +kernel

theorem dual38 (small : Cap 4 74 93) (middle : Cap 4 125 153) {x p : ℕ}
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    87 ≤ runs p x := by
  refine finishEndpoints (n:=86) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  obtain ⟨z,g,_,_,_,Z,G,_,_,_,test,_⟩ := dualChecks hy (by decide +kernel : 1024 ≤ 2^38)
    hu small middle
  exact ⟨z,g,Z,G,test⟩

theorem dual71 (small : Cap 4 74 93) (middle : Cap 4 125 153) {x p : ℕ}
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 130 ≤ runs p x := by
  refine finishProfile (n:=129) hx hp hc hreach hnt (by decide) (by decide)
    (by decide +kernel) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨z,g,w,b,c,Z,G,W,B,C,_,test⟩ := dualChecks hy hN hu small middle
  exact ⟨z,g,w,b,c,Z,G,W,B,C,test⟩

#print axioms dual38
#print axioms dual71
end Suffix
