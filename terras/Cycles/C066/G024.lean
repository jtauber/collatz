import Cycles.C066.Paths

namespace Cycles.C066

set_option maxHeartbeats 0 in
-- the kernel runs the checker on 10000 nodes
theorem g024 :
    G024.all (fun p => cover (2 ^ 71 - 1) 33 50 64 (sub (2 ^ 71 - 1) p)) = true := by
  decide +kernel

end Cycles.C066
