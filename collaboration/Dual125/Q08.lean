import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_8_1 : groupQuadSlice 125 154 14 25 147 8 1 9 = true := by decide +kernel
theorem check125_8_10 : groupQuadSlice 125 154 14 25 147 8 10 11 = true := by decide +kernel
theorem check125_8_21 : groupQuadSlice 125 154 14 25 147 8 21 12 = true := by decide +kernel
theorem check125_8_33 : groupQuadSlice 125 154 14 25 147 8 33 15 = true := by decide +kernel
theorem check125_8_48 : groupQuadSlice 125 154 14 25 147 8 48 20 = true := by decide +kernel
theorem check125_8_68 : groupQuadSlice 125 154 14 25 147 8 68 34 = true := by decide +kernel
theorem check125_8_102 : groupQuadSlice 125 154 14 25 147 8 102 4 = true := by decide +kernel

end DualQuad
