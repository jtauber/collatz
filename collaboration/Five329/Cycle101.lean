import Five202.Complete
import Five329.Complete
import NextRise

/-!
# Standalone Lean 4 Kernel Proof of `101` Unconditional / `144` Conditional Cycle Runs

Combines our kernel-verified `Five202.complete202 : NextRise.complete202` and
`Five329.complete329 : NextRise.complete329` with `NextRise.entry36` (which splices
`Five122.cap5_122`, the 202-bit and 329-bit five-run classifications with 4 + 6 verified
escaping exceptions, the existing 532/852 four-run caps, `middle34`, and `stage29` to
produce `Envelope y 122 (shiftCost 36)`) to upgrade `100 / 143` to **`101` unconditional**
and **`144` conditional (below `2^71`)** cycle runs without modifying any frozen file.
-/

namespace Five329

open Cycles Terras Real Suffix Finset RunBridge Trade ShapeStep

set_option maxHeartbeats 60000000
set_option maxRecDepth 20000
set_option exponentiation.threshold 40000

-- ===== 1. Standalone finish38 / finishEndpoints at n = 100 (101 unconditional) =====

private theorem finishFlexible100 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1)
    (build : ∀ y : ℕ, y%2=1 → Unreachable (2^38-1) y →
      ∃ f g, Envelope y 48 f ∧ Envelope y 77 g ∧ BaseTests 100 f g ∧
        (T^[p] y = y → T^[p-1] y % 2 = 0 → (∀ i, T^[i] y ≠ 1) →
          runs p y ≤ 100 → p = 10439860591 → oddCount p y = 6586818670 → False)) :
    101 ≤ runs p x := by
  by_contra! h
  obtain ⟨a, ha⟩ := exists_least hp hcyc
  let y := T^[a] x
  have hc : T^[p] y = y := by
    unfold y; rw [iter_add, add_comm, ← iter_add, hcyc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i; unfold y; rw [iter_add]; exact ha (a+i)
  have hu : Unreachable (2^38-1) y := (unreachable_of_reaches_one hx reach_38 hnt).shift a
  have hy0 : 0 < y := hu.1
  have hy := least_odd hy0 hmin
  have he := least_pred_even hp hc hmin
  have hn : runs p y ≤ 100 := by
    unfold y; rw [runs_rotate hcyc a]; omega
  have hm := one_le_runs hy0 hp hc hmin
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨f,g,F,G,⟨cf,cg,cf',cg',ct⟩,first⟩ := build y hy hu
  have table := extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)
  have hodd := one_le_oddCount hp hy
  have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc hodd
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow, Real.log_pow] at hg
  obtain ⟨hl,hu2,hl3,hh⟩ := log_two_three_55
  have k0 := advance hy hp hc he hN hu hn hodd table
    0 272500658 171928773 357638239 225644606
    (by decide +kernel) (by decide +kernel)
  have h0 := sharp_gap (d:=60) hy hp hc he (by omega : 16 ≤ 2^38) hu
    (Nat.two_pow_pos 49) hm hn k0 (cap_of_table hy hN hu table (by decide +kernel))
  have shapes : 72057431991 ≤ oddCount p y ∨
      ∃ r : ℕ, 1 ≤ r ∧ r < 9 ∧ p = r*10439860591 ∧ oddCount p y = r*6586818670 := by
    refine jump_or_multiple (A:=10439860591) (B:=6586818670)
      (C:=103768467013) (D:=65470613321) (R:=9)
      (by decide +kernel) (by decide +kernel) hodd ?_ (sub_pos.mpr hg) ?_
    · unfold gap; push_cast; linarith only [hu2,hl3]
    rw [show arcCharge (100-60) = 7858 by decide +kernel] at h0
    unfold gap; norm_num at h0 ⊢; linarith only [hl,hh,h0]
  rcases shapes with hk | ⟨r,h1,h7,ep,ek⟩
  · have hgap := tier_gap (d:=98) (b:=84) hy hp hc he (by omega : 16 ≤ 2^38) hu
      (Nat.two_pow_pos 48) (Nat.two_pow_pos 77) hm hn hk (cap G cg) (cap F cf)
    have k1 : 137528045312 ≤ oddCount p y := by
      obtain ⟨_,u2,l3,_⟩ := log_brackets
      refine determinant_step (A:=114208327604) (B:=72057431991) (C:=103768467013)
        (D:=65470613321) (by decide +kernel) hodd (compare_lower u2 l3 (by decide +kernel))
        (sub_pos.mpr hg) ?_
      rw [show (98:ℕ)-84 = 14 by decide, show (100:ℕ)-98 = 2 by decide,
          show arcCharge 2 = 486 by decide +kernel] at hgap
      norm_num at hgap ⊢; linarith only [hgap,hl,hh]
    have k2 := sharpen hy hp hc he hN hu hn k1 F
      100 217976794617 137528045312 1193652440098 753110839881 cf' (by decide +kernel)
    have r1 := restart table
    have r2 := restart r1
    have k3 := sharpen hy hp hc he hN hu hn k2 G
      100 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673 cg'
      (by decide +kernel)
    have k4 := advance hy hp hc he hN hu hn k3 r2
      100 550543198726409845420360681 347354084702895683704606156 828567267217721441067369971 522767741723052913024237917
      (by decide +kernel) (by decide +kernel)
    have hyN : 2^38 ≤ y := by
      have := hu.floor 0; simp only [Function.iterate_zero_apply] at this; omega
    have top := oddCount_lt (K1:=870121826425948596728844073) (a:=7) (b:=90)
      measureHyp hy0 hp hc hmin rfl (by omega) (by omega) (by decide +kernel)
      (cert_of_le hn hm (by decide +kernel))
    omega
  · by_cases hr1 : r = 1
    · subst r; simp only [one_mul] at ep ek
      have ny : ∀ i, T^[i] y ≠ 1 := by intro i; unfold y; rw [iter_add]; exact hnt _
      exact first hc he ny hn ep ek
    have hk : 2*6586818670 ≤ oddCount p y := by omega
    have ha := sharp_gap (d:=92) hy hp hc he (by omega : 16 ≤ 2^38) hu
      (Nat.two_pow_pos 48) hm hn hk (cap F ct)
    rw [ek, ep, show (100:ℕ)-92 = 8 by decide, show arcCharge 8 = 1650 by decide +kernel] at ha
    have hr' : r = 2 ∨ r = 3 ∨ r = 4 ∨ r = 5 ∨ r = 6 ∨ r = 7 ∨ r = 8 := by omega
    rcases hr' with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num at ha <;>
      linarith only [hl,hh,ha]

