import ExtraRows
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem row38_27 : row 11601687 11889038 64 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 64
    refine peelGroup (by decide +kernel) ?_
  rfl
#print axioms row38_27
end Suffix
