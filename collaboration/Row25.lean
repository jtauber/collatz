import ExtraRows
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem more38 : row 4534985 4647329 64 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 64
    refine peelGroup (by decide +kernel) ?_
  rfl
#print axioms more38
end Suffix
