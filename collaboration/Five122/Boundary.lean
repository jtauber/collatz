import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

theorem inv_ok : checkInv5 invNat = true := by decide +kernel
theorem cap2_125_ok : checkCap2_125 invNat = true := by decide +kernel
theorem bound_case01_ok : checkBoundary01 invNat = true := by decide +kernel
theorem bound_case2_a : pureInterval (checkBoundary2Pair invNat) 0 800 = true := by decide +kernel
theorem bound_case2_b : pureInterval (checkBoundary2Pair invNat) 800 1800 = true := by decide +kernel
theorem bound_case2_c : pureInterval (checkBoundary2Pair invNat) 1800 3813 = true := by decide +kernel
theorem bound_case2_ok : PureDone (checkBoundary2Pair invNat) 0 3813 :=
  ((pureOfInterval bound_case2_a).append (pureOfInterval bound_case2_b)).append (pureOfInterval bound_case2_c)
theorem r_caseAB_ok : checkRCaseAB invNat bloomL tableR = true := by decide +kernel

end Five122
