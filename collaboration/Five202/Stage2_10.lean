import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_10_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 6301 6315 = true := by decide +kernel
private theorem s2_10_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 6315 6331 = true := by decide +kernel
private theorem s2_10_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 6331 6352 = true := by decide +kernel
private theorem s2_10_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 6352 6387 = true := by decide +kernel
private theorem s2_10_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 6387 6502 = true := by decide +kernel
private theorem s2_10_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 6502 6512 = true := by decide +kernel
private theorem s2_10_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 6512 6523 = true := by decide +kernel
private theorem s2_10_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 6523 6536 = true := by decide +kernel
private theorem s2_10_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 6536 6552 = true := by decide +kernel
private theorem s2_10_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 6552 6573 = true := by decide +kernel
private theorem s2_10_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 6573 6605 = true := by decide +kernel
private theorem s2_10_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 6605 6725 = true := by decide +kernel
private theorem s2_10_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 6725 6735 = true := by decide +kernel
private theorem s2_10_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 6735 6746 = true := by decide +kernel
private theorem s2_10_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 6746 6760 = true := by decide +kernel
private theorem s2_10_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 6760 6775 = true := by decide +kernel

theorem stage2_10 : PureDone (checkStage2Pair invNat bloomL tableR) 6301 6775 :=
  ((((((((((((((((pureOfInterval s2_10_0).append (pureOfInterval s2_10_1)).append (pureOfInterval s2_10_2)).append (pureOfInterval s2_10_3)).append (pureOfInterval s2_10_4)).append (pureOfInterval s2_10_5)).append (pureOfInterval s2_10_6)).append (pureOfInterval s2_10_7)).append (pureOfInterval s2_10_8)).append (pureOfInterval s2_10_9)).append (pureOfInterval s2_10_10)).append (pureOfInterval s2_10_11)).append (pureOfInterval s2_10_12)).append (pureOfInterval s2_10_13)).append (pureOfInterval s2_10_14)).append (pureOfInterval s2_10_15))

end Five202
