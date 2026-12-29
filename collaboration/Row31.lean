import Huge

namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem row38_31 : row 96571205 147591940 3 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 3
    refine Huge.peel (by decide +kernel) ?_
  rfl
#print axioms row38_31
end Suffix
