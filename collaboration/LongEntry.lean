import FurtherBounds
import FiveTransfer

/- Early blocks can buy runs for both cycle arguments at once.
The only job of the block is to reach the common continuation at 1444 bits
with a certified bound on the number of odd inputs. -/
namespace Trade
open Cycles Terras RunBridge Top2p WindowTriple PackedTriple TripleCheck Finset Suffix Bands

set_option maxHeartbeats 650000
set_option maxRecDepth 20000
set_option exponentiation.threshold 40000

/-- At height 122 the same twelve runs meet all three cap domains.
In particular, their final height is at most 162731/306 bits. -/
theorem firstTwelve (a : Cap 4 125 144) (b : Cap 4 203 223) (c : Cap 4 333 354) :
    Plan (306*122) 12 721 := by
  have p : Plan (306*122) 4 144 := (Plan.ofCap a).lower (by decide)
  have q := p.join (Plan.ofCap b) (by decide)
  have t := q.join (Plan.ofCap c) (by decide)
  exact t

/-- These two triple bounds are already internal to the project. -/
theorem early18 (p : Plan (306*122) 12 721) : Plan (306*122) 18 2244 := by
  have a := p.join (Plan.ofCap (cap3_of_upper upper563)) (by decide)
  have b := a.join (Plan.ofCap Triple905.upper) (by decide)
  exact b

/-- Only 632 is needed at the next row, even with no improvement at 905 bits. -/
theorem early19 (p : Plan (306*122) 12 721) (four : Cap 4 532 632) :
    Plan (306*122) 19 2287 := by
  have a := p.join (Plan.ofCap four) (by decide)
  have b := a.join (Plan.ofCap Triple905.upper) (by decide)
  exact b

/-- Trade the height of the second four-run table against its cost.
For example (A,B,C) = (554,852,1013) or (608,884,959). -/
theorem early20 {A B C : ℕ} (p : Plan (306*122) 12 721)
    (four : Cap 4 532 A) (five : Cap 4 B C)
    (fit : 162731 + 179*A ≤ 306*B + 1220) :
    Plan (306*122) 20 (721+A+C) := by
  have a := p.join (Plan.ofCap four) (by decide)
  have b := a.join (Plan.ofCap five) (by omega)
  exact b

set_option maxHeartbeats 6000000

theorem Plan.take {e r s K : ℕ} (p : Plan e r K) (le : s ≤ r) : Plan e s K := by
  intro y N hy hN hu a hs
  exact (sum_le_sum_of_subset_of_nonneg (range_mono le) (by intros; omega)).trans
    (p y N hy hN hu a hs)

def highCost (s j : ℕ) := 2954331 + tail (lastLimit-14) s (j-22)

/-- The last eleven pairs and the same stage29 can be entered directly
from either of the high floors (9322 or 5847 bits). -/
theorem highRestart {y N s : ℕ} (late : Plan 532742806 s (lastLimit-14))
    (lo : 29 ≤ s) (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) : Fine y 3265493 (highCost s) := by
  have fit : 532742806 + 179*(lastLimit-14) ≤ lastHeight + 305*s := by
    unfold lastLimit lastHeight
    omega
  have bound := late.splice (t:=lastHeight) fit hy hN hu (fun a j =>
    arc_le hy hN hu j a lastHeight [] rfl)
  have next : Fine y 532742806 (tail (lastLimit-14) s) := by
    intro a j hs
    unfold tail
    by_cases hj : j=0
    · simp [hj]
    rw [ite_eq_right hj]
    exact bound a j hs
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
  simp only [← Nat.add_assoc, Nat.sub_sub] at q0
  exact q0

/-- Prepending twelve more runs takes us back to the 1444-bit row. -/
theorem middle34 {y N s : ℕ} (late : Plan 532742806 s (lastLimit-14))
    (lo : 29 ≤ s) (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) :
    Fine y 440953 (fun j => 2970131 + tail (lastLimit-14) s (j-34)) := by
  have q0 := highRestart late lo hy hN hu
  have e6261 := prunePrefix (e:=1915674) hy hN hu block6261 (by decide) (by decide) q0
  have e3766 := prunePrefix (e:=1152259) hy hN hu block3766 (by decide) (by decide) e6261
  have e2305 := prunePrefix (e:=705137) hy hN hu block2305 (by decide) (by decide) e3766
  have e1444 := prunePrefix (e:=440953) hy hN hu
    (pruneFromPairs (K:=1481) (L:=21) (by decide : 0 < 145) cachedPair1444 longCheck)
    (by decide) (by decide) e2305
  simp only [highCost, ← Nat.add_assoc, Nat.sub_sub] at e1444
  exact e1444

/-- At most 20 early runs can be used here. The height constraint
therefore allows at most 2288 odd steps. The endpoint test charges the
early block twice, so we pay for six more by cutting the late price by 12. -/
def shiftCost (r j : ℕ) := 2972419 + tail (lastLimit-14) r (j-50)
def shift74 (r j : ℕ) := 90 + shiftCost r (j-5)
def shift77 (r j : ℕ) := 97 + shiftCost r (j-4)

theorem earlyCeiling {j K : ℕ} (hj : j ≤ 20)
    (land : 37332 + 179*K ≤ 440953 + 305*j) : K ≤ 2288 := by omega

theorem sharp19 (A : ℕ) : 37332 + 179*(721+A+934) ≤ 440953 + 305*19 ↔ A ≤ 632 := by omega

