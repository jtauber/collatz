import FiveRoute
import RunMerge

/- Claude's five-run boundary witnesses illustrate why a count and
the input range must be tracked together. None of the following
witness checks assumes the five-run upper bound. -/
namespace RunBridge
open Continuation

def edge := 3757504821626415715401429211137703935

theorem edge_check : edge%2=1 ∧ edge < 9*2^119 ∧ count 5 edge = 145 ∧
    9*2^119 ≤ outlier ∧ valley outlier = 2*edge+1 ∧
    9*2^119 ≤ 2*edge+1 ∧ 2*edge+1 < 2^123 := by decide +kernel

/-- After one initial run costing two odd steps, the 146 witness
follows the count profile of the 145 witness at all horizons ≥ 2. -/
theorem linked_boundary :
    valley (valley (valley outlier)) = valley (valley edge) ∧
    ∀ n : ℕ, count (n+3) outlier = 2 + count (n+2) edge := by
  have hr : reducibleStart (valley outlier) :=
    ⟨29,3499449064607187840530117239,540379147214650795754540280261569710915583,
      by decide +kernel⟩
  obtain ⟨_,_,_,hv,hc⟩ := merge hr
  have he : valley outlier / 2 = edge := by decide +kernel
  rw [he] at hv hc
  refine ⟨hv,?_⟩
  intro n
  rw [count,show rise outlier = 2 by decide +kernel,hc n]

/-- At the fractional cutoff the proposed upper bound cannot be
tightened by even one odd step. Only the upper direction uses FiveCut. -/
theorem sharp_cut (bound : FiveCut) {K : ℕ} :
    (∀ x : ℕ, x%2=1 → x < 9*2^119 → count 5 x ≤ K) ↔ 145 ≤ K := by
  constructor
  · intro test
    exact edge_check.2.2.1.symm.trans_le (test edge edge_check.1 edge_check.2.1)
  · exact fun h x hx hs => (bound x hx hs).trans h

#print axioms edge_check
#print axioms linked_boundary
#print axioms sharp_cut
end RunBridge
