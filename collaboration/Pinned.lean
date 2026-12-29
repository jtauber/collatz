import Tiered

/-!
Quantitative restrictions on the one remaining shape through 69 runs.

Rotate to an odd start after an even step. A stretch of 62 starts is
at least 2^48 throughout. Put w = m-62, so 5 ≤ w ≤ 7. Both the first
and last w-4 positions of the complementary window must contain a start
below 2^45. For 67 runs this pins both endpoints of a five-run window.
-/
namespace Suffix
open Cycles Terras Real Finset TripleCheck
set_option maxHeartbeats 20000000
set_option maxRecDepth 10000

theorem pinned {y p : ℕ} (hy : y%2=1) (hp : 0 < p) (hc : T^[p] y = y)
    (he : T^[p-1] y % 2 = 0) (hnt : ∀ i, T^[i] y ≠ 1) (hn : runs p y ≤ 69) :
    67 ≤ runs p y ∧ p = 10439860591 ∧ oddCount p y = 6586818670 ∧
    ∃ a : ℕ, (∀ i < 62, 2^48 ≤ start y (a+i)) ∧
      (∃ i < runs p y - 66, start y (a+62+i) < 2^45) ∧
      (∃ i < runs p y - 66, start y (a+66+i) < 2^45) := by
  have hy0 : 0 < y := by omega
  have hm := runs_ge_67_at_38 hy0 hp hc hnt
  obtain ⟨ep,ek⟩ := one_shape hy0 hp hc hnt hn
  have hu := unreachable_of_reaches_one hy0 reach_38 hnt
  have hN : 1024 ≤ 2^38 := by decide +kernel
  have table := extendRows rows38 (v:=[(1226406,8)]) (joinRow more38_1 rfl)
  have tail := pair_tail hy hN hu (restart (restart table))
  have second := prepend hy hN hu (B:=81) (P:=89) (fun hs => max81.1 hy hs)
    (by decide +kernel) tail
  have env := prepend hy hN hu (B:=48) (P:=60)
    (fun hs => Upper.restrict (b:=48) max49.1 (by decide) hy hs) (by decide +kernel) second
  let m := runs p y
  let r := m-66
  have hr : r ≤ 3 := by unfold r m; omega
  have sp := start_period hy hp hc he
  have kp : ∀ i, klen y (i+m) = klen y i := fun i => by simp only [klen, m, sp]
  have gp : ∀ i, gterm y (i+m) = gterm y i := fun i => by simp only [gterm, klen, m, sp]
  have get {f : ℕ → ℕ} (ef : Envelope y 48 f) (test : f 62 + f (69/2) < 6586818670) :=
    high_arc (s:=start y) (d:=62) hn (by decide) kp ef
      (by rw [sum_klen hy hp hc he,ek]; exact test)
  obtain ⟨a,hs⟩ := get env (by decide +kernel)
  rw [min_eq_right (by omega : 62 ≤ runs p y)] at hs
  refine ⟨hm,ep,ek,a,hs,?_⟩
  let S := fun b v => ∑ i ∈ range v, gterm y (b+i)
  have split (b u v : ℕ) : S b (u+v) = S b u + S (b+u) v := by
    unfold S
    rw [sum_range_add]
    simp only [← Nat.add_assoc]
  have small {b v U : ℕ} (hU : 0 < U) (bound : ∀ i < v, U ≤ start y (b+i)) :
      S b v ≤ (v:ℝ)/U := by
    calc
      _ ≤ ∑ _i ∈ range v, 1/(U:ℝ) :=
        sum_le_sum fun i hi => (gterm_le_inv hy _).trans
          (one_div_le_one_div_of_le (by positivity) (by exact_mod_cast bound i (mem_range.mp hi)))
      _ = (v:ℝ)/U := by rw [sum_const,card_range,nsmul_eq_mul,← div_eq_mul_one_div]
  have first := small (Nat.two_pow_pos 48) hs
  have hg := lam_le_sum_g hy hp hc he
  change _ ≤ ∑ i ∈ range m, gterm y i at hg
  rw [← sum_shift_period gp a,ek,ep] at hg
  change _ ≤ S a m at hg
  rw [show m = 62+(r+4) by unfold r m; omega,split] at hg
  have four (b : ℕ) : S b 4 ≤ (874:ℝ)/(324*2^38) := by
    have t := arcCharge_le hy (by omega : 16 ≤ 2^38) hu b 4
    rw [show arcCharge 4 = 874 by decide +kernel] at t
    norm_num [S] at t ⊢
    exact t
  have short (b : ℕ) (hb : ∀ i < r, 2^45 ≤ start y (b+i)) : S b r ≤ (3:ℝ)/2^45 := by
    have t := small (Nat.two_pow_pos 45) hb
    norm_num at t ⊢
    linarith only [t, show (r:ℝ) ≤ 3 by exact_mod_cast hr]
  obtain ⟨hl,_,_,hh⟩ := log_two_three_55
  norm_num at first
  constructor
  · by_contra! h
    rw [split] at hg
    norm_num at hg
    linarith only [hg,hl,hh,first,short (a+62) h,four (a+62+r)]
  · by_contra! h
    rw [add_comm r 4,split,show a+62+4=a+66 by omega] at hg
    norm_num at hg
    linarith only [hg,hl,hh,first,four (a+62),short (a+66) h]

#print axioms pinned
end Suffix
