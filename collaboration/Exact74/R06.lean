import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_6 : groupQuadRect 74 90 20 74 87 6 = true := by decide +kernel
theorem check74_18 : groupQuadRect 74 90 20 74 87 18 = true := by decide +kernel
theorem check74_30 : groupQuadRect 74 90 20 74 87 30 = true := by decide +kernel
theorem check74_42 : groupQuadRect 74 90 20 74 87 42 = true := by decide +kernel
theorem check74_54 : groupQuadRect 74 90 20 74 87 54 = true := by decide +kernel
theorem check74_66 : groupQuadRect 74 90 20 74 87 66 = true := by decide +kernel

end Local74
