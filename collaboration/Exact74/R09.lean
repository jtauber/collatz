import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_9 : groupQuadRect 74 90 20 74 87 9 = true := by decide +kernel
theorem check74_21 : groupQuadRect 74 90 20 74 87 21 = true := by decide +kernel
theorem check74_33 : groupQuadRect 74 90 20 74 87 33 = true := by decide +kernel
theorem check74_45 : groupQuadRect 74 90 20 74 87 45 = true := by decide +kernel
theorem check74_57 : groupQuadRect 74 90 20 74 87 57 = true := by decide +kernel
theorem check74_69 : groupQuadRect 74 90 20 74 87 69 = true := by decide +kernel

end Local74
