import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_13_0 : pureInterval (checkStage1Pair invNat bloomL) 4001 4140 = true := by decide +kernel
private theorem s1_13_1 : pureInterval (checkStage1Pair invNat bloomL) 4140 4179 = true := by decide +kernel
private theorem s1_13_2 : pureInterval (checkStage1Pair invNat bloomL) 4179 4338 = true := by decide +kernel
private theorem s1_13_3 : pureInterval (checkStage1Pair invNat bloomL) 4338 4373 = true := by decide +kernel
private theorem s1_13_4 : pureInterval (checkStage1Pair invNat bloomL) 4373 4541 = true := by decide +kernel
private theorem s1_13_5 : pureInterval (checkStage1Pair invNat bloomL) 4541 4576 = true := by decide +kernel
private theorem s1_13_6 : pureInterval (checkStage1Pair invNat bloomL) 4576 4747 = true := by decide +kernel
private theorem s1_13_7 : pureInterval (checkStage1Pair invNat bloomL) 4747 4787 = true := by decide +kernel

theorem stage1_13 : PureDone (checkStage1Pair invNat bloomL) 4001 4787 :=
  ((((((((pureOfInterval s1_13_0).append (pureOfInterval s1_13_1)).append (pureOfInterval s1_13_2)).append (pureOfInterval s1_13_3)).append (pureOfInterval s1_13_4)).append (pureOfInterval s1_13_5)).append (pureOfInterval s1_13_6)).append (pureOfInterval s1_13_7))

end Five202
