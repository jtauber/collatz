import TenRise.Layers
import NineCert.Complete
import Five329.Complete

/-! A conditional exclusion of 106 climbs. The determinant comparisons
extend NineRise.Compare and NineRise.Cycle. An extra two-tier estimate
at 49 and 74 bits is needed between the last two height regimes. -/
namespace TenRise
open Cycles Terras RunBridge Suffix Finset Trade Real ShapeStep
open NineRise (A Seven cheaperEnv direct landed)
set_option maxRecDepth 40000
set_option maxHeartbeats 32000000
set_option exponentiation.threshold 40000

variable {y p : ℕ}

theorem splitCases (hy : y%2=1) (hu : Unreachable (2^38-1) y)
    (hp : 0 < p) (hc : T^[p] y = y) (he : T^[p-1] y % 2 = 0)
    (hm : 98 ≤ runs p y) (hn : runs p y ≤ 106)
    (E : Envelope y 46 (NineRise.D 36)) :
    72057431991 ≤ oddCount p y ∨ p = 10439860591 ∧ oddCount p y = 6586818670 := by
  have hN : 1024 ≤ 2^38 := by decide
  have h16 : 16 ≤ 2^38 := by decide
  have hn' : runs p y ≤ 106 := by omega
  have hodd := one_le_oddCount hp hy
  have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow, Real.log_pow] at hg
  obtain ⟨hl,hu2,hl3,hh⟩ := log_two_three_55
  have k0 := sharpen hy hp hc he hN hu hn' hodd E
    0 272500658 171928773 357638239 225644606 rfl (by decide +kernel)
  have h0 := sharp_gap (d:=62) hy hp hc he h16 hu (Nat.two_pow_pos 46)
    (by omega) hn' k0 (cap E (by decide +kernel))
  have shapes : 72057431991 ≤ oddCount p y ∨
      ∃ r : ℕ, 1 ≤ r ∧ r < 10 ∧ p = r*10439860591 ∧ oddCount p y = r*6586818670 := by
    refine jump_or_multiple (A:=10439860591) (B:=6586818670)
      (C:=103768467013) (D:=65470613321) (R:=10)
      (by decide +kernel) (by decide +kernel) hodd ?_ (sub_pos.mpr hg) ?_
    · unfold gap; push_cast; linarith only [hu2,hl3]
    rw [show arcCharge (106-62) = 8634 by decide +kernel] at h0
    unfold gap; norm_num at h0 ⊢; linarith only [hl,hh,h0]
  rcases shapes with big | ⟨r,h1,h10,ep,ek⟩
  · exact Or.inl big
  by_cases hr : r=1
  · subst r; simp only [one_mul] at ep ek; exact Or.inr ⟨ep,ek⟩
  have hK : NineRise.D 36 (98) + NineRise.D 36 ((106)/2) < oddCount p y := by
    have test : NineRise.D 36 (98) + NineRise.D 36 ((106)/2) < 2*6586818670 := by
      decide +kernel
    omega
  have g := cut_gap (d:=98) hy hp hc he h16 hu hn (by omega) E hK
  rw [show 106-(98)=8 by omega, show arcCharge 8 = 1650 by decide +kernel, ek,ep] at g
  have bound : (↑(98:ℕ):ℝ) ≤ 98 := by exact_mod_cast (show 98 ≤ 98 by omega)
  have v : (278/100:ℝ) / 2^38 < 10439860591 * log 2 - 6586818670 * log 3 := by
    linarith only [hl,hh]
  have two : (2:ℝ) ≤ r := by exact_mod_cast (show 2 ≤ r by omega)
  have gv := mul_le_mul_of_nonneg_right two (by linarith only [v] :
    0 ≤ (10439860591:ℝ) * log 2 - 6586818670 * log 3)
  norm_num at g bound
  exfalso
  linarith only [v,gv,g,bound]

theorem single (seven : Seven) (ten : Cover) (hy : y%2=1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : 98 ≤ runs p y) (hn : runs p y ≤ 106)
      (Z : Envelope y 74 (shift74 36))
    (E : Envelope y 46 (NineRise.D 36)) (F : Envelope y 49 (A 36))
    (ep : p = 10439860591) (ek : oddCount p y = 6586818670) : False := by
  have Z64 : Envelope y 64 (shift74 36) := fun i j h => Z i j (h.trans (by decide))
  have z := landed (s:=37) (t:=14) hy hp hc he hn ep le_rfl Z64 (by omega)
    (by rw [ek]; decide +kernel)
  have a := landed (s:=37) (t:=11) hy hp hc he hn ep (by decide : 49 ≤ 64)
    (cheaperEnv F (by decide) Z) (by omega) (by rw [ek]; decide +kernel)
  have d := landed (s:=37) (t:=7) hy hp hc he hn ep (by decide : 46 ≤ 64)
    (cheaperEnv E (by decide) Z) (by omega) (by rw [ek]; decide +kernel)
  have j := clear (r:=4) seven ten hy hu hp hc he hm hn Z d (.inr ⟨rfl,rfl,ep,ek⟩)
  have g := singleGap hy hu hp hc he hm (by omega) j d a z
  rw [ek,ep] at g
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  unfold gap at g
  norm_num at g
  linarith only [hl,hh,g]
