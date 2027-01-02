import NineRise.Compare

/-! Conditional cycle bounds. Seven and Cover remain propositions to be
proved by finite classifications. The larger bound also needs Five329. -/
namespace NineRise
open Cycles Terras RunBridge Suffix Finset Trade Real
set_option maxRecDepth 40000
set_option maxHeartbeats 12000000
set_option exponentiation.threshold 40000


theorem large (seven : Seven) (nine : Cover) {y p s : ℕ} (hy : y%2=1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : 98 ≤ runs p y) (hn : runs p y ≤ s+69)
    (hs : 33 ≤ s) (ht : s ≤ 36) (Z : Envelope y 74 (shift74 s))
    (E : Envelope y 46 (D s)) (F : Envelope y 49 (A s))
    (W : Envelope y 122 (shiftCost s)) (big : 72057431991 ≤ oddCount p y) :
    870121826425948596728844073 ≤ oddCount p y := by
  have hN : 1024 ≤ 2^38 := by decide
  have d := direct (t:=2) hy hp hc he hn E (by omega)
    (lt_of_lt_of_le (by interval_cases s <;> decide +kernel) big)
  have a := direct (t:=6) hy hp hc he hn F (by omega)
    (lt_of_lt_of_le (by interval_cases s <;> decide +kernel) big)
  have z := direct (t:=14) hy hp hc he hn Z (by omega)
    (lt_of_lt_of_le (by interval_cases s <;> decide +kernel) big)
  have j := clearTwo seven nine hy hu hp hc he hm hn (by omega) Z big d
  have g := largeGap hy hp hc he (by omega) j d a z
  have k1 : 4656193084598 ≤ oddCount p y := by
    have hodd := one_le_oddCount hp hy
    have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
    have hg := Real.log_lt_log (by positivity) hpow
    rw [Real.log_pow, Real.log_pow] at hg
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=6186238995107) (B:=3903082244717) (C:=1193652440098)
      (D:=753110839881) (by decide +kernel) hodd (compare_lower u2 l3 (by decide +kernel))
      (sub_pos.mpr hg) ?_
    unfold ShapeStep.gap at g
    norm_num
    linarith only [g,hl,hh]
  have k2 := sharpen hy hp hc he hN hu hn k1 Z
    (s+69) 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    (by interval_cases s <;> decide +kernel) (by interval_cases s <;> decide +kernel)
  exact sharpen hy hp hc he hN hu hn k2 W
    (s+69) 550543198726409845420360681 347354084702895683704606156
    828567267217721441067369971 522767741723052913024237917
    (by interval_cases s <;> decide +kernel) (by interval_cases s <;> decide +kernel)

theorem reduce (seven : Seven) (nine : Cover) {s : ℕ} (hs : 33 ≤ s) (ht : s ≤ 36)
    (entry : ∀ y, y%2=1 → Unreachable (2^38-1) y → Envelope y 122 (shiftCost s))
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : s+70 ≤ runs p x := by
  refine Suffix.finish (n:=s+69) 7 90 870121826425948596728844073
    (by decide : 1024 ≤ 2^38) (by interval_cases s <;> decide +kernel)
    hx hp hc reach_38 hnt ?_
  intro y q hy hq he hpred hu hn _
  have hN : 1024 ≤ 2^38 := by decide
  have hm := runs_ge_98_at_38 hu.1 hq he (fun i eq => by have := hu.floor i; omega)
  have W := entry y hy hu
  have Z : Envelope y 74 (shift74 s) := (Bands.prepend hy hN hu Five74Cert.five74 W).1
  have E : Envelope y 46 (D s) := (prices seven nine hy hu Z).1
  have F : Envelope y 49 (A s) := prefix49 hy hN hu Z
  rcases splitCases hy hu hq he hpred hm hn hs ht E with big | ⟨ep,ek⟩
  · exact large seven nine hy hu hq he hpred hm hn hs ht Z E F W big
  · exact (single seven nine hy hu hq he hpred hm hn hs ht Z E F ep ek).elim

theorem runs_ge_105_of_searches (seven : Seven) (nine : Cover)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 105 ≤ runs p x :=
  reduce seven nine (s:=35) (by decide) (by decide)
    (fun _ hy hu => NextRise.entry35 Five202.complete202 hy (by decide : 1024 ≤ 2^38) hu)
    hx hp hc hnt

theorem runs_ge_106_of_searches (seven : Seven) (nine : Cover) (c : NextRise.complete329)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 106 ≤ runs p x :=
  reduce seven nine (s:=36) (by decide) (by decide)
    (fun _ hy hu => NextRise.entry36 Five202.complete202 c hy (by decide : 1024 ≤ 2^38) hu)
    hx hp hc hnt

#print axioms reduce
#print axioms runs_ge_105_of_searches
#print axioms runs_ge_106_of_searches
end NineRise
