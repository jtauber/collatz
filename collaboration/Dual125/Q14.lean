import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_14_1 : groupQuadSlice 125 154 14 25 147 14 1 34 = true := by decide +kernel
theorem check125_14_35 : groupQuadSlice 125 154 14 25 147 14 35 41 = true := by decide +kernel

end DualQuad
