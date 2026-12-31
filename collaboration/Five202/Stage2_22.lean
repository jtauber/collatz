import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_22_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 14130 14150 = true := by decide +kernel
private theorem s2_22_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 14150 14178 = true := by decide +kernel
private theorem s2_22_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 14178 14340 = true := by decide +kernel
private theorem s2_22_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 14340 14355 = true := by decide +kernel
private theorem s2_22_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 14355 14375 = true := by decide +kernel
private theorem s2_22_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 14375 14405 = true := by decide +kernel
private theorem s2_22_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 14405 14565 = true := by decide +kernel
private theorem s2_22_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 14565 14581 = true := by decide +kernel
private theorem s2_22_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 14581 14602 = true := by decide +kernel
private theorem s2_22_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 14602 14635 = true := by decide +kernel
private theorem s2_22_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 14635 14791 = true := by decide +kernel
private theorem s2_22_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 14791 14808 = true := by decide +kernel
private theorem s2_22_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 14808 14831 = true := by decide +kernel
private theorem s2_22_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 14831 14871 = true := by decide +kernel
private theorem s2_22_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 14871 15019 = true := by decide +kernel
private theorem s2_22_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 15019 15037 = true := by decide +kernel

theorem stage2_22 : PureDone (checkStage2Pair invNat bloomL tableR) 14130 15037 :=
  ((((((((((((((((pureOfInterval s2_22_0).append (pureOfInterval s2_22_1)).append (pureOfInterval s2_22_2)).append (pureOfInterval s2_22_3)).append (pureOfInterval s2_22_4)).append (pureOfInterval s2_22_5)).append (pureOfInterval s2_22_6)).append (pureOfInterval s2_22_7)).append (pureOfInterval s2_22_8)).append (pureOfInterval s2_22_9)).append (pureOfInterval s2_22_10)).append (pureOfInterval s2_22_11)).append (pureOfInterval s2_22_12)).append (pureOfInterval s2_22_13)).append (pureOfInterval s2_22_14)).append (pureOfInterval s2_22_15))

end Five202
