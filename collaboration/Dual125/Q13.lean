import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_13_1 : groupQuadSlice 125 154 14 25 147 13 1 27 = true := by decide +kernel
theorem check125_13_28 : groupQuadSlice 125 154 14 25 147 13 28 45 = true := by decide +kernel
theorem check125_13_73 : groupQuadSlice 125 154 14 25 147 13 73 8 = true := by decide +kernel

end DualQuad