theorem sharp20 (A C : ℕ) : 37332 + 179*(721+A+C) ≤ 440953 + 305*20 ↔ A+C ≤ 1567 := by omega

/-- In the tight endpoint comparison the early cost is charged twice.
At 2288 the chosen late allowance is the largest integer that passes. -/
theorem lateCeiling (L : ℕ) :
    2*(2644+59+90+2970131+2288) + L < 6586818670 ↔ L ≤ lastLimit-14 := by
  unfold lastLimit
  omega

/-- For the 20-run split the largest possible common difference between
the four-run allowances and the input bit widths is exactly 75.
This optimizes the search targets, not the actual Collatz maxima. -/
theorem balancedTarget (d : ℕ) :
    (∃ A B C : ℕ, 162731 + 179*A ≤ 306*B + 1220 ∧ A+C ≤ 1567 ∧
      532+d ≤ A ∧ B+d ≤ C) ↔ d ≤ 75 := by
  constructor
  · rintro ⟨A,B,C,fit,price,hA,hC⟩
    omega
  · intro hd
    exact ⟨608,884,959,by decide,by decide,by omega,by omega⟩

/-- Delay the expensive part of the old envelope by the extra early runs.
The truncated subtractions also cover prefixes ending inside a block. -/
theorem shiftEntry {y N r s K : ℕ} (p : Plan (306*122) (r+16-s) K)
    (late : Plan 532742806 s (lastLimit-14))
    (lo : 29 ≤ s) (le : s ≤ r) (hi : r ≤ 33)
    (hk : 37332 + 179*K ≤ 440953 + 305*(r+16-s))
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) :
    Envelope y 122 (shiftCost r) := by
  have budget := earlyCeiling (by omega) hk
  have W := p.splice (t:=440953) (by omega) hy hN hu (middle34 late lo hy hN hu)
  intro a j hs
  apply (W a j (height_of_lt hs)).trans
  simp only [shiftCost, tail]
  rw [show j-(r+16-s)-34-s = j-50-r by omega]
  split_ifs <;> omega

set_option maxHeartbeats 60000000

private theorem shiftTests (r : ℕ) (lo : 29 ≤ r) (hi : r ≤ 33) :
    TwoTests (r+64) (shift74 r) (shift77 r) ∧
    Bands.WideProfileTest (r+107) (shift74 r) (shift77 r) (shiftCost r)
      (highCost 29) (highCost 29) ∧
    ∑ i ∈ range (r+107), Bands.widePrice (r+107) (i+1) ≤ 135+4*2^42+2^45 := by
  interval_cases r <;> (unfold TwoTests Bands.WideProfileTest; decide +kernel)

/-- Only the combined length of the two variable blocks matters. Their
lengths add to r+16, and the 34 intervening runs remain fixed. -/
theorem exchangeRuns {x p r s K : ℕ} (plan : Plan (306*122) (r+16-s) K)
    (late : Plan 532742806 s (lastLimit-14)) (lo : 29 ≤ s) (le : s ≤ r)
    (hi : r ≤ 33) (hk : 37332 + 179*K ≤ 440953 + 305*(r+16-s)) (five : Five74)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    r+65 ≤ runs p x ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → r+108 ≤ runs p x) := by
  obtain ⟨small,wide,total⟩ := shiftTests r (lo.trans le) hi
  constructor
  · refine finishEndpoints (n:=r+64) hx hp hc hnt (by omega) (by omega) ?_
    intro y hy hu
    have hN : 1024 ≤ 2^38 := by decide +kernel
    obtain ⟨Z,G⟩ := Bands.prepend hy hN hu five (shiftEntry plan late lo le hi hk hy hN hu)
    exact ⟨_,_,Z,G,small⟩
  · intro hreach
    refine Bands.finishFive (n:=r+107) hx hp hc hreach hnt (by omega) (by omega) total ?_
    intro y hy hu
    have hN : 1024 ≤ 2^71 := by decide +kernel
    have W := shiftEntry plan late lo le hi hk hy hN hu
    obtain ⟨Z,G⟩ := Bands.prepend hy hN hu five W
    have W' : Envelope y 119 (shiftCost r) := fun a j hs => W a j
      (hs.trans (by decide : (2:ℕ)^119 < 2^122))
    have Q := highRestart (late.take lo) le_rfl hy hN hu
    have H : Envelope y 9322 (highCost 29) := fun a j hs => Q a j
      (height_of_lt (hs.trans (by decide +kernel : (2:ℕ)^9322 < 2^10671)))
    have L : Envelope y 5847 (highCost 29) := fun a j hs => H a j
      (hs.trans (by decide +kernel : (2:ℕ)^5847 < 2^9322))
    exact ⟨_,_,_,_,_,Z,G,W',H,L,wide⟩

/-- Specialize to the already checked late block. -/
theorem shifted {x p r K : ℕ} (plan : Plan (306*122) (r-13) K)
    (lo : 31 ≤ r) (hi : r ≤ 33) (hk : 37332 + 179*K ≤ 440953 + 305*(r-13)) (five : Five74)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    r+65 ≤ runs p x ∧
    ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → r+108 ≤ runs p x) := by
  have late : Plan 532742806 29 (lastLimit-14) :=
    complete stage29 le_rfl (by decide +kernel)
  rw [show r-13 = r+16-29 by omega] at plan hk
  exact exchangeRuns plan late le_rfl (by omega) hi hk five hx hp hc hnt

#print axioms exchangeRuns
#print axioms balancedTarget
#print axioms firstTwelve
#print axioms shifted
end Trade
