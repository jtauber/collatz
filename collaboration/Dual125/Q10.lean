import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_10_1 : groupQuadSlice 125 154 14 25 147 10 1 14 = true := by decide +kernel
theorem check125_10_15 : groupQuadSlice 125 154 14 25 147 10 15 17 = true := by decide +kernel
theorem check125_10_32 : groupQuadSlice 125 154 14 25 147 10 32 23 = true := by decide +kernel
theorem check125_10_55 : groupQuadSlice 125 154 14 25 147 10 55 40 = true := by decide +kernel
theorem check125_10_95 : groupQuadSlice 125 154 14 25 147 10 95 1 = true := by decide +kernel

end DualQuad
