import ExtraRows
namespace Suffix
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem last38 : row 2809872 2949080 32 = true := by
  rw [row,Bool.and_eq_true]
  refine ⟨by decide,?_⟩
  iterate 32
    refine peelGroup (by decide +kernel) ?_
  rfl
#print axioms last38
end Suffix
