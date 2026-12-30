import QuadRectCheck

namespace Quad77
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 320000000
set_option maxRecDepth 20000

theorem check1 : groupQuadRect 77 98 15 26 87 1 = true := by decide +kernel
theorem check4 : groupQuadRect 77 98 15 26 87 4 = true := by decide +kernel
theorem check7 : groupQuadRect 77 98 15 26 87 7 = true := by decide +kernel
theorem check10 : groupQuadRect 77 98 15 26 87 10 = true := by decide +kernel
theorem check13 : groupQuadRect 77 98 15 26 87 13 = true := by decide +kernel
theorem check16 : groupQuadRect 77 98 15 26 87 16 = true := by decide +kernel
theorem check19 : groupQuadRect 77 98 15 26 87 19 = true := by decide +kernel
theorem check22 : groupQuadRect 77 98 15 26 87 22 = true := by decide +kernel
theorem check25 : groupQuadRect 77 98 15 26 87 25 = true := by decide +kernel

end Quad77
