import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_01_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 2333 2364 = true := by decide +kernel
private theorem s2_01_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 2364 2471 = true := by decide +kernel
private theorem s2_01_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 2471 2479 = true := by decide +kernel
private theorem s2_01_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 2479 2488 = true := by decide +kernel
private theorem s2_01_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 2488 2498 = true := by decide +kernel
private theorem s2_01_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 2498 2510 = true := by decide +kernel
private theorem s2_01_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 2510 2523 = true := by decide +kernel
private theorem s2_01_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 2523 2539 = true := by decide +kernel
private theorem s2_01_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 2539 2560 = true := by decide +kernel
private theorem s2_01_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 2560 2594 = true := by decide +kernel
private theorem s2_01_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 2594 2695 = true := by decide +kernel
private theorem s2_01_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 2695 2704 = true := by decide +kernel
private theorem s2_01_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 2704 2713 = true := by decide +kernel
private theorem s2_01_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 2713 2723 = true := by decide +kernel
private theorem s2_01_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 2723 2735 = true := by decide +kernel
private theorem s2_01_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 2735 2748 = true := by decide +kernel

theorem stage2_01 : PureDone (checkStage2Pair invNat bloomL tableR) 2333 2748 :=
  ((((((((((((((((pureOfInterval s2_01_0).append (pureOfInterval s2_01_1)).append (pureOfInterval s2_01_2)).append (pureOfInterval s2_01_3)).append (pureOfInterval s2_01_4)).append (pureOfInterval s2_01_5)).append (pureOfInterval s2_01_6)).append (pureOfInterval s2_01_7)).append (pureOfInterval s2_01_8)).append (pureOfInterval s2_01_9)).append (pureOfInterval s2_01_10)).append (pureOfInterval s2_01_11)).append (pureOfInterval s2_01_12)).append (pureOfInterval s2_01_13)).append (pureOfInterval s2_01_14)).append (pureOfInterval s2_01_15))

end Five202
