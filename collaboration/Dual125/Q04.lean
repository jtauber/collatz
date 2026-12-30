import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_4_1 : groupQuadSlice 125 154 14 25 147 4 1 5 = true := by decide +kernel
theorem check125_4_6 : groupQuadSlice 125 154 14 25 147 4 6 5 = true := by decide +kernel
theorem check125_4_11 : groupQuadSlice 125 154 14 25 147 4 11 5 = true := by decide +kernel
theorem check125_4_16 : groupQuadSlice 125 154 14 25 147 4 16 6 = true := by decide +kernel
theorem check125_4_22 : groupQuadSlice 125 154 14 25 147 4 22 6 = true := by decide +kernel
theorem check125_4_28 : groupQuadSlice 125 154 14 25 147 4 28 7 = true := by decide +kernel
theorem check125_4_35 : groupQuadSlice 125 154 14 25 147 4 35 7 = true := by decide +kernel
theorem check125_4_42 : groupQuadSlice 125 154 14 25 147 4 42 8 = true := by decide +kernel
theorem check125_4_50 : groupQuadSlice 125 154 14 25 147 4 50 9 = true := by decide +kernel
theorem check125_4_59 : groupQuadSlice 125 154 14 25 147 4 59 11 = true := by decide +kernel
theorem check125_4_70 : groupQuadSlice 125 154 14 25 147 4 70 14 = true := by decide +kernel
theorem check125_4_84 : groupQuadSlice 125 154 14 25 147 4 84 19 = true := by decide +kernel
theorem check125_4_103 : groupQuadSlice 125 154 14 25 147 4 103 23 = true := by decide +kernel

end DualQuad
