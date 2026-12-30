import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_0 : groupQuadRect 74 90 20 74 87 0 = true := by decide +kernel
theorem check74_12 : groupQuadRect 74 90 20 74 87 12 = true := by decide +kernel
theorem check74_24 : groupQuadRect 74 90 20 74 87 24 = true := by decide +kernel
theorem check74_36 : groupQuadRect 74 90 20 74 87 36 = true := by decide +kernel
theorem check74_48 : groupQuadRect 74 90 20 74 87 48 = true := by decide +kernel
theorem check74_60 : groupQuadRect 74 90 20 74 87 60 = true := by decide +kernel
theorem check74_72 : groupQuadRect 74 90 20 74 87 72 = true := by decide +kernel

end Local74
