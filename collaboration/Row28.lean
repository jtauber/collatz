import ExtraRows
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem row38_28 : row 18556383 25909210 4 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 4
    refine peelGroup (by decide +kernel) ?_
  rfl
#print axioms row38_28
end Suffix