private theorem finishEndpoints100 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1)
    (build : ∀ y, y%2=1 → Unreachable (2^38-1) y →
      ∃ z g, Envelope y 74 z ∧ Envelope y 77 g ∧ TwoTests 100 z g) :
    101 ≤ runs p x := by
  refine finishFlexible100 hx hp hcyc hnt ?_
  intro y hy hu
  obtain ⟨z,g,Z,G,base,first,second⟩ := build y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have F := prefix49 hy hN hu Z
  have L := addCap hy hN hu Quad43.upper (le_refl 43) (by decide) Z
  refine ⟨_,_,fun a j hs => F a j (hs.trans (by decide : (2:ℕ)^48 < 2^49)),G,base,?_⟩
  intro hc he _ hn ep ek
  have hd := endpoint_gap (d:=95) (r:=4) hy hp hc he (by omega : 16 ≤ 2^38)
    hu hn (by decide) (by decide) ep.le (by decide : 49 ≤ 64) (by decide : 43 ≤ 64)
    F L (by rw [ek]; exact first) (by rw [ek]; exact second)
  rw [ek, ep, show arcCharge 4 = 874 by decide +kernel] at hd
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  norm_num at hd
  linarith only [hd,hl,hh]

-- ===== 2. Standalone finishFive at n = 143 (144 conditional below 2^71) =====

