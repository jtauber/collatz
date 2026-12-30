import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_6_1 : groupQuadSlice 125 154 14 25 147 6 1 7 = true := by decide +kernel
theorem check125_6_8 : groupQuadSlice 125 154 14 25 147 6 8 7 = true := by decide +kernel
theorem check125_6_15 : groupQuadSlice 125 154 14 25 147 6 15 8 = true := by decide +kernel
theorem check125_6_23 : groupQuadSlice 125 154 14 25 147 6 23 9 = true := by decide +kernel
theorem check125_6_32 : groupQuadSlice 125 154 14 25 147 6 32 10 = true := by decide +kernel
theorem check125_6_42 : groupQuadSlice 125 154 14 25 147 6 42 12 = true := by decide +kernel
theorem check125_6_54 : groupQuadSlice 125 154 14 25 147 6 54 15 = true := by decide +kernel
theorem check125_6_69 : groupQuadSlice 125 154 14 25 147 6 69 21 = true := by decide +kernel
theorem check125_6_90 : groupQuadSlice 125 154 14 25 147 6 90 26 = true := by decide +kernel

end DualQuad
