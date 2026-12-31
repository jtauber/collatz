import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_01_0 : pureInterval (checkStage1Pair invNat bloomL) 49 78 = true := by decide +kernel
private theorem s1_01_1 : pureInterval (checkStage1Pair invNat bloomL) 78 133 = true := by decide +kernel
private theorem s1_01_2 : pureInterval (checkStage1Pair invNat bloomL) 133 143 = true := by decide +kernel
private theorem s1_01_3 : pureInterval (checkStage1Pair invNat bloomL) 143 155 = true := by decide +kernel

theorem stage1_01 : PureDone (checkStage1Pair invNat bloomL) 49 155 :=
  ((pureOfInterval s1_01_0).append (pureOfInterval s1_01_1)).append
    ((pureOfInterval s1_01_2).append (pureOfInterval s1_01_3))

end Five122
