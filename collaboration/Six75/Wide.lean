import Six75.Six

/-! A 71-bit companion. This uses the existing stage29 continuation.
The determinant after the 122-bit gate takes one additional mediant. -/
namespace Six75
open Cycles Terras Real Suffix Finset RunBridge Trade ShapeStep
set_option maxHeartbeats 60000000
set_option maxRecDepth 20000
set_option exponentiation.threshold 40000

def tariff (j : ℕ) : ℕ := if j ≤ 138 then 1 else if j ≤ 142 then 2^45 else 2^47

private theorem totalFee : ∑ i ∈ range 144, tariff (i+1) = 138+4*2^45+2*2^47 := by
  rw [show (144 : ℕ) = 138 + 4 + 2 by rfl, sum_range_add, sum_range_add]
  have first : ∑ i ∈ range 138, tariff (i+1) = 138 := by
    calc
      _ = ∑ _ ∈ range 138, (1:ℕ) := by
        refine sum_congr rfl ?_
        intro i hi
        rw [mem_range] at hi
        unfold tariff
        rw [ite_eq_left (by omega)]
      _ = _ := by simp
  rw [first]
  simp only [sum_range_succ, sum_range_zero]
  decide +kernel

private theorem laterGap :
    (140 : ℝ) / 2^119 <
      8558191802412312660447051101 * log 2 - 5399617844913267584627353565 * log 3 ∧
      4693379534815017050757210536 * log 2 < 2961192793318160248825795741 * log 3 := by
  obtain ⟨u1,u2⟩ := log_one_sub_near (x := 1/9) (by norm_num) (by norm_num) 62
  obtain ⟨v1,v2⟩ := log_one_sub_near (x := 1/4) (by norm_num) (by norm_num) 99
  rw [show (1:ℝ)-1/9 = 8/9 by norm_num, log_eight_ninths] at u1 u2
  rw [show (1:ℝ)-1/4 = 3/4 by norm_num, log_three_quarters] at v1 v2
  simp only [sum_range_succ, sum_range_zero] at u1 u2 v1 v2
  norm_num at u1 u2 v1 v2
  constructor <;> linarith

