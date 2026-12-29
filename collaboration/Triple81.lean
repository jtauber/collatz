import TripleCheck

namespace TripleCheck
set_option maxHeartbeats 60000000
set_option maxRecDepth 10000
set_option Elab.async false

/-- Each kernel reduction covers a single first-run length, limiting memory. -/
theorem checked81 : check 81 90 20 85 = true := by
  unfold check
  iterate 81
    refine addFirst (by decide +kernel) ?_
  rfl
#print axioms checked81
end TripleCheck