theorem large (seven : Seven) (ten : Cover) {y p : ℕ} (hy : y%2=1)
    (hu : Unreachable (2^38-1) y) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hm : 98 ≤ runs p y) (hn : runs p y ≤ 106)
      (Z : Envelope y 74 (shift74 36))
    (E : Envelope y 46 (NineRise.D 36)) (F : Envelope y 49 (A 36))
    (W : Envelope y 122 (shiftCost 36)) (big : 72057431991 ≤ oddCount p y) :
    870121826425948596728844073 ≤ oddCount p y := by
  have hN : 1024 ≤ 2^38 := by decide
  have d := direct (s:=37) (t:=3) hy hp hc he hn E (by omega)
    (lt_of_lt_of_le (by decide +kernel) big)
  have a := direct (s:=37) (t:=7) hy hp hc he hn F (by omega)
    (lt_of_lt_of_le (by decide +kernel) big)
  have z := direct (s:=37) (t:=15) hy hp hc he hn Z (by omega)
    (lt_of_lt_of_le (by decide +kernel) big)
  have j := clear (r:=0) seven ten hy hu hp hc he hm hn Z d (.inl ⟨rfl,rfl,big⟩)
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
  have k15 : 11571718688839 ≤ oddCount p y := by
    have mid := tier_gap (d:=106) (b:=105) hy hp hc he (by omega : 16 ≤ 2^38) hu
      (Nat.two_pow_pos 49) (Nat.two_pow_pos 74) (by omega) hn k1
      (cap Z (by decide +kernel)) (cap F (by decide +kernel))
    have hodd := one_le_oddCount hp hy
    have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
    have hg := Real.log_lt_log (by positivity) hpow
    rw [Real.log_pow, Real.log_pow] at hg
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=8573543875303) (B:=5409303924479)
      (C:=9767196315401) (D:=6162414764360)
      (by decide +kernel) hodd (compare_lower u2 l3 (by decide +kernel))
      (sub_pos.mpr hg) ?_
    rw [show arcCharge (106-106) = 0 by decide +kernel] at mid
    norm_num at mid ⊢
    linarith only [mid,hl,hh]
  have k2 := sharpen hy hp hc he hN hu hn k15 Z
    (106) 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    (by decide +kernel) (by decide +kernel)
  exact sharpen hy hp hc he hN hu hn k2 W
    (106) 550543198726409845420360681 347354084702895683704606156
    828567267217721441067369971 522767741723052913024237917
    (by decide +kernel) (by decide +kernel)

theorem reduce107 (seven : Seven) (ten : Cover)
    (entry : ∀ y, y%2=1 → Unreachable (2^38-1) y → Envelope y 122 (shiftCost 36))
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 107 ≤ runs p x := by
  refine Suffix.finish (n:=106) 7 90 870121826425948596728844073
    (by decide : 1024 ≤ 2^38) (by decide +kernel)
    hx hp hc reach_38 hnt ?_
  intro y q hy hq he hpred hu hn _
  have hN : 1024 ≤ 2^38 := by decide
  have hm := runs_ge_98_at_38 hu.1 hq he (fun i eq => by have := hu.floor i; omega)
  have W := entry y hy hu
  have Z : Envelope y 74 (shift74 36) := (Bands.prepend hy hN hu Five74Cert.five74 W).1
  have E : Envelope y 46 (NineRise.D 36) := (prices seven ten hy hu Z).1
  have F : Envelope y 49 (A 36) := prefix49 hy hN hu Z
  rcases splitCases hy hu hq he hpred hm hn E with big | ⟨ep,ek⟩
  · exact large seven ten hy hu hq he hpred hm hn Z E F W big
  · exact (single seven ten hy hu hq he hpred hm hn Z E F ep ek).elim


theorem runs_ge_107_of_cover (ten : Cover) {x p : ℕ} (hx : 0 < x)
    (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 107 ≤ runs p x :=
  reduce107 (NineRise.seven_of_cover (NineRise.sevenChecked NineCert.test7_proved)) ten
    (fun _ hy hu => NextRise.entry36 Five202.complete202 Five329.complete329 hy
      (by decide : 1024 ≤ 2^38) hu) hx hp hc hnt

#print axioms runs_ge_107_of_cover
end TenRise
