import Rows32
import LastGap

/-! Combining a 77-bit threshold with the 134-bit threshold lets the
last twelve starts outside the higher tier cost at most 12/64 in
units of the 71-bit floor. Both tiers have the same endpoint. -/
namespace Suffix
open Cycles Terras Real Finset
set_option maxHeartbeats 30000000
set_option maxRecDepth 10000
set_option exponentiation.threshold 12000

def Pass77 (n : ℕ) (g v : ℕ → ℕ) : Prop :=
  testCap n (n-9) (397560349370386783+4242721909926539673) g = true ∧
  testCap n n (77692117359936589403+127940101513462006853) g = true ∧
  testCap n (n-12) (77692117359936589403+127940101513462006853) v = true ∧
  testCap n n 7941964418702608664581 v = true

theorem finish77 {x p n : ℕ} (hx : 0 < x) (hp : 0 < p) (hcyc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) (lo : 100 ≤ n) (hi : n ≤ 137)
    (build : ∀ y : ℕ, y%2=1 → Unreachable (2^71-1) y →
      ∃ g v, Envelope y 77 g ∧ Envelope y 134 v ∧ Pass77 n g v) :
    n+1 ≤ runs p x := by
  have hN : 1024 ≤ 2^71 := by decide +kernel
  by_contra! h
  obtain ⟨a, ha⟩ := exists_least hp hcyc
  let y := T^[a] x
  have hc : T^[p] y = y := by
    unfold y
    rw [iter_add, add_comm, ← iter_add, hcyc]
  have hmin : ∀ i, y ≤ T^[i] y := by
    intro i
    unfold y
    rw [iter_add]
    exact ha (a+i)
  have hy0 : 0 < y := iterate_pos hx a
  have hy := least_odd hy0 hmin
  have he := least_pred_even hp hc hmin
  have hu : Unreachable (2^71-1) y := (unreachable_of_reaches_one hx hreach hnt).shift a
  have hn : runs p y ≤ n := by
    unfold y
    rw [runs_rotate hcyc a]
    omega
  have k0 := one_le_oddCount hp hy
  have hq := hp
  let q := p
  have more := rows32
  have hr := hn.trans hi
  obtain ⟨g,v,G,V,cg,cg',ct,cv⟩ := build y hy hu
  have k1 := sharpen hy hp hc he hN hu hr k0 G
    0 630118245525664765 397560349370386783 6724555128221608268 4242721909926539673
    rfl (by decide +kernel)
  have k2 := sharpen hy hp hc he hN hu hn k1 G
    (n-9) 123139092617126647266 77692117359936589403 202780263237295321099 127940101513462006853
    cg (by
      rw [show n-(n-9)=9 by omega]
      refine ⟨by decide +kernel,by decide +kernel,by decide +kernel,by decide +kernel,?_⟩
      exact lt_of_le_of_lt (Nat.mul_le_mul_right _ (Nat.add_le_add_right
        (Nat.mul_le_mul_right _ (show n-9 ≤ 128 by omega)) _)) (by decide +kernel))
  have hm : 0 < runs q y := by
    have e := pos_runs hy hq hc he
    by_contra! h0
    rw [show runs q y = 0 by omega,pos_zero] at e
    omega
  have hgap := tier_gap (d:=n) (b:=n-12) hy hq hc he (by omega : 16 ≤ 2^71) hu
    (Nat.two_pow_pos 77) (Nat.two_pow_pos 134) hm hn k2
    (cap V ct) (cap G cg')
  have hpow : (3:ℝ)^oddCount q y < 2^q := by exact_mod_cast three_pow_lt hc k0
  have hg := Real.log_lt_log (by positivity) hpow
  rw [Real.log_pow,Real.log_pow] at hg
  have k3 : 7941964418702608664581 ≤ oddCount q y := by
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=325919355854421968365) (B:=205632218873398596256)
      (C:=12261796429850908150604) (D:=7736332199829210068325) (by decide +kernel)
      k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    rw [Nat.sub_self,show arcCharge 0 = 0 by decide +kernel] at hgap
    rw [show n-(n-12)=12 by omega] at hgap
    have nb : (↑(n-12:ℕ) : ℝ) ≤ 125 := by exact_mod_cast (show n-12 ≤ 125 by omega)
    norm_num at hgap ⊢
    obtain ⟨hl,_,_,hh⟩ := log_two_three_55
    linarith only [hgap,hl,hh,nb]
  have k4 : 2961192793318160248825795741 ≤ oddCount p y := by
    obtain ⟨_,u2,l3,_⟩ := log_brackets
    refine determinant_step (A:=3864812267597295609689840565) (B:=2438425051595107335801557824)
      (C:=828567267217721441067369971) (D:=522767741723052913024237917)
      (by decide +kernel) k0 (compare_lower u2 l3 (by decide +kernel)) (sub_pos.mpr hg) ?_
    have last := sharp_gap hy hp hc he (by omega : 16 ≤ 2^71) hu
      (Nat.two_pow_pos 134) hm hn k3 (cap V cv)
    rw [Nat.sub_self,show arcCharge 0 = 0 by decide +kernel] at last
    have nb : (n : ℝ) ≤ 137 := by exact_mod_cast hi
    have hg' := lastGap
    norm_num at last hg' ⊢
    linarith only [last,hg',nb]
  -- The coarse height bound starts one row too late. One trip around
  -- the cycle first reduces the odd count, then the least-start bound.
  have h2m : 2 * runs p y ≤ y := by
    have := hu.floor 0
    simp only [Function.iterate_zero_apply] at this
    omega
  have ht : oddCount p y < 2^105 := by
    exact oddCount_lt (a:=8) (b:=106) measureHyp hy0 hp hc hmin rfl h2m
      (by omega) (by decide +kernel) (cert_of_le hr hm (by decide +kernel))
  have height {b e : ℕ} (h : oddCount p y < 2^b)
      (he : 2^173*137*(2^b)^58 < 2^e) : start y 0 < 2^e := by
    rw [start_zero]
    have hleast := least_lt measureHyp hy0 hp hc hmin h2m
    have hh := Nat.mul_le_mul (Nat.mul_le_mul_left (2^173) hr)
      (Nat.pow_le_pow_left h.le 58)
    exact (hleast.trans_le hh).trans he
  have r3 := restart (restart (restart more))
  have r10 := restart (restart (restart (restart (restart (restart (restart r3))))))
  have hcycle := CycleBudget.cycle_le hy hp hc he hr 0
  have ht' : oddCount p y < 2^93 := by
    refine lt_of_le_of_lt (hcycle.trans
      (pair_tail hy hN hu (restart r10) 0 137 (height (e:=9322) ht (by decide +kernel)))) ?_
    decide +kernel
  have low : oddCount p y < 2961192793318160248825795741 := by
    refine lt_of_le_of_lt (hcycle.trans
      (pair_tail hy hN hu r10 0 137 (height (e:=5847) ht' (by decide +kernel)))) ?_
    decide +kernel
  exact (not_lt_of_ge k4) low

#print axioms finish77
end Suffix
