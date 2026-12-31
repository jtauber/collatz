import LongEntry
import JumpBounds

/- Alternative certificate choices. The large Boolean checks below
are hypotheses throughout. They are unnecessary for DirectBounds. -/
namespace Trade
open Suffix Cycles Terras RunBridge Top2p WindowTriple
set_option Elab.async false
set_option maxHeartbeats 1500000

/-- Two four-run estimates suffice to improve the early block by one. -/
theorem early17 (a : Cap 4 125 144) (b : Cap 4 203 223) :
    Plan (306*122) 17 2262 := by
  have p : Plan (306*122) 4 144 := (Plan.ofCap a).lower (by decide)
  have q := p.join (Plan.ofCap b) (by decide)
  have r := q.join (Plan.ofCap (cap3_of_upper upper348)) (by decide)
  have s := r.join (Plan.ofCap (cap3_of_upper upper563)) (by decide)
  have t := s.join (Plan.ofCap Triple905.upper) (by decide)
  exact t

/-- Choose any one of four partitions of the 49 runs outside the fixed
middle block. A single partition suffices for both cycle arguments. -/
theorem anySplit {j K L x p : ℕ} (hj : 17 ≤ j) (hj' : j ≤ 20)
    (earlyBlock : Plan (306*122) j K) (budget : 37332 + 179*K ≤ 440953 + 305*j)
    (lateBlock : Plan 532742806 (49-j) L) (limitL : L ≤ lastLimit-14)
    (five : Five74) (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) :
    98 ≤ runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 141 ≤ runs p x) := by
  have late : Plan 532742806 (49-j) (lastLimit-14) :=
    fun y N hy hN hu a hs => (lateBlock y N hy hN hu a hs).trans limitL
  have e : Plan (306*122) (33+16-(49-j)) K := by
    rwa [show 33+16-(49-j) = j by omega]
  have fit : 37332 + 179*K ≤ 440953 + 305*(33+16-(49-j)) := by omega
  exact exchangeRuns (r:=33) (s:=49-j) e late (by omega) (by omega) le_rfl fit five hx hp hc hnt

/-- The 17+32 route avoids both the 333-bit and the 532-bit searches. -/
theorem split17_32 (a : Cap 4 125 144) (b : Cap 4 203 223)
    (t1 : jump1 = true) (t2 : jump2 = true) (t3 : jump3 = true)
    (five : Five74) {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) :
    98 ≤ runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 141 ≤ runs p x) :=
  anySplit (j:=17) le_rfl (by decide) (early17 a b) (by decide) (stage32 t1 t2 t3)
    (by decide) five hx hp hc hnt

/-- One extra early cap and the stride test suffice. -/
theorem split19_30 (twelve : Plan (306*122) 12 721)
    (four : Cap 4 532 632) (test : strideTarget = true)
    (five : Five74) {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) :
    98 ≤ runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 141 ≤ runs p x) :=
  anySplit (j:=19) (by decide) (by decide) (early19 twelve four) (by decide)
    (stage30 stage26 test) (by decide) five hx hp hc hnt

#print axioms anySplit
#print axioms split17_32
#print axioms split19_30
end Trade
