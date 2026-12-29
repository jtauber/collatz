import Huge

namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem row38_32 : row 182907664 327859001 2 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 2
    refine Huge.peel (by decide +kernel) ?_
  rfl
#print axioms row38_32
end Suffix
