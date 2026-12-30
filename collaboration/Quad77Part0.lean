import QuadRectCheck

namespace Quad77
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 320000000
set_option maxRecDepth 20000

theorem check0 : groupQuadRect 77 98 15 26 87 0 = true := by decide +kernel
theorem check3 : groupQuadRect 77 98 15 26 87 3 = true := by decide +kernel
theorem check6 : groupQuadRect 77 98 15 26 87 6 = true := by decide +kernel
theorem check9 : groupQuadRect 77 98 15 26 87 9 = true := by decide +kernel
theorem check12 : groupQuadRect 77 98 15 26 87 12 = true := by decide +kernel
theorem check15 : groupQuadRect 77 98 15 26 87 15 = true := by decide +kernel
theorem check18 : groupQuadRect 77 98 15 26 87 18 = true := by decide +kernel
theorem check21 : groupQuadRect 77 98 15 26 87 21 = true := by decide +kernel
theorem check24 : groupQuadRect 77 98 15 26 87 24 = true := by decide +kernel

end Quad77
