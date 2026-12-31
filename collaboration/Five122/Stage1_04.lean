import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_04_0 : pureInterval (checkStage1Pair invNat bloomL) 391 405 = true := by decide +kernel
private theorem s1_04_1 : pureInterval (checkStage1Pair invNat bloomL) 405 423 = true := by decide +kernel
private theorem s1_04_2 : pureInterval (checkStage1Pair invNat bloomL) 423 469 = true := by decide +kernel
private theorem s1_04_3 : pureInterval (checkStage1Pair invNat bloomL) 469 516 = true := by decide +kernel

theorem stage1_04 : PureDone (checkStage1Pair invNat bloomL) 391 516 :=
  ((pureOfInterval s1_04_0).append (pureOfInterval s1_04_1)).append
    ((pureOfInterval s1_04_2).append (pureOfInterval s1_04_3))

end Five122