private theorem finishFive143 {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1)
    (sum : ∑ i ∈ range 143, Bands.widePrice 143 (i+1) ≤ 138+4*2^42+2^45)
    (build : ∀ y, y%2=1 → Unreachable (2^71-1) y →
      ∃ z g w b c, Envelope y 74 z ∧ Envelope y 77 g ∧ Envelope y 122 w ∧
        Envelope y 9322 b ∧ Envelope y 5847 c ∧ Bands.WideProfileTest 143 z g w b c) :
    144 ≤ runs p x := by
  have hN : 1024 ≤ 2^71 := by decide +kernel
  by_contra! h
  obtain ⟨a, ha⟩ := exists_least hp hcyc
  let y := T^[a] x
  have hc : T^[p] y = y := by
    unfold y; rw [iter_add, add_comm, ← iter_add, hcyc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i; unfold y; rw [iter_add]; exact ha (a+i)
  have hy0 : 0 < y := iterate_pos hx a
  have hy := least_odd hy0 hmin
  have he := least_pred_even hp hc hmin
  have hu : Unreachable (2^71-1) y := (unreachable_of_reaches_one hx hreach hnt).shift a
  have hn : runs p y ≤ 143 := by
    unfold y; rw [runs_rotate hcyc a]; omega
  have k0 := one_le_oddCount hp hy
  obtain ⟨z,g,w,b,c,Z,G,W122,B,C,cg,cz,cg',cw,cw',cb,cc⟩ := build y hy hu
  have W : Envelope y 119 w := fun a j hs => W122 a j
    (hs.trans (Nat.pow_lt_pow_right (by decide) (by decide)))
  have k1 := sharpen hy hp hc he hN hu hn k0 G
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    rfl (by decide +kernel)
  have k2 := sharpen hy hp hc he hN hu hn k1 G
    134 123139092617126647266 77692117359936589403 202780263237295321099 127940101513462006853
    cg (by decide +kernel)
  have hm : 0 < runs p y := by
    have e := pos_runs hy hp hc he
    by_contra! h0
    rw [show runs p y = 0 by omega, pos_zero] at e
    omega
  have hgap := profile_gap hy hp hc he hm hn k2 (Nat.two_pow_pos 119) (Bands.widePrice 143) (by
    intro a j hj hd hs
    unfold Bands.widePrice at hs
    split at hs
    · rw [one_mul] at hs; exact cap W cw a j hj (by omega) hs
    split at hs
    · exact cap G cg' a j hj (by omega) (by omega)
    · exact cap Z cz a j hj hd (by omega))
  have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc k0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow, Real.log_pow] at hg
  have k3 : 7941964418702608664581 ≤ oddCount p y := by
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=325919355854421968365) (B:=205632218873398596256)
      (C:=12261796429850908150604) (D:=7736332199829210068325) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    have hgap := hgap.trans (div_le_div_of_nonneg_right
      (Nat.cast_le (α:=ℝ) |>.mpr sum) (by positivity))
    norm_num at hgap ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [hgap,hl,hh]
  have k4 : 5399617844913267584627353565 ≤ oddCount p y := by
    refine determinant_step (A:=3864812267597295609689840565) (B:=2438425051595107335801557824)
      (C:=4693379534815017050757210536) (D:=2961192793318160248825795741)
      (by decide +kernel) k0 (by push_cast; exact nextGap.2) (sub_pos.mpr hg) ?_
    have last := sharp_gap hy hp hc he (by omega : 16 ≤ 2^71) hu
      (Nat.two_pow_pos 122) hm hn k3 (cap W122 cw')
    rw [Nat.sub_self, show arcCharge 0 = 0 by decide +kernel] at last
    have hg' := nextGap.1
    norm_num at last hg' ⊢
    linarith only [last,hg']
  have h2m : 2 * runs p y ≤ y := by
    have := hu.floor 0; simp only [Function.iterate_zero_apply] at this; omega
  have ht : oddCount p y < 2^109 := by
    exact oddCount_lt (a:=8) (b:=110) measureHyp hy0 hp hc hmin rfl h2m
      (by omega) (by decide +kernel) (cert_of_le hn hm (by decide +kernel))
  have height {b e : ℕ} (h : oddCount p y < 2^b)
      (he : 2^173*143*(2^b)^58 < 2^e) : start y 0 < 2^e := by
    rw [start_zero]
    have hleast := least_lt measureHyp hy0 hp hc hmin h2m
    have hh := Nat.mul_le_mul (Nat.mul_le_mul_left (2^173) hn)
      (Nat.pow_le_pow_left h.le 58)
    exact (hleast.trans_le hh).trans he
  have hcycle := CycleBudget.cycle_le hy hp hc he hn 0
  have ht' : oddCount p y < 2^94 :=
    lt_of_le_of_lt (hcycle.trans (B 0 143 (height (e:=9322) ht (by decide +kernel)))) cb
  have low := lt_of_le_of_lt (hcycle.trans (C 0 143
    (height (e:=5847) ht' (by decide +kernel)))) cc
  exact (not_lt_of_ge k4) low

-- ===== 3. Kernel checks at r = 36 and main theorems (101 unconditional / 144 conditional) =====

/-- Prepend the existing 3-run `block6261` before `highRestart 29` at the 5847-bit floor. -/
def lowCost5847 (j : ℕ) : ℕ := 2961877 + tail (lastLimit-14) 29 (j-25)

private theorem twoTests100 : TwoTests 100 (shift74 36) (shift77 36) := by
  unfold TwoTests
  decide +kernel

private theorem wideTests143 :
    Bands.WideProfileTest 143 (shift74 36) (shift77 36) (shiftCost 36)
      (highCost 29) lowCost5847 := by
  unfold Bands.WideProfileTest
  decide +kernel

private theorem wideSum143 :
    ∑ i ∈ range 143, Bands.widePrice 143 (i+1) ≤ 138+4*2^42+2^45 := by
  rw [show (143 : ℕ) = 138 + 4 + 1 by rfl, sum_range_add, sum_range_add, sum_range_one]
  have s1 : ∑ i ∈ range 138, Bands.widePrice 143 (i + 1) = 138 := by
    trans (∑ _i ∈ range 138, (1 : ℕ))
    · refine Finset.sum_congr rfl fun i hi => ?_
      simp only [mem_range] at hi
      unfold Bands.widePrice
      rw [ite_eq_left (by omega)]
    · simp
  have s2 : ∑ i ∈ range 4, Bands.widePrice 143 (138 + i + 1) = 4 * 2^42 := by
    trans (∑ _i ∈ range 4, (2^42 : ℕ))
    · refine Finset.sum_congr rfl fun i hi => ?_
      simp only [mem_range] at hi
      unfold Bands.widePrice
      rw [ite_eq_right (by omega), ite_eq_left (by omega)]
    · simp
  have s3 : Bands.widePrice 143 (138 + 4 + 0 + 1) = 2^45 := by
    unfold Bands.widePrice; decide
  rw [s1, s2, s3]

/-- Every positive Collatz cycle avoiding 1 has at least 101 runs (unconditional). -/
theorem runs_ge_101_at_38 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) : 101 ≤ runs p x := by
  refine finishEndpoints100 hx hp hc hnt ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have W := NextRise.entry36 Five202.complete202 complete329 hy hN hu
  obtain ⟨Z,G⟩ := Bands.prepend hy hN hu Five74Cert.five74 W
  exact ⟨_,_,Z,G,twoTests100⟩

/-- Conditional on reachability below 2^71, every positive Collatz cycle avoiding 1
has at least 144 runs. -/
theorem runs_ge_144_at_71 {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 144 ≤ runs p x := by
  have late : Plan 532742806 29 (lastLimit-14) :=
    complete stage29 le_rfl (by decide +kernel)
  refine finishFive143 hx hp hc hreach hnt wideSum143 ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  have W := NextRise.entry36 Five202.complete202 complete329 hy hN hu
  obtain ⟨Z,G⟩ := Bands.prepend hy hN hu Five74Cert.five74 W
  have Q := highRestart late le_rfl hy hN hu
  have H : Envelope y 9322 (highCost 29) := fun a j hs => Q a j
    (height_of_lt (hs.trans (Nat.pow_lt_pow_right (by decide) (by decide))))
  have E6261 := prunePrefix (e:=1915674) hy hN hu Bands.block6261 (by decide) (by decide) Q
  have L : Envelope y 5847 lowCost5847 := by
    intro a j hs
    have hh : Height (start y a) 1915674 :=
      height_of_lt (h := 1915674) (hs.trans (Nat.pow_lt_pow_right (by decide) (by decide)))
    have hb := E6261 a j hh
    simp only [highCost, lowCost5847, ← Nat.add_assoc, Nat.sub_sub] at hb ⊢
    exact hb
  exact ⟨_,_,_,_,_,Z,G,W,H,L,wideTests143⟩

#check runs_ge_101_at_38
#check runs_ge_144_at_71
#print axioms runs_ge_101_at_38
#print axioms runs_ge_144_at_71

end Five329
