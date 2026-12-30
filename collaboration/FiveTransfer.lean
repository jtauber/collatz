import Transfer
import BandFive

namespace Trade
open Suffix Cycles Terras RunBridge Finset

set_option maxHeartbeats 60000000
set_option maxRecDepth 20000
set_option exponentiation.threshold 40000

def extra74 (r j : ℕ) := 90 + from122 (tail (lastLimit-2) r) (j-5)
def extra77 (r j : ℕ) := 97 + from122 (tail (lastLimit-2) r) (j-4)

private def score {h : ℕ} {u : List (ℕ × ℕ)} (_ : tableOK h u = true) (j : ℕ) :=
  arcBound j h u

private theorem nextTests (r : ℕ) (lo : 28 ≤ r) (hi : r ≤ 32) :
    TwoTests (r+64) (extra74 r) (extra77 r) ∧
    Bands.WideProfileTest (r+107) (extra74 r) (extra77 r) (from122 (tail (lastLimit-2) r))
      (score (restart afterTen)) (score afterTen) ∧
    ∑ i ∈ range (r+107), Bands.widePrice (r+107) (i+1) ≤ 135+4*2^42+2^45 := by
  interval_cases r <;> (unfold TwoTests Bands.WideProfileTest; decide +kernel)

theorem five38Last {x p r : ℕ} (plan : Plan 532742806 r (lastLimit-2))
    (lo : 28 ≤ r) (hi : r ≤ 32) (five : Five74)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    r+65 ≤ runs p x := by
  refine finishEndpoints (n:=r+64) hx hp hc hnt (by omega) (by omega) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨Z,G⟩ := Bands.prepend hy hN hu five (available plan lo (by decide +kernel) hy hN hu).2
  exact ⟨_,_,Z,G,(nextTests r lo hi).1⟩

theorem five71Last {x p r : ℕ} (plan : Plan 532742806 r (lastLimit-2))
    (lo : 28 ≤ r) (hi : r ≤ 32) (five : Five74)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : r+108 ≤ runs p x := by
  refine Bands.finishFive (n:=r+107) hx hp hc hreach hnt (by omega) (by omega)
    (nextTests r lo hi).2.2 ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  have W := (available plan lo (by decide +kernel) hy hN hu).2
  obtain ⟨Z,G⟩ := Bands.prepend hy hN hu five W
  have W' : Envelope y 119 (from122 (tail (lastLimit-2) r)) := fun a j hs => W a j
    (hs.trans (by decide : (2:ℕ)^119 < 2^122))
  exact ⟨_,_,_,_,_,Z,G,W',pair_tail hy hN hu (restart afterTen),
    pair_tail hy hN hu afterTen,(nextTests r lo hi).2.1⟩

theorem five38 {x p r K : ℕ} (plan : Plan 532742806 r K)
    (lo : 24 ≤ r) (hi : r ≤ 28) (hk : K ≤ limit) (five : Five74)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    r+69 ≤ runs p x := by
  exact five38Last (four plan lo hk) (by omega) (by omega) five hx hp hc hnt

theorem five71 {x p r K : ℕ} (plan : Plan 532742806 r K)
    (lo : 24 ≤ r) (hi : r ≤ 28) (hk : K ≤ limit) (five : Five74)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : r+112 ≤ runs p x := by
  exact five71Last (four plan lo hk) (by omega) (by omega) five hx hp hc hreach hnt

#print axioms five71Last
#print axioms five38Last
#print axioms five38
#print axioms five71
end Trade
