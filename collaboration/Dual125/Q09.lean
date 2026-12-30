import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_9_1 : groupQuadSlice 125 154 14 25 147 9 1 11 = true := by decide +kernel
theorem check125_9_12 : groupQuadSlice 125 154 14 25 147 9 12 13 = true := by decide +kernel
theorem check125_9_25 : groupQuadSlice 125 154 14 25 147 9 25 16 = true := by decide +kernel
theorem check125_9_41 : groupQuadSlice 125 154 14 25 147 9 41 22 = true := by decide +kernel
theorem check125_9_63 : groupQuadSlice 125 154 14 25 147 9 63 38 = true := by decide +kernel

end DualQuad
