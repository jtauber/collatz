import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_26_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 18397 18436 = true := by decide +kernel
private theorem s2_26_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 18436 18605 = true := by decide +kernel
private theorem s2_26_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 18605 18630 = true := by decide +kernel
private theorem s2_26_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 18630 18693 = true := by decide +kernel
private theorem s2_26_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 18693 18837 = true := by decide +kernel
private theorem s2_26_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 18837 18868 = true := by decide +kernel
private theorem s2_26_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 18868 19048 = true := by decide +kernel
private theorem s2_26_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 19048 19071 = true := by decide +kernel
private theorem s2_26_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 19071 19118 = true := by decide +kernel
private theorem s2_26_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 19118 19281 = true := by decide +kernel
private theorem s2_26_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 19281 19312 = true := by decide +kernel
private theorem s2_26_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 19312 19495 = true := by decide +kernel
private theorem s2_26_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 19495 19519 = true := by decide +kernel
private theorem s2_26_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 19519 19570 = true := by decide +kernel
private theorem s2_26_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 19570 19732 = true := by decide +kernel
private theorem s2_26_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 19732 19765 = true := by decide +kernel

theorem stage2_26 : PureDone (checkStage2Pair invNat bloomL tableR) 18397 19765 :=
  ((((((((((((((((pureOfInterval s2_26_0).append (pureOfInterval s2_26_1)).append (pureOfInterval s2_26_2)).append (pureOfInterval s2_26_3)).append (pureOfInterval s2_26_4)).append (pureOfInterval s2_26_5)).append (pureOfInterval s2_26_6)).append (pureOfInterval s2_26_7)).append (pureOfInterval s2_26_8)).append (pureOfInterval s2_26_9)).append (pureOfInterval s2_26_10)).append (pureOfInterval s2_26_11)).append (pureOfInterval s2_26_12)).append (pureOfInterval s2_26_13)).append (pureOfInterval s2_26_14)).append (pureOfInterval s2_26_15))

end Five202
