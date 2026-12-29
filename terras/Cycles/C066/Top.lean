import Cycles.C066.Paths

namespace Cycles.C066

set_option maxHeartbeats 0 in
-- the kernel runs the checker on the 237 nodes above the cuts
theorem top :
    coverWith (2 ^ 71 - 1) 33 50 (paths.map (sub (2 ^ 71 - 1))) 64 (root (2 ^ 71 - 1)) =
      true := by
  decide +kernel

end Cycles.C066
