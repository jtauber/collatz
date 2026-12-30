import QuadRectCheck

namespace Quad77
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 320000000
set_option maxRecDepth 20000

theorem check2 : groupQuadRect 77 98 15 26 87 2 = true := by decide +kernel
theorem check5 : groupQuadRect 77 98 15 26 87 5 = true := by decide +kernel
theorem check8 : groupQuadRect 77 98 15 26 87 8 = true := by decide +kernel
theorem check11 : groupQuadRect 77 98 15 26 87 11 = true := by decide +kernel
theorem check14 : groupQuadRect 77 98 15 26 87 14 = true := by decide +kernel
theorem check17 : groupQuadRect 77 98 15 26 87 17 = true := by decide +kernel
theorem check20 : groupQuadRect 77 98 15 26 87 20 = true := by decide +kernel
theorem check23 : groupQuadRect 77 98 15 26 87 23 = true := by decide +kernel

end Quad77
