import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_0_1 : groupQuadSlice 125 154 14 25 147 0 1 3 = true := by decide +kernel
theorem check125_0_4 : groupQuadSlice 125 154 14 25 147 0 4 3 = true := by decide +kernel
theorem check125_0_7 : groupQuadSlice 125 154 14 25 147 0 7 3 = true := by decide +kernel
theorem check125_0_10 : groupQuadSlice 125 154 14 25 147 0 10 3 = true := by decide +kernel
theorem check125_0_13 : groupQuadSlice 125 154 14 25 147 0 13 3 = true := by decide +kernel
theorem check125_0_16 : groupQuadSlice 125 154 14 25 147 0 16 3 = true := by decide +kernel
theorem check125_0_19 : groupQuadSlice 125 154 14 25 147 0 19 3 = true := by decide +kernel
theorem check125_0_22 : groupQuadSlice 125 154 14 25 147 0 22 3 = true := by decide +kernel
theorem check125_0_25 : groupQuadSlice 125 154 14 25 147 0 25 3 = true := by decide +kernel
theorem check125_0_28 : groupQuadSlice 125 154 14 25 147 0 28 3 = true := by decide +kernel
theorem check125_0_31 : groupQuadSlice 125 154 14 25 147 0 31 3 = true := by decide +kernel
theorem check125_0_34 : groupQuadSlice 125 154 14 25 147 0 34 4 = true := by decide +kernel
theorem check125_0_38 : groupQuadSlice 125 154 14 25 147 0 38 4 = true := by decide +kernel
theorem check125_0_42 : groupQuadSlice 125 154 14 25 147 0 42 4 = true := by decide +kernel
theorem check125_0_46 : groupQuadSlice 125 154 14 25 147 0 46 4 = true := by decide +kernel
theorem check125_0_50 : groupQuadSlice 125 154 14 25 147 0 50 5 = true := by decide +kernel
theorem check125_0_55 : groupQuadSlice 125 154 14 25 147 0 55 5 = true := by decide +kernel
theorem check125_0_60 : groupQuadSlice 125 154 14 25 147 0 60 5 = true := by decide +kernel
theorem check125_0_65 : groupQuadSlice 125 154 14 25 147 0 65 6 = true := by decide +kernel
theorem check125_0_71 : groupQuadSlice 125 154 14 25 147 0 71 6 = true := by decide +kernel
theorem check125_0_77 : groupQuadSlice 125 154 14 25 147 0 77 7 = true := by decide +kernel
theorem check125_0_84 : groupQuadSlice 125 154 14 25 147 0 84 8 = true := by decide +kernel
theorem check125_0_92 : groupQuadSlice 125 154 14 25 147 0 92 10 = true := by decide +kernel
theorem check125_0_102 : groupQuadSlice 125 154 14 25 147 0 102 13 = true := by decide +kernel
theorem check125_0_115 : groupQuadSlice 125 154 14 25 147 0 115 20 = true := by decide +kernel
theorem check125_0_135 : groupQuadSlice 125 154 14 25 147 0 135 11 = true := by decide +kernel

end DualQuad
