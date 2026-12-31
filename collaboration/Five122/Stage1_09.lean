import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_09_0 : pureInterval (checkStage1Pair invNat bloomL) 1190 1279 = true := by decide +kernel
private theorem s1_09_1 : pureInterval (checkStage1Pair invNat bloomL) 1279 1332 = true := by decide +kernel
private theorem s1_09_2 : pureInterval (checkStage1Pair invNat bloomL) 1332 1412 = true := by decide +kernel
private theorem s1_09_3 : pureInterval (checkStage1Pair invNat bloomL) 1412 1522 = true := by decide +kernel

theorem stage1_09 : PureDone (checkStage1Pair invNat bloomL) 1190 1522 :=
  ((pureOfInterval s1_09_0).append (pureOfInterval s1_09_1)).append
    ((pureOfInterval s1_09_2).append (pureOfInterval s1_09_3))

end Five122
