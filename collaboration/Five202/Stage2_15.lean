import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_15_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 9004 9025 = true := by decide +kernel
private theorem s2_15_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 9025 9057 = true := by decide +kernel
private theorem s2_15_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 9057 9189 = true := by decide +kernel
private theorem s2_15_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 9189 9201 = true := by decide +kernel
private theorem s2_15_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 9201 9214 = true := by decide +kernel
private theorem s2_15_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 9214 9230 = true := by decide +kernel
private theorem s2_15_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 9230 9252 = true := by decide +kernel
private theorem s2_15_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 9252 9287 = true := by decide +kernel
private theorem s2_15_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 9287 9415 = true := by decide +kernel
private theorem s2_15_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 9415 9427 = true := by decide +kernel
private theorem s2_15_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 9427 9441 = true := by decide +kernel
private theorem s2_15_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 9441 9458 = true := by decide +kernel
private theorem s2_15_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 9458 9482 = true := by decide +kernel
private theorem s2_15_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 9482 9527 = true := by decide +kernel
private theorem s2_15_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 9527 9642 = true := by decide +kernel
private theorem s2_15_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 9642 9654 = true := by decide +kernel

theorem stage2_15 : PureDone (checkStage2Pair invNat bloomL tableR) 9004 9654 :=
  ((((((((((((((((pureOfInterval s2_15_0).append (pureOfInterval s2_15_1)).append (pureOfInterval s2_15_2)).append (pureOfInterval s2_15_3)).append (pureOfInterval s2_15_4)).append (pureOfInterval s2_15_5)).append (pureOfInterval s2_15_6)).append (pureOfInterval s2_15_7)).append (pureOfInterval s2_15_8)).append (pureOfInterval s2_15_9)).append (pureOfInterval s2_15_10)).append (pureOfInterval s2_15_11)).append (pureOfInterval s2_15_12)).append (pureOfInterval s2_15_13)).append (pureOfInterval s2_15_14)).append (pureOfInterval s2_15_15))

end Five202
