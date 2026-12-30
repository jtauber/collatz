import FixedEntries

/- A run count can be improved by supplying just one more block at
a fixed input height and odd budget. The block may have any internal
partition. One of the certificates below uses twelve pairs. -/
namespace Trade
open Suffix Cycles Terras RunBridge Finset

set_option maxHeartbeats 60000000
set_option maxRecDepth 20000
set_option exponentiation.threshold 40000

/-- A table certifies a plan of any length at least as cheaply as the
bound returned by its evaluator. The equality test is purely arithmetic. -/
theorem tablePlan {h r P : ℕ} {u : List (ℕ × ℕ)} (table : tableOK h u = true)
    (budget : arcBound r h u ≤ P) : Plan h r P := by
  intro y N hy hN hu a hs
  exact (arc_le hy hN hu r a h u table hs).trans budget

def limit : ℕ := 1040297653
def exitHeight : ℕ := 186746015373
def lastLimit : ℕ := 6580868259
def lastHeight : ℕ := 1178508152627

/-- Fill any remaining places up to the desired length using the one-run bound.
The height at the join is exact, with no rounding to whole bits. -/
def completedCost (n s K : ℕ) :=
  K + arcBound (n-s) (532742806 + 179*K - 305*s) []

theorem complete {s K n L : ℕ} (p : Plan 532742806 s K)
    (le : s ≤ n) (fit : completedCost n s K ≤ L) : Plan 532742806 n L := by
  let t := 532742806 + 179*K - 305*s
  have rest : Plan t (n-s) (arcBound (n-s) t []) := tablePlan (u:=[]) rfl le_rfl
  have full := p.join rest (by unfold t; omega)
  rw [Nat.add_sub_of_le le] at full
  intro y N hy hN hu a hs
  exact (full y N hy hN hu a hs).trans fit

/-- A common sufficient condition when the last four runs are unpriced. -/
theorem four {r K : ℕ} (p : Plan 532742806 r K)
    (lo : 24 ≤ r) (hk : K ≤ limit) : Plan 532742806 (r+4) (lastLimit-2) := by
  have rest : Plan exitHeight 4 (lastLimit-2-limit) := by
    apply tablePlan (u:=[]) rfl
    decide +kernel
  have full := p.join rest (by unfold limit at hk; unfold exitHeight; omega)
  intro y N hy hN hu a hs
  apply (full y N hy hN hu a hs).trans
  unfold limit lastLimit at *
  omega

def tail (L r j : ℕ) := if j=0 then 0 else L + arcBound (j-r) lastHeight []

theorem available {y N r L : ℕ} (p : Plan 532742806 r L)
    (lo : 28 ≤ r) (hk : L ≤ lastLimit)
    (hy : y%2=1) (hN : 1024 ≤ N) (hu : Unreachable (N-1) y) :
    Envelope y 74 (from74 (tail L r)) ∧ Envelope y 122 (from122 (tail L r)) := by
  have fit : 532742806+179*L ≤ lastHeight+305*r := by
    unfold lastLimit at hk
    unfold lastHeight
    omega
  have bound := p.splice fit hy hN hu (fun a j =>
    arc_le hy hN hu j a lastHeight [] rfl)
  apply entries hy hN hu
  intro a j hs
  unfold tail
  by_cases hj : j=0
  · simp [hj]
  rw [ite_eq_right hj]
  exact bound a j hs

private def cost {h : ℕ} {u : List (ℕ × ℕ)} (_ : tableOK h u = true) (j : ℕ) :=
  arcBound j h u

def early (r j : ℕ) := 87 + from122 (tail lastLimit r) (j-3)

private theorem tests (r : ℕ) (lo : 28 ≤ r) (hi : r ≤ 33) :
    TwoTests (r+63) (from74 (tail lastLimit r)) (early r) ∧
    ProfileTest (r+106) (from74 (tail lastLimit r)) (early r) (from122 (tail lastLimit r))
      (cost (restart afterTen)) (cost afterTen) ∧
    ∑ i ∈ range (r+106), profilePrice (r+106) (i+1) ≤ 135+3*2^42+2^45 := by
  interval_cases r <;> (unfold TwoTests ProfileTest; decide +kernel)

theorem at38Last {x p r : ℕ} (plan : Plan 532742806 r lastLimit)
    (lo : 28 ≤ r) (hi : r ≤ 33)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    r+64 ≤ runs p x := by
  refine finishEndpoints (n:=r+63) hx hp hc hnt (by omega) (by omega) ?_
  intro y hy hu
  have hN : 1024 ≤ 2^38 := by decide +kernel
  obtain ⟨Z,W⟩ := available plan lo le_rfl hy hN hu
  have W' : Envelope y 119 (from122 (tail lastLimit r)) := fun a j hs => W a j
    (hs.trans (by decide : (2:ℕ)^119 < 2^122))
  exact ⟨_,_,Z,Escape.prepend77 hy hN hu W',(tests r lo hi).1⟩

theorem at71Last {x p r : ℕ} (plan : Plan 532742806 r lastLimit)
    (lo : 28 ≤ r) (hi : r ≤ 33)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : r+107 ≤ runs p x := by
  refine finishProfile (n:=r+106) hx hp hc hreach hnt (by omega) (by omega)
    (tests r lo hi).2.2 ?_
  intro y hy hu
  have hN : 1024 ≤ 2^71 := by decide +kernel
  obtain ⟨Z,W⟩ := available plan lo le_rfl hy hN hu
  have W' : Envelope y 119 (from122 (tail lastLimit r)) := fun a j hs => W a j
    (hs.trans (by decide : (2:ℕ)^119 < 2^122))
  exact ⟨_,_,_,_,_,Z,Escape.prepend77 hy hN hu W',W',
    pair_tail hy hN hu (restart afterTen),pair_tail hy hN hu afterTen,(tests r lo hi).2.1⟩

theorem at38 {x p r K : ℕ} (plan : Plan 532742806 r K)
    (lo : 24 ≤ r) (hi : r ≤ 29) (hk : K ≤ limit)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x) (hnt : ∀ i, T^[i] x ≠ 1) :
    r+68 ≤ runs p x := by
  have p' : Plan 532742806 (r+4) lastLimit := fun y N hy hN hu a hs =>
    (four plan lo hk y N hy hN hu a hs).trans (Nat.sub_le _ _)
  exact at38Last p' (by omega) (by omega) hx hp hc hnt

theorem at71 {x p r K : ℕ} (plan : Plan 532742806 r K)
    (lo : 24 ≤ r) (hi : r ≤ 29) (hk : K ≤ limit)
    (hx : 0 < x) (hp : 0 < p) (hc : T^[p] x = x)
    (hreach : ∀ m, 1 ≤ m → m ≤ 2^71-1 → ∃ i, T^[i] m = 1)
    (hnt : ∀ i, T^[i] x ≠ 1) : r+111 ≤ runs p x := by
  have p' : Plan 532742806 (r+4) lastLimit := fun y N hy hN hu a hs =>
    (four plan lo hk y N hy hN hu a hs).trans (Nat.sub_le _ _)
  exact at71Last p' (by omega) (by omega) hx hp hc hreach hnt

#print axioms at71Last
#print axioms at38Last
#print axioms at38
#print axioms at71
end Trade
