import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_1_1 : groupQuadSlice 125 154 14 25 147 1 1 3 = true := by decide +kernel
theorem check125_1_4 : groupQuadSlice 125 154 14 25 147 1 4 3 = true := by decide +kernel
theorem check125_1_7 : groupQuadSlice 125 154 14 25 147 1 7 3 = true := by decide +kernel
theorem check125_1_10 : groupQuadSlice 125 154 14 25 147 1 10 3 = true := by decide +kernel
theorem check125_1_13 : groupQuadSlice 125 154 14 25 147 1 13 3 = true := by decide +kernel
theorem check125_1_16 : groupQuadSlice 125 154 14 25 147 1 16 3 = true := by decide +kernel
theorem check125_1_19 : groupQuadSlice 125 154 14 25 147 1 19 4 = true := by decide +kernel
theorem check125_1_23 : groupQuadSlice 125 154 14 25 147 1 23 4 = true := by decide +kernel
theorem check125_1_27 : groupQuadSlice 125 154 14 25 147 1 27 4 = true := by decide +kernel
theorem check125_1_31 : groupQuadSlice 125 154 14 25 147 1 31 4 = true := by decide +kernel
theorem check125_1_35 : groupQuadSlice 125 154 14 25 147 1 35 4 = true := by decide +kernel
theorem check125_1_39 : groupQuadSlice 125 154 14 25 147 1 39 5 = true := by decide +kernel
theorem check125_1_44 : groupQuadSlice 125 154 14 25 147 1 44 5 = true := by decide +kernel
theorem check125_1_49 : groupQuadSlice 125 154 14 25 147 1 49 5 = true := by decide +kernel
theorem check125_1_54 : groupQuadSlice 125 154 14 25 147 1 54 6 = true := by decide +kernel
theorem check125_1_60 : groupQuadSlice 125 154 14 25 147 1 60 6 = true := by decide +kernel
theorem check125_1_66 : groupQuadSlice 125 154 14 25 147 1 66 7 = true := by decide +kernel
theorem check125_1_73 : groupQuadSlice 125 154 14 25 147 1 73 8 = true := by decide +kernel
theorem check125_1_81 : groupQuadSlice 125 154 14 25 147 1 81 9 = true := by decide +kernel
theorem check125_1_90 : groupQuadSlice 125 154 14 25 147 1 90 11 = true := by decide +kernel
theorem check125_1_101 : groupQuadSlice 125 154 14 25 147 1 101 16 = true := by decide +kernel
theorem check125_1_117 : groupQuadSlice 125 154 14 25 147 1 117 24 = true := by decide +kernel

end DualQuad
