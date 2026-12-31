import LongEntry
import ThreeCaps

/- Paper 421 uses universal estimates from Paper 206 in a descent problem.
Here we test what four of those estimates would imply for cycles. No
numerical upper bound from either paper is taken as an axiom. -/
namespace Seven80
open Suffix Cycles Terras RunBridge Trade Top2p WindowTriple Bands Finset

set_option maxHeartbeats 32000000
set_option maxRecDepth 20000
set_option exponentiation.threshold 40000
set_option Elab.async false

/-- Gemini's example. Its first seven runs attain the proposed price. -/
def example80 : ℕ := 1014189101935975097022015

theorem witness :
    example80 % 2 = 1 ∧ example80 < 2^80 ∧ RunBridge.count 7 example80 = 109 := by
  decide +kernel

theorem necessary {K : ℕ} (h : Cap 7 80 K) : 109 ≤ K :=
  witness.2.2.symm.trans_le (h _ witness.1 witness.2.1)

/-- This universal obstruction does not itself occur on a cycle avoiding 1. -/
theorem reaches_one : T^[706] example80 = 1 := by
  have h : Escape.walk 1 (Escape.walk 6 (Escape.walk 7 (Escape.walk 9 example80))) = 1 := by
    decide +kernel
  simp only [Escape.walk_eq] at h
  exact h

/-- Starting at 77 bits buys 9 odd steps of aggregate flexibility across
the first three estimates. The next five-run estimate brings us to the
domain of the already verified 905-bit triple. -/
theorem lowPlan {A B C : ℕ} (a : Cap 7 80 A) (b : Cap 4 138 B)
    (c : Cap 5 229 C) (d : Cap 5 370 402)
    (h₁ : A ≤ 116) (h₂ : A+B ≤ 278) (h₃ : A+B+C ≤ 528) :
    Plan (306*77) 24 1864 := by
  have u : Plan (306*77) 7 A := (Plan.ofCap a).lower (by decide)
  have v := u.join (Plan.ofCap b) (by omega)
  have w := v.join (Plan.ofCap c) (by omega)
  have z := w.join (Plan.ofCap d) (by omega)
  have t := z.join (Plan.ofCap Triple905.upper) (by omega)
  intro y N hy hN hu i hs
  exact (t y N hy hN hu i hs).trans (by omega)

/-- Reuse the same 370-bit row from a different entry. Here it follows
the first two FourRise tables. The last join has only 66 height units spare. -/
theorem highPlan (d : Cap 5 370 402) : Plan (306*119) 19 2292 := by
  have u : Plan (306*119) 4 144 := (Plan.ofCap four125).lower (by decide)
  have v := u.join (Plan.ofCap four203) (by decide)
  have w := v.join (Plan.ofCap d) (by decide)
  have z := w.join (Plan.ofCap (cap3_of_upper upper563)) (by decide)
  have t := z.join (Plan.ofCap Triple905.upper) (by decide)
  exact t

def price (j : ℕ) := 2971995 + tail (lastLimit-14) 29 (j-58)
def other (j : ℕ) := 2972423 + tail (lastLimit-14) 29 (j-53)

private theorem late : Plan 532742806 29 (lastLimit-14) :=
  complete stage29 le_rfl (by decide +kernel)

private theorem small {y N : ℕ} (plan : Plan (306*77) 24 1864)
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) :
    Envelope y 74 price ∧ Envelope y 77 price := by
  have W := plan.splice (t:=440953) (by decide) hy hN hu (middle34 late le_rfl hy hN hu)
  simp only [← Nat.add_assoc, Nat.sub_sub] at W
  have G : Envelope y 77 price := fun i j hs => W i j (height_of_lt hs)
  exact ⟨fun i j hs => G i j (hs.trans (by decide : (2:ℕ)^74 < 2^77)), G⟩

theorem fromPlans (low : Plan (306*77) 24 1864) (high : Plan (306*119) 19 2292)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    97 ≤ runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 140 ≤ runs p x) := by
  constructor
  · refine finishEndpoints (n:=96) hx hp hc hnt (by decide) (by decide) ?_
    intro y hy hu
    obtain ⟨Z,G⟩ := small low hy (by decide) hu
    exact ⟨_,_,Z,G,by unfold TwoTests; decide +kernel⟩
  · intro hreach
    refine Bands.finishFive (n:=139) hx hp hc hreach hnt (by decide) (by decide)
      (by decide +kernel) ?_
    intro y hy hu
    have hN : 1024 ≤ 2^71 := by decide
    obtain ⟨Z,G⟩ := small low hy hN hu
    have H := high.splice (t:=440953) (by decide) hy hN hu (middle34 late le_rfl hy hN hu)
    simp only [← Nat.add_assoc, Nat.sub_sub] at H
    have W : Envelope y 119 other := fun i j hs => H i j (height_of_lt hs)
    have Q := highRestart late le_rfl hy hN hu
    have U : Envelope y 9322 (highCost 29) := fun i j hs => Q i j
      (height_of_lt (hs.trans (by decide +kernel : (2:ℕ)^9322 < 2^10671)))
    have V : Envelope y 5847 (highCost 29) := fun i j hs => U i j
      (hs.trans (by decide +kernel : (2:ℕ)^5847 < 2^9322))
    exact ⟨_,_,_,_,_,Z,G,W,U,V,by unfold WideProfileTest; decide +kernel⟩

/-- In particular, the four universal bounds used by Paper 421 suffice.
This theorem does not verify the four hypotheses. -/
theorem fromFour (a : Cap 7 80 109) (b : Cap 4 138 156)
    (c : Cap 5 229 254) (d : Cap 5 370 400)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    97 ≤ runs p x ∧ ((∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1) → 140 ≤ runs p x) := by
  have d' : Cap 5 370 402 := fun z ho hs => (d z ho hs).trans (by decide)
  exact fromPlans (lowPlan a b c d' (by decide) (by decide) (by decide)) (highPlan d')
    hx hp hc hnt

#print axioms witness
#print axioms necessary
#print axioms reaches_one
#print axioms fromFour
end Seven80
