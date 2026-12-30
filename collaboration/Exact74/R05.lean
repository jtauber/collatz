import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_5 : groupQuadRect 74 90 20 74 87 5 = true := by decide +kernel
theorem check74_17 : groupQuadRect 74 90 20 74 87 17 = true := by decide +kernel
theorem check74_29 : groupQuadRect 74 90 20 74 87 29 = true := by decide +kernel
theorem check74_41 : groupQuadRect 74 90 20 74 87 41 = true := by decide +kernel
theorem check74_53 : groupQuadRect 74 90 20 74 87 53 = true := by decide +kernel
theorem check74_65 : groupQuadRect 74 90 20 74 87 65 = true := by decide +kernel

end Local74
