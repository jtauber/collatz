import QuadRectCheck

namespace Quad43
open QuadRect
set_option Elab.async false
set_option maxHeartbeats 320000000
set_option maxRecDepth 20000

def test := groupQuadRect 43 60 14 43 53

theorem check0 : test 0 = true := by decide +kernel
theorem check1 : test 1 = true := by decide +kernel
theorem check2 : test 2 = true := by decide +kernel
theorem check3 : test 3 = true := by decide +kernel
theorem check4 : test 4 = true := by decide +kernel
theorem check5 : test 5 = true := by decide +kernel
theorem check6 : test 6 = true := by decide +kernel
theorem check7 : test 7 = true := by decide +kernel
theorem check8 : test 8 = true := by decide +kernel
theorem check9 : test 9 = true := by decide +kernel
theorem check10 : test 10 = true := by decide +kernel
theorem check11 : test 11 = true := by decide +kernel
theorem check12 : test 12 = true := by decide +kernel
theorem check13 : test 13 = true := by decide +kernel
theorem check14 : test 14 = true := by decide +kernel
theorem check15 : test 15 = true := by decide +kernel
theorem check16 : test 16 = true := by decide +kernel
theorem check17 : test 17 = true := by decide +kernel
theorem check18 : test 18 = true := by decide +kernel
theorem check19 : test 19 = true := by decide +kernel
theorem check20 : test 20 = true := by decide +kernel
theorem check21 : test 21 = true := by decide +kernel
theorem check22 : test 22 = true := by decide +kernel
theorem check23 : test 23 = true := by decide +kernel
theorem check24 : test 24 = true := by decide +kernel
theorem check25 : test 25 = true := by decide +kernel
theorem check26 : test 26 = true := by decide +kernel
theorem check27 : test 27 = true := by decide +kernel
theorem check28 : test 28 = true := by decide +kernel
theorem check29 : test 29 = true := by decide +kernel
theorem check30 : test 30 = true := by decide +kernel
theorem check31 : test 31 = true := by decide +kernel
theorem check32 : test 32 = true := by decide +kernel
theorem check33 : test 33 = true := by decide +kernel
theorem check34 : test 34 = true := by decide +kernel
theorem check35 : test 35 = true := by decide +kernel
theorem check36 : test 36 = true := by decide +kernel
theorem check37 : test 37 = true := by decide +kernel
theorem check38 : test 38 = true := by decide +kernel
theorem check39 : test 39 = true := by decide +kernel
theorem check40 : test 40 = true := by decide +kernel
theorem check41 : test 41 = true := by decide +kernel
theorem check42 : test 42 = true := by decide +kernel

end Quad43
