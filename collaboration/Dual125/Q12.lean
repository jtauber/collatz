import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_12_1 : groupQuadSlice 125 154 14 25 147 12 1 21 = true := by decide +kernel
theorem check125_12_22 : groupQuadSlice 125 154 14 25 147 12 22 30 = true := by decide +kernel
theorem check125_12_52 : groupQuadSlice 125 154 14 25 147 12 52 34 = true := by decide +kernel

end DualQuad
