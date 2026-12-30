import Top2pSound
import RunBridge

/- A direct interface from the fast three-run checker to the shared
valuation-based bound, at any height. It has no orbit hypothesis. -/
namespace RunBridge
open Cycles Terras Finset

/-- Local cap checkers may start at any odd run. Specialising to the
zeroth run suffices for the valuation formulation. -/
theorem cap_iff_runs {r B K : ℕ} : Cap r B K ↔
    ∀ {y j : ℕ}, y%2=1 → start y j < 2^B →
      ∑ i ∈ range r, klen y (j+i) ≤ K := by
  constructor
  · intro h y j hy hs
    rw [← count_eq hy]
    exact h _ (start_odd hy j) hs
  · intro h x hx hs
    have he := count_eq hx r 0
    rw [start_zero] at he
    exact he.trans_le (h (j:=0) hx (by rw [start_zero]; exact hs))

end RunBridge

namespace Top2p
open Cycles Terras

theorem cap3_iff_upper {B K : ℕ} : RunBridge.Cap 3 B K ↔ TripleCheck.Upper B K := by
  rw [RunBridge.cap_iff_runs]
  simp only [TripleCheck.Upper, Finset.sum_range_succ, Finset.sum_range_zero,
    Nat.zero_add, Nat.add_zero]

theorem cap3_of_upper {B K : ℕ} (h : TripleCheck.Upper B K) : RunBridge.Cap 3 B K :=
  cap3_iff_upper.mpr h

theorem certify_cap3 {B K L G P : ℕ} (hg : 0 < G)
    (pair : FullModulus.checkPair B (P + 1) = true)
    (rows : (List.range G).all (groupTop B (K + 1) L G P) = true) :
    RunBridge.Cap 3 B K :=
  cap3_of_upper (certify_upper hg pair rows)

theorem demo_cap3_49 : RunBridge.Cap 3 49 60 := cap3_of_upper demo_upper_49

theorem certify_cap3_of_groups {B K G P : ℕ} (hg : 0 < G)
    (pair : FullModulus.checkPair B (P + 1) = true)
    (groups : ∀ i < G, GroupCleared B (K + 1) G P i) :
    RunBridge.Cap 3 B K :=
  cap3_of_upper (certify_upper_of_groups hg pair groups)

/-- Split the first group at m=28 and keep the other 48 groups whole.
This tests the method for mixing independently computed pieces. -/
theorem mixed_cap3_49 : RunBridge.Cap 3 49 60 := by
  have rest : (List.range 48).all (fun i => groupTop 49 61 16 49 56 (i+1)) = true := by
    decide +kernel
  simp only [List.all_eq_true, List.mem_range] at rest
  refine certify_cap3_of_groups (P:=56) (by decide : 0 < 49) (by decide +kernel) ?_
  intro i hi
  cases i with
  | zero => exact demo_sliced_49_g0
  | succ i =>
    exact groupCleared_of_groupTop (by omega) (rest i (by omega))

/-- Rejection of a Boolean certificate alone does not disprove a cap.
Use the trajectory with odd lengths 26, 6, 28 to prove necessity. -/
theorem sharp_cap3_49 {K : ℕ} : RunBridge.Cap 3 49 K ↔ 60 ≤ K := by
  constructor
  · intro h
    obtain ⟨x,hx,hs,eq⟩ := Witnesses.witness49.exists_sum
    rw [← eq]
    exact cap3_iff_upper.mp h hx (by rw [start_zero]; exact hs)
  · exact fun h x hx hs => (mixed_cap3_49 x hx hs).trans h

#print axioms RunBridge.cap_iff_runs
#print axioms certify_cap3
#print axioms demo_cap3_49
#print axioms certify_cap3_of_groups
#print axioms mixed_cap3_49
#print axioms sharp_cap3_49
end Top2p
