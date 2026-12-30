import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_3 : groupQuadRect 74 90 20 74 87 3 = true := by decide +kernel
theorem check74_15 : groupQuadRect 74 90 20 74 87 15 = true := by decide +kernel
theorem check74_27 : groupQuadRect 74 90 20 74 87 27 = true := by decide +kernel
theorem check74_39 : groupQuadRect 74 90 20 74 87 39 = true := by decide +kernel
theorem check74_51 : groupQuadRect 74 90 20 74 87 51 = true := by decide +kernel
theorem check74_63 : groupQuadRect 74 90 20 74 87 63 = true := by decide +kernel

end Local74
