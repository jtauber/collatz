import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_02_0 : pureInterval (checkStage1Pair invNat bloomL) 322 415 = true := by decide +kernel
private theorem s1_02_1 : pureInterval (checkStage1Pair invNat bloomL) 415 424 = true := by decide +kernel
private theorem s1_02_2 : pureInterval (checkStage1Pair invNat bloomL) 424 435 = true := by decide +kernel
private theorem s1_02_3 : pureInterval (checkStage1Pair invNat bloomL) 435 447 = true := by decide +kernel
private theorem s1_02_4 : pureInterval (checkStage1Pair invNat bloomL) 447 460 = true := by decide +kernel
private theorem s1_02_5 : pureInterval (checkStage1Pair invNat bloomL) 460 477 = true := by decide +kernel
private theorem s1_02_6 : pureInterval (checkStage1Pair invNat bloomL) 477 499 = true := by decide +kernel
private theorem s1_02_7 : pureInterval (checkStage1Pair invNat bloomL) 499 532 = true := by decide +kernel

theorem stage1_02 : PureDone (checkStage1Pair invNat bloomL) 322 532 :=
  ((((((((pureOfInterval s1_02_0).append (pureOfInterval s1_02_1)).append (pureOfInterval s1_02_2)).append (pureOfInterval s1_02_3)).append (pureOfInterval s1_02_4)).append (pureOfInterval s1_02_5)).append (pureOfInterval s1_02_6)).append (pureOfInterval s1_02_7))

end Five202
