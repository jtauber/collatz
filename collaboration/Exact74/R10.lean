import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_10 : groupQuadRect 74 90 20 74 87 10 = true := by decide +kernel
theorem check74_22 : groupQuadRect 74 90 20 74 87 22 = true := by decide +kernel
theorem check74_34 : groupQuadRect 74 90 20 74 87 34 = true := by decide +kernel
theorem check74_46 : groupQuadRect 74 90 20 74 87 46 = true := by decide +kernel
theorem check74_58 : groupQuadRect 74 90 20 74 87 58 = true := by decide +kernel
theorem check74_70 : groupQuadRect 74 90 20 74 87 70 = true := by decide +kernel

end Local74
