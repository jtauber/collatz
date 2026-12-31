import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_16_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 9654 9669 = true := by decide +kernel
private theorem s2_16_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 9669 9688 = true := by decide +kernel
private theorem s2_16_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 9688 9716 = true := by decide +kernel
private theorem s2_16_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 9716 9858 = true := by decide +kernel
private theorem s2_16_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 9858 9870 = true := by decide +kernel
private theorem s2_16_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 9870 9883 = true := by decide +kernel
private theorem s2_16_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 9883 9900 = true := by decide +kernel
private theorem s2_16_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 9900 9921 = true := by decide +kernel
private theorem s2_16_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 9921 9957 = true := by decide +kernel
private theorem s2_16_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 9957 10087 = true := by decide +kernel
private theorem s2_16_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 10087 10100 = true := by decide +kernel
private theorem s2_16_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 10100 10114 = true := by decide +kernel
private theorem s2_16_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 10114 10133 = true := by decide +kernel
private theorem s2_16_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 10133 10159 = true := by decide +kernel
private theorem s2_16_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 10159 10306 = true := by decide +kernel
private theorem s2_16_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 10306 10317 = true := by decide +kernel

theorem stage2_16 : PureDone (checkStage2Pair invNat bloomL tableR) 9654 10317 :=
  ((((((((((((((((pureOfInterval s2_16_0).append (pureOfInterval s2_16_1)).append (pureOfInterval s2_16_2)).append (pureOfInterval s2_16_3)).append (pureOfInterval s2_16_4)).append (pureOfInterval s2_16_5)).append (pureOfInterval s2_16_6)).append (pureOfInterval s2_16_7)).append (pureOfInterval s2_16_8)).append (pureOfInterval s2_16_9)).append (pureOfInterval s2_16_10)).append (pureOfInterval s2_16_11)).append (pureOfInterval s2_16_12)).append (pureOfInterval s2_16_13)).append (pureOfInterval s2_16_14)).append (pureOfInterval s2_16_15))

end Five202
