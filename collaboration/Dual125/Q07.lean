import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_7_1 : groupQuadSlice 125 154 14 25 147 7 1 8 = true := by decide +kernel
theorem check125_7_9 : groupQuadSlice 125 154 14 25 147 7 9 9 = true := by decide +kernel
theorem check125_7_18 : groupQuadSlice 125 154 14 25 147 7 18 10 = true := by decide +kernel
theorem check125_7_28 : groupQuadSlice 125 154 14 25 147 7 28 11 = true := by decide +kernel
theorem check125_7_39 : groupQuadSlice 125 154 14 25 147 7 39 14 = true := by decide +kernel
theorem check125_7_53 : groupQuadSlice 125 154 14 25 147 7 53 18 = true := by decide +kernel
theorem check125_7_71 : groupQuadSlice 125 154 14 25 147 7 71 29 = true := by decide +kernel
theorem check125_7_100 : groupQuadSlice 125 154 14 25 147 7 100 11 = true := by decide +kernel

end DualQuad
