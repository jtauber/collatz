import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_2_1 : groupQuadSlice 125 154 14 25 147 2 1 3 = true := by decide +kernel
theorem check125_2_4 : groupQuadSlice 125 154 14 25 147 2 4 4 = true := by decide +kernel
theorem check125_2_8 : groupQuadSlice 125 154 14 25 147 2 8 4 = true := by decide +kernel
theorem check125_2_12 : groupQuadSlice 125 154 14 25 147 2 12 4 = true := by decide +kernel
theorem check125_2_16 : groupQuadSlice 125 154 14 25 147 2 16 4 = true := by decide +kernel
theorem check125_2_20 : groupQuadSlice 125 154 14 25 147 2 20 4 = true := by decide +kernel
theorem check125_2_24 : groupQuadSlice 125 154 14 25 147 2 24 4 = true := by decide +kernel
theorem check125_2_28 : groupQuadSlice 125 154 14 25 147 2 28 5 = true := by decide +kernel
theorem check125_2_33 : groupQuadSlice 125 154 14 25 147 2 33 5 = true := by decide +kernel
theorem check125_2_38 : groupQuadSlice 125 154 14 25 147 2 38 5 = true := by decide +kernel
theorem check125_2_43 : groupQuadSlice 125 154 14 25 147 2 43 6 = true := by decide +kernel
theorem check125_2_49 : groupQuadSlice 125 154 14 25 147 2 49 6 = true := by decide +kernel
theorem check125_2_55 : groupQuadSlice 125 154 14 25 147 2 55 7 = true := by decide +kernel
theorem check125_2_62 : groupQuadSlice 125 154 14 25 147 2 62 8 = true := by decide +kernel
theorem check125_2_70 : groupQuadSlice 125 154 14 25 147 2 70 9 = true := by decide +kernel
theorem check125_2_79 : groupQuadSlice 125 154 14 25 147 2 79 11 = true := by decide +kernel
theorem check125_2_90 : groupQuadSlice 125 154 14 25 147 2 90 14 = true := by decide +kernel
theorem check125_2_104 : groupQuadSlice 125 154 14 25 147 2 104 22 = true := by decide +kernel
theorem check125_2_126 : groupQuadSlice 125 154 14 25 147 2 126 10 = true := by decide +kernel

end DualQuad
