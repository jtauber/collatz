import JointBounds
import Tier77
import Escape

/-! The 77-bit start is shared. The 48-bit case adds just one
single run. Both results now depend on exactly the same 12 caps. -/
namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

private theorem prefix77 {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (data : Common) :
    ∃ g v w, Envelope y 77 g ∧ Envelope y 134 v ∧ Envelope y 81 w ∧
      Pass38 91 (fun j => 48+g (j-1)) w ∧ Pass77 137 g v := by
  obtain ⟨h125,h203,h333,h532,h852,h1371,h2228,h3499,h5582,h8903,h14197,h22633⟩ := data
  have table := rows32
  have tail := pair_tail hy hN hu (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart table))))))))))))))
  have e22633 := addCap (e:=22358) hy hN hu h22633 (by decide)
    (by decide +kernel) tail
  have e14197 := addCap (e:=14038) hy hN hu h14197 (by decide)
    (by decide +kernel) e22633
  have e8903 := addCap (e:=8817) hy hN hu h8903 (by decide)
    (by decide +kernel) e14197
  have e5582 := addCap (e:=5541) hy hN hu h5582 (by decide)
    (by decide +kernel) e8903
  have e3499 := addCap (e:=3485) hy hN hu h3499 (by decide)
    (by decide +kernel) e5582
  have e2228 := addCap (e:=2174) hy hN hu h2228 (by decide)
    (by decide +kernel) e3499
  have e1371 := addCap (e:=1363) hy hN hu h1371 (by decide)
    (by decide +kernel) e2228
  have e852 := addCap (e:=852) hy hN hu h852 (by decide)
    (by decide +kernel) e1371
  have e532 := addCap (e:=531) hy hN hu h532 (by decide)
    (by decide +kernel) e852
  have e333 := addCap (e:=327) hy hN hu h333 (by decide)
    (by decide +kernel) e532
  have e203 := addCap (e:=200) hy hN hu h203 (by decide)
    (by decide +kernel) e333
  have e125 := addCap (e:=119) hy hN hu h125 (by decide)
    (by decide +kernel) e203
  have v : Envelope y 134 _ := fun a j hs =>
    e203 a j (lt_trans hs (by decide : (2:ℕ)^134 < 2^200))
  have w : Envelope y 81 _ := fun a j hs =>
    e125 a j (lt_trans hs (by decide : (2:ℕ)^81 < 2^119))
  have g := Escape.prepend77 hy hN hu e125
  refine ⟨_,_,_,g,v,w,?_,?_⟩
  · unfold Pass38
    decide +kernel
  · unfold Pass77
    decide +kernel

theorem runs_ge_92_of_caps (data : Common)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 92 ≤ runs p x := by
  refine finish38 (n:=91) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨g,_,w,G,_,W,test,_⟩ := prefix77 hy hN hu data
  refine ⟨_,w,?_,W,test⟩
  intro a j hs
  have hh : Height (start y a) (306*48) := height_of_lt hs
  have hk : klen y a ≤ 48 := by have := height_k hy hh; omega
  have next := height_pow (B:=77) (advance_height hy hN hu hh) (by decide)
  cases j with
  | zero => simp
  | succ j =>
    simp only [sum_range_succ',Nat.add_zero, Nat.add_sub_cancel]
    have ht := G (a+1) j next
    rw [add_comm]
    refine Nat.add_le_add hk (le_trans ?_ ht)
    apply Finset.sum_le_sum
    intro i _
    rw [show a+(i+1) = a+1+i by omega]

theorem runs_ge_138_of_caps (data : Common)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 138 ≤ runs p x := by
  refine finish77 (n:=137) hx hp hc hreach hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨g,v,_,G,V,_,_,test⟩ := prefix77 hy hN hu data
  exact ⟨g,v,G,V,test⟩

#print axioms runs_ge_92_of_caps
#print axioms runs_ge_138_of_caps
end RunBridge