theorem runs_ge_145_of_cover (six : SixCover) {x p : ℕ} (hx : 0 < x) (hp : 0 < p)
    (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 145 ≤ runs p x := by
  have late : Plan 532742806 29 (lastLimit-14) :=
    complete stage29 le_rfl (by decide +kernel)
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
  have hn : runs p y ≤ 144 := by
    unfold y; rw [runs_rotate hcyc a]; omega
  have k0 := one_le_oddCount hp hy
  have W := NextRise.entry36 Five202.complete202 Five329.complete329 hy hN hu
  obtain ⟨_,G⟩ := Bands.prepend hy hN hu Five74Cert.five74 W
  have Q := highRestart late le_rfl hy hN hu
  have H : Envelope y 9322 (highCost 29) := fun a j hs => Q a j
    (height_of_lt (hs.trans (Nat.pow_lt_pow_right (by decide) (by decide))))
  have E6261 := prunePrefix (e:=1915674) hy hN hu Bands.block6261 (by decide) (by decide) Q
  have L : Envelope y 5847 Five329.lowCost5847 := by
    intro a j hs
    have hh : Height (start y a) 1915674 :=
      height_of_lt (h := 1915674) (hs.trans (Nat.pow_lt_pow_right (by decide) (by decide)))
    have hb := E6261 a j hh
    simp only [highCost, Five329.lowCost5847, ← Nat.add_assoc, Nat.sub_sub] at hb ⊢
    exact hb
  have S := sixEnvelope six hy hu W
  have k1 := sharpen hy hp hc he hN hu hn k0 G
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    rfl (by decide +kernel)
  have hm : 0 < runs p y := by
    have e := pos_runs hy hp hc he
    by_contra! h0
    rw [show runs p y = 0 by omega, pos_zero] at e
    omega
  have hpow : (3:ℝ)^oddCount p y < 2^p := by exact_mod_cast three_pow_lt hc k0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow, Real.log_pow] at hg
  have k2 : 205632218873398596256 ≤ oddCount p y := by
    have hgap := tier_gap (d:=134) (b:=130) hy hp hc he (by omega : 16 ≤ 2^71) hu
      (Nat.two_pow_pos 77) (Nat.two_pow_pos 122) hm hn k1
      (cap W (by decide +kernel)) (cap G (by decide +kernel))
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=123139092617126647266) (B:=77692117359936589403)
      (C:=202780263237295321099) (D:=127940101513462006853) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    rw [show arcCharge (144-134) = 2038 by decide +kernel] at hgap
    norm_num at hgap ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [hgap,hl,hh]
  have cw : testCap 144 138 205632218873398596256 (shiftCost 36) = true := by decide +kernel
  have cg : testCap 144 142 205632218873398596256 (shift77 36) = true := by decide +kernel
  have cs : testCap 144 144 205632218873398596256 sixPrice = true := by decide +kernel
  have hgap := profile_gap hy hp hc he hm hn k2 (Nat.two_pow_pos 122) tariff (by
    intro a j hj hd hs
    unfold tariff at hs
    split at hs
    · rw [one_mul] at hs; exact cap W cw a j hj (by omega) hs
    split at hs
    · exact cap G cg a j hj (by omega) (by omega)
    · exact cap S cs a j hj hd (by omega))
  rw [totalFee] at hgap
  have k3 : 7941964418702608664581 ≤ oddCount p y := by
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=325919355854421968365) (B:=205632218873398596256)
      (C:=12261796429850908150604) (D:=7736332199829210068325) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    norm_num at hgap ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [hgap,hl,hh]
  have k4 : 8360810638231427833453149306 ≤ oddCount p y := by
    refine determinant_step (A:=8558191802412312660447051101) (B:=5399617844913267584627353565)
      (C:=4693379534815017050757210536) (D:=2961192793318160248825795741)
      (by decide +kernel) k0 (by push_cast; exact laterGap.2) (sub_pos.mpr hg) ?_
    have last := sharp_gap (d:=144) hy hp hc he (by omega : 16 ≤ 2^71) hu
      (Nat.two_pow_pos 122) hm hn k3 (cap W (by decide +kernel))
    rw [Nat.sub_self, show arcCharge 0 = 0 by decide +kernel] at last
    have hg' := laterGap.1
    norm_num at last hg' ⊢
    linarith only [last,hg']
  have h2m : 2 * runs p y ≤ y := by
    have := hu.floor 0; simp only [Function.iterate_zero_apply] at this; omega
  have ht : oddCount p y < 2^110 := by
    exact oddCount_lt (a:=8) (b:=111) measureHyp hy0 hp hc hmin rfl h2m
      (by omega) (by decide +kernel) (cert_of_le hn hm (by decide +kernel))
  have height {b e : ℕ} (h : oddCount p y < 2^b)
      (he : 2^173*144*(2^b)^58 < 2^e) : start y 0 < 2^e := by
    rw [start_zero]
    have hleast := least_lt measureHyp hy0 hp hc hmin h2m
    have hh := Nat.mul_le_mul (Nat.mul_le_mul_left (2^173) hn)
      (Nat.pow_le_pow_left h.le 58)
    exact (hleast.trans_le hh).trans he
  have hcycle := CycleBudget.cycle_le hy hp hc he hn 0
  have ht' : oddCount p y < 2^95 :=
    lt_of_le_of_lt (hcycle.trans (H 0 144 (height (e:=9322) ht (by decide +kernel)))) (by decide +kernel)
  have low := lt_of_le_of_lt (hcycle.trans (L 0 144
    (height (e:=5847) ht' (by decide +kernel)))) (by decide +kernel : Five329.lowCost5847 144 < 8360810638231427833453149306)
  exact (not_lt_of_ge k4) low

#print axioms runs_ge_145_of_cover
end Six75
