import ContinuationCheck

namespace Continuation
set_option maxHeartbeats 150000000
set_option maxRecDepth 20000
set_option Elab.async false

theorem block0 : (List.range 5).all trial = true := by
  decide +kernel

#print axioms block0
end Continuation
