import ExtraRows
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem next38 : row 1740990 1827255 32 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 32
    refine peelGroup (by decide +kernel) ?_
  rfl
#print axioms next38
end Suffix
