import ContinuationCheck

namespace Continuation
set_option maxHeartbeats 150000000
set_option maxRecDepth 20000
set_option Elab.async false

theorem block19 : (List.range 10).all (fun i => trial (19+i)) = true := by
  decide +kernel

#print axioms block19
end Continuation
