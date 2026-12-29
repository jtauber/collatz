import Tall

namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem row38_29 : row 33712421 42617943 6 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 6
    refine Tall.peel (by decide +kernel) ?_
  rfl
#print axioms row38_29
end Suffix
