import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_2 : groupQuadRect 74 90 20 74 87 2 = true := by decide +kernel
theorem check74_14 : groupQuadRect 74 90 20 74 87 14 = true := by decide +kernel
theorem check74_26 : groupQuadRect 74 90 20 74 87 26 = true := by decide +kernel
theorem check74_38 : groupQuadRect 74 90 20 74 87 38 = true := by decide +kernel
theorem check74_50 : groupQuadRect 74 90 20 74 87 50 = true := by decide +kernel
theorem check74_62 : groupQuadRect 74 90 20 74 87 62 = true := by decide +kernel

end Local74
