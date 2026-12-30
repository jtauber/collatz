import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_15_1 : groupQuadSlice 125 154 14 25 147 15 1 44 = true := by decide +kernel
theorem check125_15_45 : groupQuadSlice 125 154 14 25 147 15 45 26 = true := by decide +kernel

end DualQuad
