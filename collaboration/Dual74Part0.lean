import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_0 : groupQuadRect 74 94 15 37 87 0 = true := by decide +kernel
theorem check74_3 : groupQuadRect 74 94 15 37 87 3 = true := by decide +kernel
theorem check74_6 : groupQuadRect 74 94 15 37 87 6 = true := by decide +kernel
theorem check74_9 : groupQuadRect 74 94 15 37 87 9 = true := by decide +kernel
theorem check74_12 : groupQuadRect 74 94 15 37 87 12 = true := by decide +kernel
theorem check74_15 : groupQuadRect 74 94 15 37 87 15 = true := by decide +kernel
theorem check74_18 : groupQuadRect 74 94 15 37 87 18 = true := by decide +kernel
theorem check74_21 : groupQuadRect 74 94 15 37 87 21 = true := by decide +kernel
theorem check74_24 : groupQuadRect 74 94 15 37 87 24 = true := by decide +kernel
theorem check74_27 : groupQuadRect 74 94 15 37 87 27 = true := by decide +kernel
theorem check74_30 : groupQuadRect 74 94 15 37 87 30 = true := by decide +kernel
theorem check74_33 : groupQuadRect 74 94 15 37 87 33 = true := by decide +kernel
theorem check74_36 : groupQuadRect 74 94 15 37 87 36 = true := by decide +kernel

end DualQuad
