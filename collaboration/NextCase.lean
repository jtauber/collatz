import Deep
import BitLanding

/-!
For the first surviving run count, locate two adjacent runs with a
very long first odd string, a short second odd string, and a small landing.
-/
namespace Suffix
open Cycles Terras Real Finset TripleCheck
set_option maxHeartbeats 15000000
set_option maxRecDepth 10000

theorem next_case {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hnt : ∀ i, T^[i] y ≠ 1) (hn : runs p y = 76) :
    p = 10439860591 ∧ oddCount p y = 6586818670 ∧
    ∃ j, 258856747 ≤ klen y j ∧ klen y (j+1) < 51 ∧
      2^64 ≤ start y (j+1) ∧ start y (j+2) < 2^45 := by
  have hy0 : 0 < y := by omega
  obtain ⟨ep,ek⟩ := one_shape_76 hy0 hp hc hnt hn.le
  have hu := unreachable_of_reaches_one hy0 reach_38 hnt
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have tail := pair_tail hy hN hu (restart (restart (restart deepRows)))
  have third := prepend hy hN hu (B:=131) (P:=152) (fun hs => upper131 hy hs)
    (by decide +kernel) tail
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) third
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  have sp (i : ℕ) : start y (i+76) = start y i := by
    simpa only [hn] using start_period hy hp hc he i
  have kp (i : ℕ) : klen y (i+76) = klen y i := by simp only [klen,sp]
  have gp (i : ℕ) : gterm y (i+76) = gterm y i := by simp only [gterm,klen,sp]
  have obtain_high {f : ℕ → ℕ} (ef : Envelope y 48 f)
      (test : 2644 + f 70 + (2644 + f 37) < 6586818670) :
      ∃ a : ℕ, ∀ i < 71, 2^48 ≤ start y (a+i) := by
    have shifted (a j : ℕ) (hs : start y (a+1) < 2^48) :
        ∑ i ∈ range j, klen y (a+i) ≤ 2644+f (j-1) := by
      cases j with
      | zero => simp
      | succ j =>
        have first := Descent.short_landing hy hp hc ep.le (lt_trans hs (by decide))
        have rest := ef (a+1) j hs
        rw [Nat.add_comm j 1,sum_range_add,sum_range_one,Nat.add_zero,Nat.add_sub_cancel_left]
        simp only [← Nat.add_assoc]
        exact Nat.add_le_add (by omega) rest
    have hsum := sum_klen hy hp hc he
    rw [hn,ek] at hsum
    obtain ⟨b,hb⟩ := high_arc (s:=fun a => start y (a+1)) (d:=71) (n:=76)
      (f:=fun j => 2644+f (j-1)) le_rfl (by decide) kp shifted (by rw [hsum]; exact test)
    refine ⟨b+1, fun i hi => ?_⟩
    rw [show b+1+i=b+i+1 by omega]
    exact hb i hi
  obtain ⟨a,hs⟩ := obtain_high env (by decide +kernel)
  let G := fun b v => ∑ i ∈ range v, gterm y (b+i)
  have gs (b u v : ℕ) : G b (u+v) = G b u + G (b+u) v := by
    unfold G
    rw [sum_range_add]
    simp only [← Nat.add_assoc]
  have high : G a 71 ≤ (71:ℝ)/2^48 := by
    calc
      _ ≤ ∑ _i ∈ range 71, 1/((2:ℝ)^48) := sum_le_sum fun i hi =>
        (gterm_le_inv hy _).trans (one_div_le_one_div_of_le (by positivity)
          (by exact_mod_cast hs i (mem_range.mp hi)))
      _ = _ := by rw [sum_const,card_range,nsmul_eq_mul]; norm_num
  have one (b : ℕ) (h : 2^45 ≤ start y b) : G b 1 ≤ (1:ℝ)/2^45 := by
    simp only [G,sum_range_one,Nat.add_zero]
    exact (gterm_le_inv hy b).trans (one_div_le_one_div_of_le (by positivity)
      (by exact_mod_cast h))
  have four (b : ℕ) : G b 4 ≤ (874:ℝ)/(324*2^38) := by
    have t := arcCharge_le hy (by omega : 16 ≤ 2^38) hu b 4
    rw [show arcCharge 4 = 874 by decide +kernel] at t
    norm_num [G] at t ⊢
    exact t
  have hg := lam_le_sum_g hy hp hc he
  rw [hn,← sum_shift_period gp a,ek,ep] at hg
  change _ ≤ G a 76 at hg
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  have hi : start y (a+71) < 2^45 := by
    by_contra! h
    rw [show 76=71+(1+4) by rfl,gs,gs] at hg
    norm_num at hg
    linarith only [hg,hl,hh,high,one (a+71) h,four (a+71+1)]
  have hj : start y (a+75) < 2^45 := by
    by_contra! h
    rw [show 76=71+(4+1) by rfl,gs,gs,show a+71+4=a+75 by omega] at hg
    norm_num at hg
    linarith only [hg,hl,hh,high,four (a+71),one (a+75) h]
  let b := a+75
  have ht : start y (b+70+2) < 2^45 := by
    rw [show b+70+2=a+71+76 by unfold b; omega,sp]
    exact hi
  have hk := BitLanding.landing51 (j:=b+70+1) hy hp hc ep.le ht
  let S := fun u v => ∑ i ∈ range v, klen y (u+i)
  have total : S b 76 = 6586818670 := by
    have e := sum_range_add (klen y) b 76
    rw [add_comm b 76,sum_range_add] at e
    simp only [show ∀ i, klen y (76+i) = klen y i from fun i => by rw [add_comm,kp]] at e
    have h := sum_klen hy hp hc he
    rw [hn,ek] at h
    unfold S
    omega
  have h70 : S b 70 ≤ 6327961572 :=
    (env b 70 (lt_trans hj (by decide))).trans (by decide +kernel)
  have h4 : S (b+70+2) 4 ≤ 301 :=
    (env _ 4 (lt_trans ht (by decide))).trans (by decide +kernel)
  have split (u v w : ℕ) : S u (v+w) = S u v + S (u+v) w := by
    unfold S
    rw [sum_range_add]
    simp only [← Nat.add_assoc]
  have h2 : S (b+70) 2 = klen y (b+70)+klen y (b+70+1) := by
    simp [S,sum_range_succ]
  rw [show 76=70+(2+4) by rfl,split,split,h2] at total
  have big : 258856747 ≤ klen y (b+70) := by omega
  refine ⟨ep,ek,b+70,big,hk,?_,ht⟩
  by_contra! h
  have := Descent.short_landing hy hp hc ep.le h
  omega

#print axioms next_case
end Suffix
