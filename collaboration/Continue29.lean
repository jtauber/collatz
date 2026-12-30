import ContinuationCheck

namespace Continuation
set_option maxHeartbeats 150000000
set_option maxRecDepth 20000
set_option Elab.async false

theorem block29 : (List.range 20).all (fun i => trial (29+i)) = true := by
  decide +kernel

#print axioms block29
end Continuation
