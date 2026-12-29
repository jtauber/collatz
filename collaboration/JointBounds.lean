import RunBridge

/-!
Two explicit implications. No external cap is assumed by WindowBounds.
The extra row at 74 bits is needed only for the 38-bit calculation.
-/
namespace RunBridge
open Cycles Terras Real Suffix Finset
set_option maxHeartbeats 32000000
set_option maxRecDepth 10000

def Common : Prop :=
  Cap 4 125 144 ∧
  Cap 4 203 223 ∧
  Cap 4 333 354 ∧
  Cap 4 532 554 ∧
  Cap 4 852 879 ∧
  Cap 3 1371 1390 ∧
  Cap 3 2228 2246 ∧
  Cap 3 3499 3519 ∧
  Cap 3 5582 5604 ∧
  Cap 3 8903 8929 ∧
  Cap 3 14197 14227 ∧
  Cap 3 22633 22660

private theorem prefixes {y N : ℕ} (hy : y%2=1) (hN : 1024 ≤ N)
    (hu : Unreachable (N-1) y) (data : Common) :
    ∃ g v, Envelope y 100 g ∧ Envelope y 134 v ∧
      Pass38 90 (fun j => 89+g (j-4)) g ∧ Pass71 133 g v := by
  obtain ⟨h125,h203,h333,h532,h852,h1371,h2228,h3499,h5582,h8903,h14197,h22633⟩ := data
  have table := extendRows deepRows (v:=[(64838980,15)]) (joinRow row38_30 rfl)
  have tail := pair_tail hy hN hu (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart (restart table))))))))))))))
  have e22633 := addCap (e:=22339) hy hN hu h22633 (by decide)
    (by decide +kernel) tail
  have e14197 := addCap (e:=14019) hy hN hu h14197 (by decide)
    (by decide +kernel) e22633
  have e8903 := addCap (e:=8798) hy hN hu h8903 (by decide)
    (by decide +kernel) e14197
  have e5582 := addCap (e:=5522) hy hN hu h5582 (by decide)
    (by decide +kernel) e8903
  have e3499 := addCap (e:=3466) hy hN hu h3499 (by decide)
    (by decide +kernel) e5582
  have e2228 := addCap (e:=2155) hy hN hu h2228 (by decide)
    (by decide +kernel) e3499
  have e1371 := addCap (e:=1344) hy hN hu h1371 (by decide)
    (by decide +kernel) e2228
  have e852 := addCap (e:=833) hy hN hu h852 (by decide)
    (by decide +kernel) e1371
  have e532 := addCap (e:=512) hy hN hu h532 (by decide)
    (by decide +kernel) e852
  have e333 := addCap (e:=308) hy hN hu h333 (by decide)
    (by decide +kernel) e532
  have e203 := addCap (e:=181) hy hN hu h203 (by decide)
    (by decide +kernel) e333
  have e125 := addCap (e:=100) hy hN hu h125 (by decide)
    (by decide +kernel) e203
  have v : Envelope y 134 _ := fun a j hs =>
    e203 a j (lt_trans hs (by decide : (2:ℕ)^134 < 2^181))
  refine ⟨_,_,e125,v,?_,?_⟩
  · unfold Pass38
    decide +kernel
  · unfold Pass71
    decide +kernel

theorem runs_ge_91_of_caps (data : Common) (small : Cap 4 74 89)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hnt : ∀ i, T^[i] x ≠ 1) : 91 ≤ runs p x := by
  refine finish38 (n:=90) hx hp hc hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨g,_,G,_,test,_⟩ := prefixes hy hN hu data
  have first := addCap (e:=48) hy hN hu small (by decide) (by decide) G
  exact ⟨_,_,first,fun a j hs => G a j (lt_trans hs (by decide : (2:ℕ)^81 < 2^100)),test⟩

theorem runs_ge_134_of_caps (data : Common)
    {x p : ℕ} (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : 134 ≤ runs p x := by
  refine finish71 (n:=133) hx hp hc hreach hnt (by decide) (by decide) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨g,v,G,V,_,test⟩ := prefixes hy hN hu data
  exact ⟨g,v,fun a j hs => G a j (lt_trans hs (by decide : (2:ℕ)^81 < 2^100)),V,test⟩

#print axioms runs_ge_91_of_caps
#print axioms runs_ge_134_of_caps
end RunBridge
