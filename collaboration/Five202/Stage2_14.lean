import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_14_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 8393 8518 = true := by decide +kernel
private theorem s2_14_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 8518 8530 = true := by decide +kernel
private theorem s2_14_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 8530 8543 = true := by decide +kernel
private theorem s2_14_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 8543 8558 = true := by decide +kernel
private theorem s2_14_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 8558 8579 = true := by decide +kernel
private theorem s2_14_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 8579 8610 = true := by decide +kernel
private theorem s2_14_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 8610 8741 = true := by decide +kernel
private theorem s2_14_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 8741 8752 = true := by decide +kernel
private theorem s2_14_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 8752 8765 = true := by decide +kernel
private theorem s2_14_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 8765 8781 = true := by decide +kernel
private theorem s2_14_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 8781 8801 = true := by decide +kernel
private theorem s2_14_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 8801 8831 = true := by decide +kernel
private theorem s2_14_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 8831 8964 = true := by decide +kernel
private theorem s2_14_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 8964 8976 = true := by decide +kernel
private theorem s2_14_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 8976 8989 = true := by decide +kernel
private theorem s2_14_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 8989 9004 = true := by decide +kernel

theorem stage2_14 : PureDone (checkStage2Pair invNat bloomL tableR) 8393 9004 :=
  ((((((((((((((((pureOfInterval s2_14_0).append (pureOfInterval s2_14_1)).append (pureOfInterval s2_14_2)).append (pureOfInterval s2_14_3)).append (pureOfInterval s2_14_4)).append (pureOfInterval s2_14_5)).append (pureOfInterval s2_14_6)).append (pureOfInterval s2_14_7)).append (pureOfInterval s2_14_8)).append (pureOfInterval s2_14_9)).append (pureOfInterval s2_14_10)).append (pureOfInterval s2_14_11)).append (pureOfInterval s2_14_12)).append (pureOfInterval s2_14_13)).append (pureOfInterval s2_14_14)).append (pureOfInterval s2_14_15))

end Five202
