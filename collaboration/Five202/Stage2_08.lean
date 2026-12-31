import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_08_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 5383 5393 = true := by decide +kernel
private theorem s2_08_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 5393 5404 = true := by decide +kernel
private theorem s2_08_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 5404 5416 = true := by decide +kernel
private theorem s2_08_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 5416 5431 = true := by decide +kernel
private theorem s2_08_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 5431 5450 = true := by decide +kernel
private theorem s2_08_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 5450 5476 = true := by decide +kernel
private theorem s2_08_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 5476 5602 = true := by decide +kernel
private theorem s2_08_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 5602 5611 = true := by decide +kernel
private theorem s2_08_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 5611 5621 = true := by decide +kernel
private theorem s2_08_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 5621 5632 = true := by decide +kernel
private theorem s2_08_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 5632 5646 = true := by decide +kernel
private theorem s2_08_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 5646 5662 = true := by decide +kernel
private theorem s2_08_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 5662 5683 = true := by decide +kernel
private theorem s2_08_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 5683 5718 = true := by decide +kernel
private theorem s2_08_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 5718 5830 = true := by decide +kernel
private theorem s2_08_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 5830 5839 = true := by decide +kernel

theorem stage2_08 : PureDone (checkStage2Pair invNat bloomL tableR) 5383 5839 :=
  ((((((((((((((((pureOfInterval s2_08_0).append (pureOfInterval s2_08_1)).append (pureOfInterval s2_08_2)).append (pureOfInterval s2_08_3)).append (pureOfInterval s2_08_4)).append (pureOfInterval s2_08_5)).append (pureOfInterval s2_08_6)).append (pureOfInterval s2_08_7)).append (pureOfInterval s2_08_8)).append (pureOfInterval s2_08_9)).append (pureOfInterval s2_08_10)).append (pureOfInterval s2_08_11)).append (pureOfInterval s2_08_12)).append (pureOfInterval s2_08_13)).append (pureOfInterval s2_08_14)).append (pureOfInterval s2_08_15))

end Five202
