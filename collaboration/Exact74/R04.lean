import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_4 : groupQuadRect 74 90 20 74 87 4 = true := by decide +kernel
theorem check74_16 : groupQuadRect 74 90 20 74 87 16 = true := by decide +kernel
theorem check74_28 : groupQuadRect 74 90 20 74 87 28 = true := by decide +kernel
theorem check74_40 : groupQuadRect 74 90 20 74 87 40 = true := by decide +kernel
theorem check74_52 : groupQuadRect 74 90 20 74 87 52 = true := by decide +kernel
theorem check74_64 : groupQuadRect 74 90 20 74 87 64 = true := by decide +kernel

end Local74
