import Descent
import Pinned

namespace Descent
open Cycles Terras Real Finset Suffix TripleCheck
set_option maxHeartbeats 10000000
set_option maxRecDepth 10000

/-- An even stretch cannot contain the same odd member a period later. -/
theorem landing {p y j : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y) :
    ∃ l < p, 3^klen y j ∣ 2^l * start y (j+1) + 1 := by
  have ho := start_odd hy j
  obtain ⟨k,l,hk,hl,hodd,hev,_,hb⟩ := block_spec ho
  have hkl : klen y j = k := by
    unfold klen
    rw [hb, (even_run hev).2, oddCount_of_odd hodd]
  refine ⟨l,?_,?_⟩
  · by_contra! h
    have e := hev (p-1) (by omega)
    rw [show k+(p-1)=k-1+p by omega] at e
    have hper : T^[p] (start y j) = start y j := by
      unfold start
      rw [iter_add,add_comm,← iter_add,hc]
    rw [show k-1+p=p+(k-1) by omega, ← iter_add,hper] at e
    have := hodd (k-1) (by omega)
    omega
  · obtain ⟨r, hr⟩ := two_pow_dvd_of_odd_run hodd
    have eq := block_exact ho
    change 2^blockLen (start y j)*_ + 2^klen y j = 3^klen y j*(start y j+1) at eq
    rw [hkl,hr] at eq
    rw [hkl,start_succ]
    refine ⟨r, Nat.eq_of_mul_eq_mul_left (Nat.two_pow_pos k) ?_⟩
    rw [mul_add,mul_one,← mul_assoc,← pow_add,← hb,eq]
    ring

/-- At exactly 67 runs the 63rd run from the final pinned start must
contain more than 1.86 billion odd steps and land below 2^45. -/
theorem forced {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hnt : ∀ i, T^[i] y ≠ 1) (hn : runs p y = 67) :
    p = 10439860591 ∧ ∃ j, 1866307560 ≤ klen y j ∧ start y (j+1) < 2^45 := by
  obtain ⟨_,ep,ek,a,_,⟨i,hi,hi'⟩,⟨j,hj,hj'⟩⟩ := pinned hy hp hc he hnt (by omega)
  rw [show i=0 by omega,add_zero] at hi'
  rw [show j=0 by omega,add_zero] at hj'
  have hu := unreachable_of_reaches_one (by omega : 0 < y) reach_38 hnt
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows rows38 (v:=[(1226406,8)]) (joinRow more38_1 rfl)
  have tail := pair_tail hy hN hu (restart (restart table))
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) tail
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  have sp (i : ℕ) : start y (i+67) = start y i := by
    simpa only [hn] using start_period hy hp hc he i
  have kp (i : ℕ) : klen y (i+67) = klen y i := by simp only [klen,sp]
  let b := a+66
  have ht : start y (b+62+1) < 2^45 := by
    rw [show b+62+1=a+62+67 by unfold b; omega,sp]
    exact hi'
  refine ⟨ep,b+62,?_,ht⟩
  let S := fun u v => ∑ i ∈ range v, klen y (u+i)
  have hs : S b 67 = 6586818670 := by
    have e := sum_range_add (klen y) b 67
    rw [add_comm b 67,sum_range_add] at e
    simp only [show ∀ i, klen y (67+i) = klen y i from fun i => by rw [add_comm,kp]] at e
    have h := sum_klen hy hp hc he
    rw [hn,ek] at h
    unfold S
    omega
  have h62 : S b 62 ≤ 4720510961 :=
    (env b 62 (lt_trans hj' (by decide))).trans (by decide +kernel)
  have h4 : S (b+62+1) 4 ≤ 149 :=
    (env _ 4 (lt_trans ht (by decide))).trans (by decide +kernel)
  have split (u v w : ℕ) : S u (v+w) = S u v + S (u+v) w := by
    unfold S
    rw [sum_range_add]
    simp only [← Nat.add_assoc]
  have h1 : S (b+62) 1 = klen y (b+62) := by simp [S]
  rw [show 67=62+(1+4) by rfl,split,split,h1] at hs
  omega

#print axioms forced
end Descent
