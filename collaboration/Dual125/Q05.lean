import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_5_1 : groupQuadSlice 125 154 14 25 147 5 1 6 = true := by decide +kernel
theorem check125_5_7 : groupQuadSlice 125 154 14 25 147 5 7 6 = true := by decide +kernel
theorem check125_5_13 : groupQuadSlice 125 154 14 25 147 5 13 6 = true := by decide +kernel
theorem check125_5_19 : groupQuadSlice 125 154 14 25 147 5 19 7 = true := by decide +kernel
theorem check125_5_26 : groupQuadSlice 125 154 14 25 147 5 26 8 = true := by decide +kernel
theorem check125_5_34 : groupQuadSlice 125 154 14 25 147 5 34 9 = true := by decide +kernel
theorem check125_5_43 : groupQuadSlice 125 154 14 25 147 5 43 10 = true := by decide +kernel
theorem check125_5_53 : groupQuadSlice 125 154 14 25 147 5 53 12 = true := by decide +kernel
theorem check125_5_65 : groupQuadSlice 125 154 14 25 147 5 65 15 = true := by decide +kernel
theorem check125_5_80 : groupQuadSlice 125 154 14 25 147 5 80 22 = true := by decide +kernel
theorem check125_5_102 : groupQuadSlice 125 154 14 25 147 5 102 19 = true := by decide +kernel

end DualQuad
