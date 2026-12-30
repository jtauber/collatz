import ContinuationCheck

namespace Continuation
set_option maxHeartbeats 150000000
set_option maxRecDepth 20000
set_option Elab.async false

theorem block5 : (List.range 6).all (fun i => trial (5+i)) = true := by
  decide +kernel

#print axioms block5
end Continuation
