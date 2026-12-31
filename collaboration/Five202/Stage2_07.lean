import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_07_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 4931 4941 = true := by decide +kernel
private theorem s2_07_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 4941 4951 = true := by decide +kernel
private theorem s2_07_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 4951 4962 = true := by decide +kernel
private theorem s2_07_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 4962 4975 = true := by decide +kernel
private theorem s2_07_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 4975 4991 = true := by decide +kernel
private theorem s2_07_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 4991 5012 = true := by decide +kernel
private theorem s2_07_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 5012 5045 = true := by decide +kernel
private theorem s2_07_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 5045 5157 = true := by decide +kernel
private theorem s2_07_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 5157 5166 = true := by decide +kernel
private theorem s2_07_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 5166 5177 = true := by decide +kernel
private theorem s2_07_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 5177 5189 = true := by decide +kernel
private theorem s2_07_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 5189 5202 = true := by decide +kernel
private theorem s2_07_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 5202 5219 = true := by decide +kernel
private theorem s2_07_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 5219 5242 = true := by decide +kernel
private theorem s2_07_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 5242 5283 = true := by decide +kernel
private theorem s2_07_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 5283 5383 = true := by decide +kernel

theorem stage2_07 : PureDone (checkStage2Pair invNat bloomL tableR) 4931 5383 :=
  ((((((((((((((((pureOfInterval s2_07_0).append (pureOfInterval s2_07_1)).append (pureOfInterval s2_07_2)).append (pureOfInterval s2_07_3)).append (pureOfInterval s2_07_4)).append (pureOfInterval s2_07_5)).append (pureOfInterval s2_07_6)).append (pureOfInterval s2_07_7)).append (pureOfInterval s2_07_8)).append (pureOfInterval s2_07_9)).append (pureOfInterval s2_07_10)).append (pureOfInterval s2_07_11)).append (pureOfInterval s2_07_12)).append (pureOfInterval s2_07_13)).append (pureOfInterval s2_07_14)).append (pureOfInterval s2_07_15))

end Five202
