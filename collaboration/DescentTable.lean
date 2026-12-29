import DescentCheck

namespace Descent
set_option maxHeartbeats 120000000
set_option maxRecDepth 30000
set_option Elab.async false

/-- Cover every nonnegative even length below 10,439,860,591.
Each kernel reduction checks 4096 blocks of 4096 possible lengths. -/
theorem table : verify 2645 4096 64 4096 623 = true := by
  iterate 623
    refine peel (by decide +kernel) ?_
  rfl

#print axioms table
end Descent
