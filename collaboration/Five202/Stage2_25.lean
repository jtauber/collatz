import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_25_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 17116 17264 = true := by decide +kernel
private theorem s2_25_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 17264 17288 = true := by decide +kernel
private theorem s2_25_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 17288 17337 = true := by decide +kernel
private theorem s2_25_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 17337 17488 = true := by decide +kernel
private theorem s2_25_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 17488 17513 = true := by decide +kernel
private theorem s2_25_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 17513 17564 = true := by decide +kernel
private theorem s2_25_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 17564 17713 = true := by decide +kernel
private theorem s2_25_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 17713 17739 = true := by decide +kernel
private theorem s2_25_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 17739 17803 = true := by decide +kernel
private theorem s2_25_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 17803 17940 = true := by decide +kernel
private theorem s2_25_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 17940 17967 = true := by decide +kernel
private theorem s2_25_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 17967 18147 = true := by decide +kernel
private theorem s2_25_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 18147 18168 = true := by decide +kernel
private theorem s2_25_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 18168 18199 = true := by decide +kernel
private theorem s2_25_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 18199 18375 = true := by decide +kernel
private theorem s2_25_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 18375 18397 = true := by decide +kernel

theorem stage2_25 : PureDone (checkStage2Pair invNat bloomL tableR) 17116 18397 :=
  ((((((((((((((((pureOfInterval s2_25_0).append (pureOfInterval s2_25_1)).append (pureOfInterval s2_25_2)).append (pureOfInterval s2_25_3)).append (pureOfInterval s2_25_4)).append (pureOfInterval s2_25_5)).append (pureOfInterval s2_25_6)).append (pureOfInterval s2_25_7)).append (pureOfInterval s2_25_8)).append (pureOfInterval s2_25_9)).append (pureOfInterval s2_25_10)).append (pureOfInterval s2_25_11)).append (pureOfInterval s2_25_12)).append (pureOfInterval s2_25_13)).append (pureOfInterval s2_25_14)).append (pureOfInterval s2_25_15))

end Five202
