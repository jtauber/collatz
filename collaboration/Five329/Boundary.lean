import Five329.Data

namespace Five329
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

theorem inv_ok : checkInv329 invNat = true := by decide +kernel
theorem cap2_333_ok : checkCap2_333 invNat = true := by decide +kernel
theorem bound_case01_ok : checkBoundary01 invNat = true := by decide +kernel
private theorem bound_case2_0 : pureInterval (checkBoundary2Pair invNat) 0 2282 = true := by decide +kernel
private theorem bound_case2_1 : pureInterval (checkBoundary2Pair invNat) 2282 4565 = true := by decide +kernel
private theorem bound_case2_2 : pureInterval (checkBoundary2Pair invNat) 4565 6847 = true := by decide +kernel
private theorem bound_case2_3 : pureInterval (checkBoundary2Pair invNat) 6847 9130 = true := by decide +kernel
private theorem bound_case2_4 : pureInterval (checkBoundary2Pair invNat) 9130 11412 = true := by decide +kernel
private theorem bound_case2_5 : pureInterval (checkBoundary2Pair invNat) 11412 13695 = true := by decide +kernel
private theorem bound_case2_6 : pureInterval (checkBoundary2Pair invNat) 13695 15977 = true := by decide +kernel
private theorem bound_case2_7 : pureInterval (checkBoundary2Pair invNat) 15977 18260 = true := by decide +kernel
private theorem bound_case2_8 : pureInterval (checkBoundary2Pair invNat) 18260 20542 = true := by decide +kernel
private theorem bound_case2_9 : pureInterval (checkBoundary2Pair invNat) 20542 22825 = true := by decide +kernel
private theorem bound_case2_10 : pureInterval (checkBoundary2Pair invNat) 22825 25107 = true := by decide +kernel
private theorem bound_case2_11 : pureInterval (checkBoundary2Pair invNat) 25107 27390 = true := by decide +kernel
theorem bound_case2_ok : PureDone (checkBoundary2Pair invNat) 0 27390 :=
  ((((((((((((pureOfInterval bound_case2_0).append (pureOfInterval bound_case2_1)).append (pureOfInterval bound_case2_2)).append (pureOfInterval bound_case2_3)).append (pureOfInterval bound_case2_4)).append (pureOfInterval bound_case2_5)).append (pureOfInterval bound_case2_6)).append (pureOfInterval bound_case2_7)).append (pureOfInterval bound_case2_8)).append (pureOfInterval bound_case2_9)).append (pureOfInterval bound_case2_10)).append (pureOfInterval bound_case2_11))
theorem r_caseAB_ok : checkRCaseAB invNat bloomL tableR = true := by decide +kernel

end Five329
