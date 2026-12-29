import Top2pSound
import RunBridge

/- A direct interface from the fast three-run checker to the shared
valuation-based bound, at any height. It has no orbit hypothesis. -/
namespace Top2p
open Cycles Terras

theorem cap3_of_upper {B K : ℕ} (h : TripleCheck.Upper B K) : RunBridge.Cap 3 B K := by
  intro x hx hlt
  have hs : start x 0 < 2 ^ B := by rw [start_zero]; exact hlt
  have heq := RunBridge.count_eq hx 3 0
  rw [start_zero, Finset.sum_range_succ, Finset.sum_range_succ, Finset.sum_range_one] at heq
  exact heq.trans_le (h hx hs)

theorem certify_cap3 {B K L G P : ℕ} (hg : 0 < G)
    (pair : FullModulus.checkPair B (P + 1) = true)
    (rows : (List.range G).all (groupTop B (K + 1) L G P) = true) :
    RunBridge.Cap 3 B K :=
  cap3_of_upper (certify_upper hg pair rows)

theorem demo_cap3_49 : RunBridge.Cap 3 49 60 := cap3_of_upper demo_upper_49

#print axioms certify_cap3
#print axioms demo_cap3_49
end Top2p
