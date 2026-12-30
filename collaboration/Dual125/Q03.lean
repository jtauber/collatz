import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_3_1 : groupQuadSlice 125 154 14 25 147 3 1 4 = true := by decide +kernel
theorem check125_3_5 : groupQuadSlice 125 154 14 25 147 3 5 4 = true := by decide +kernel
theorem check125_3_9 : groupQuadSlice 125 154 14 25 147 3 9 4 = true := by decide +kernel
theorem check125_3_13 : groupQuadSlice 125 154 14 25 147 3 13 5 = true := by decide +kernel
theorem check125_3_18 : groupQuadSlice 125 154 14 25 147 3 18 5 = true := by decide +kernel
theorem check125_3_23 : groupQuadSlice 125 154 14 25 147 3 23 5 = true := by decide +kernel
theorem check125_3_28 : groupQuadSlice 125 154 14 25 147 3 28 6 = true := by decide +kernel
theorem check125_3_34 : groupQuadSlice 125 154 14 25 147 3 34 6 = true := by decide +kernel
theorem check125_3_40 : groupQuadSlice 125 154 14 25 147 3 40 7 = true := by decide +kernel
theorem check125_3_47 : groupQuadSlice 125 154 14 25 147 3 47 7 = true := by decide +kernel
theorem check125_3_54 : groupQuadSlice 125 154 14 25 147 3 54 8 = true := by decide +kernel
theorem check125_3_62 : groupQuadSlice 125 154 14 25 147 3 62 9 = true := by decide +kernel
theorem check125_3_71 : groupQuadSlice 125 154 14 25 147 3 71 11 = true := by decide +kernel
theorem check125_3_82 : groupQuadSlice 125 154 14 25 147 3 82 15 = true := by decide +kernel
theorem check125_3_97 : groupQuadSlice 125 154 14 25 147 3 97 23 = true := by decide +kernel
theorem check125_3_120 : groupQuadSlice 125 154 14 25 147 3 120 11 = true := by decide +kernel

end DualQuad
