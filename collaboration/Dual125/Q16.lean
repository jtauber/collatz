import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_16_1 : groupQuadSlice 125 154 14 25 147 16 1 58 = true := by decide +kernel
theorem check125_16_59 : groupQuadSlice 125 154 14 25 147 16 59 7 = true := by decide +kernel

theorem check125_17 : groupQuadRect 125 154 14 25 147 17 = true := by decide +kernel

theorem check125_18 : groupQuadRect 125 154 14 25 147 18 = true := by decide +kernel

theorem check125_19 : groupQuadRect 125 154 14 25 147 19 = true := by decide +kernel

end DualQuad
