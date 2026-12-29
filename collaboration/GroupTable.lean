import Grouped
namespace TripleCheck
set_option maxHeartbeats 120000000
set_option maxRecDepth 10000
set_option Elab.async false

theorem grouped131 : groups 131 153 9 22 145 = true := by
  unfold groups
  iterate 22
    refine peel (by decide +kernel) ?_
  rfl
#print axioms grouped131
end TripleCheck
