import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_11_1 : groupQuadSlice 125 154 14 25 147 11 1 17 = true := by decide +kernel
theorem check125_11_18 : groupQuadSlice 125 154 14 25 147 11 18 22 = true := by decide +kernel
theorem check125_11_40 : groupQuadSlice 125 154 14 25 147 11 40 35 = true := by decide +kernel
theorem check125_11_75 : groupQuadSlice 125 154 14 25 147 11 75 16 = true := by decide +kernel

end DualQuad
