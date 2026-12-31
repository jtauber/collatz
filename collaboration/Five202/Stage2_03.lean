import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_03_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 3172 3185 = true := by decide +kernel
private theorem s2_03_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 3185 3199 = true := by decide +kernel
private theorem s2_03_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 3199 3217 = true := by decide +kernel
private theorem s2_03_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 3217 3242 = true := by decide +kernel
private theorem s2_03_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 3242 3298 = true := by decide +kernel
private theorem s2_03_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 3298 3369 = true := by decide +kernel
private theorem s2_03_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 3369 3378 = true := by decide +kernel
private theorem s2_03_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 3378 3388 = true := by decide +kernel
private theorem s2_03_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 3388 3399 = true := by decide +kernel
private theorem s2_03_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 3399 3411 = true := by decide +kernel
private theorem s2_03_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 3411 3426 = true := by decide +kernel
private theorem s2_03_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 3426 3446 = true := by decide +kernel
private theorem s2_03_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 3446 3474 = true := by decide +kernel
private theorem s2_03_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 3474 3587 = true := by decide +kernel
private theorem s2_03_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 3587 3595 = true := by decide +kernel
private theorem s2_03_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 3595 3604 = true := by decide +kernel

theorem stage2_03 : PureDone (checkStage2Pair invNat bloomL tableR) 3172 3604 :=
  ((((((((((((((((pureOfInterval s2_03_0).append (pureOfInterval s2_03_1)).append (pureOfInterval s2_03_2)).append (pureOfInterval s2_03_3)).append (pureOfInterval s2_03_4)).append (pureOfInterval s2_03_5)).append (pureOfInterval s2_03_6)).append (pureOfInterval s2_03_7)).append (pureOfInterval s2_03_8)).append (pureOfInterval s2_03_9)).append (pureOfInterval s2_03_10)).append (pureOfInterval s2_03_11)).append (pureOfInterval s2_03_12)).append (pureOfInterval s2_03_13)).append (pureOfInterval s2_03_14)).append (pureOfInterval s2_03_15))

end Five202
