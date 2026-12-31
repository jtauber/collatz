import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

theorem inv_ok : checkInv202 invNat = true := by decide +kernel
theorem cap2_206_ok : checkCap2_206 invNat = true := by decide +kernel
theorem bound_case01_ok : checkBoundary01 invNat = true := by decide +kernel
private theorem bound_case2_0 : pureInterval (checkBoundary2Pair invNat) 0 1725 = true := by decide +kernel
private theorem bound_case2_1 : pureInterval (checkBoundary2Pair invNat) 1725 3451 = true := by decide +kernel
private theorem bound_case2_2 : pureInterval (checkBoundary2Pair invNat) 3451 5176 = true := by decide +kernel
private theorem bound_case2_3 : pureInterval (checkBoundary2Pair invNat) 5176 6902 = true := by decide +kernel
private theorem bound_case2_4 : pureInterval (checkBoundary2Pair invNat) 6902 8627 = true := by decide +kernel
private theorem bound_case2_5 : pureInterval (checkBoundary2Pair invNat) 8627 10353 = true := by decide +kernel
theorem bound_case2_ok : PureDone (checkBoundary2Pair invNat) 0 10353 :=
  ((((((pureOfInterval bound_case2_0).append (pureOfInterval bound_case2_1)).append (pureOfInterval bound_case2_2)).append (pureOfInterval bound_case2_3)).append (pureOfInterval bound_case2_4)).append (pureOfInterval bound_case2_5))
theorem r_caseAB_ok : checkRCaseAB invNat bloomL tableR = true := by decide +kernel

end Five202
