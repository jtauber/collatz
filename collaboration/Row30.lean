import Tall

namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem row38_30 : row 58642523 64838980 15 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 15
    refine Tall.peel (by decide +kernel) ?_
  rfl
#print axioms row38_30
end Suffix
