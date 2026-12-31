import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_03_0 : pureInterval (checkStage1Pair invNat bloomL) 270 284 = true := by decide +kernel
private theorem s1_03_1 : pureInterval (checkStage1Pair invNat bloomL) 284 304 = true := by decide +kernel
private theorem s1_03_2 : pureInterval (checkStage1Pair invNat bloomL) 304 381 = true := by decide +kernel
private theorem s1_03_3 : pureInterval (checkStage1Pair invNat bloomL) 381 391 = true := by decide +kernel

theorem stage1_03 : PureDone (checkStage1Pair invNat bloomL) 270 391 :=
  ((pureOfInterval s1_03_0).append (pureOfInterval s1_03_1)).append
    ((pureOfInterval s1_03_2).append (pureOfInterval s1_03_3))

end Five122
