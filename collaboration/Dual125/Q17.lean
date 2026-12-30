import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check125_20 : groupQuadRect 125 154 14 25 147 20 = true := by decide +kernel

theorem check125_21 : groupQuadRect 125 154 14 25 147 21 = true := by decide +kernel

theorem check125_22 : groupQuadRect 125 154 14 25 147 22 = true := by decide +kernel

theorem check125_23 : groupQuadRect 125 154 14 25 147 23 = true := by decide +kernel

theorem check125_24 : groupQuadRect 125 154 14 25 147 24 = true := by decide +kernel

end DualQuad
