import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_11 : groupQuadRect 74 90 20 74 87 11 = true := by decide +kernel
theorem check74_23 : groupQuadRect 74 90 20 74 87 23 = true := by decide +kernel
theorem check74_35 : groupQuadRect 74 90 20 74 87 35 = true := by decide +kernel
theorem check74_47 : groupQuadRect 74 90 20 74 87 47 = true := by decide +kernel
theorem check74_59 : groupQuadRect 74 90 20 74 87 59 = true := by decide +kernel
theorem check74_71 : groupQuadRect 74 90 20 74 87 71 = true := by decide +kernel

end Local74
