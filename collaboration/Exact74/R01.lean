import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_1 : groupQuadRect 74 90 20 74 87 1 = true := by decide +kernel
theorem check74_13 : groupQuadRect 74 90 20 74 87 13 = true := by decide +kernel
theorem check74_25 : groupQuadRect 74 90 20 74 87 25 = true := by decide +kernel
theorem check74_37 : groupQuadRect 74 90 20 74 87 37 = true := by decide +kernel
theorem check74_49 : groupQuadRect 74 90 20 74 87 49 = true := by decide +kernel
theorem check74_61 : groupQuadRect 74 90 20 74 87 61 = true := by decide +kernel
theorem check74_73 : groupQuadRect 74 90 20 74 87 73 = true := by decide +kernel

end Local74
