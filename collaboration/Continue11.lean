import ContinuationCheck

namespace Continuation
set_option maxHeartbeats 150000000
set_option maxRecDepth 20000
set_option Elab.async false

theorem block11 : (List.range 8).all (fun i => trial (11+i)) = true := by
  decide +kernel

#print axioms block11
end Continuation
