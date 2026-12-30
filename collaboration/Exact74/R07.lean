import QuadRectCheck

namespace Local74
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 800000000
set_option maxRecDepth 30000

theorem check74_7 : groupQuadRect 74 90 20 74 87 7 = true := by decide +kernel
theorem check74_19 : groupQuadRect 74 90 20 74 87 19 = true := by decide +kernel
theorem check74_31 : groupQuadRect 74 90 20 74 87 31 = true := by decide +kernel
theorem check74_43 : groupQuadRect 74 90 20 74 87 43 = true := by decide +kernel
theorem check74_55 : groupQuadRect 74 90 20 74 87 55 = true := by decide +kernel
theorem check74_67 : groupQuadRect 74 90 20 74 87 67 = true := by decide +kernel

end Local74
