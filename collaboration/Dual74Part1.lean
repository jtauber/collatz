import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_1 : groupQuadRect 74 94 15 37 87 1 = true := by decide +kernel
theorem check74_4 : groupQuadRect 74 94 15 37 87 4 = true := by decide +kernel
theorem check74_7 : groupQuadRect 74 94 15 37 87 7 = true := by decide +kernel
theorem check74_10 : groupQuadRect 74 94 15 37 87 10 = true := by decide +kernel
theorem check74_13 : groupQuadRect 74 94 15 37 87 13 = true := by decide +kernel
theorem check74_16 : groupQuadRect 74 94 15 37 87 16 = true := by decide +kernel
theorem check74_19 : groupQuadRect 74 94 15 37 87 19 = true := by decide +kernel
theorem check74_22 : groupQuadRect 74 94 15 37 87 22 = true := by decide +kernel
theorem check74_25 : groupQuadRect 74 94 15 37 87 25 = true := by decide +kernel
theorem check74_28 : groupQuadRect 74 94 15 37 87 28 = true := by decide +kernel
theorem check74_31 : groupQuadRect 74 94 15 37 87 31 = true := by decide +kernel
theorem check74_34 : groupQuadRect 74 94 15 37 87 34 = true := by decide +kernel

end DualQuad
