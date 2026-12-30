import QuadRectCheck

namespace DualQuad
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_2 : groupQuadRect 74 94 15 37 87 2 = true := by decide +kernel
theorem check74_5 : groupQuadRect 74 94 15 37 87 5 = true := by decide +kernel
theorem check74_8 : groupQuadRect 74 94 15 37 87 8 = true := by decide +kernel
theorem check74_11 : groupQuadRect 74 94 15 37 87 11 = true := by decide +kernel
theorem check74_14 : groupQuadRect 74 94 15 37 87 14 = true := by decide +kernel
theorem check74_17 : groupQuadRect 74 94 15 37 87 17 = true := by decide +kernel
theorem check74_20 : groupQuadRect 74 94 15 37 87 20 = true := by decide +kernel
theorem check74_23 : groupQuadRect 74 94 15 37 87 23 = true := by decide +kernel
theorem check74_26 : groupQuadRect 74 94 15 37 87 26 = true := by decide +kernel
theorem check74_29 : groupQuadRect 74 94 15 37 87 29 = true := by decide +kernel
theorem check74_32 : groupQuadRect 74 94 15 37 87 32 = true := by decide +kernel
theorem check74_35 : groupQuadRect 74 94 15 37 87 35 = true := by decide +kernel

end DualQuad
