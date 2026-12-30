import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_8 : groupQuadRect 74 90 20 74 87 8 = true := by decide +kernel
theorem check74_20 : groupQuadRect 74 90 20 74 87 20 = true := by decide +kernel
theorem check74_32 : groupQuadRect 74 90 20 74 87 32 = true := by decide +kernel
theorem check74_44 : groupQuadRect 74 90 20 74 87 44 = true := by decide +kernel
theorem check74_56 : groupQuadRect 74 90 20 74 87 56 = true := by decide +kernel
theorem check74_68 : groupQuadRect 74 90 20 74 87 68 = true := by decide +kernel

end Local74
