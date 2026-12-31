import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_02_0 : pureInterval (checkStage1Pair invNat bloomL) 155 172 = true := by decide +kernel
private theorem s1_02_1 : pureInterval (checkStage1Pair invNat bloomL) 172 201 = true := by decide +kernel
private theorem s1_02_2 : pureInterval (checkStage1Pair invNat bloomL) 201 260 = true := by decide +kernel
private theorem s1_02_3 : pureInterval (checkStage1Pair invNat bloomL) 260 270 = true := by decide +kernel

theorem stage1_02 : PureDone (checkStage1Pair invNat bloomL) 155 270 :=
  ((pureOfInterval s1_02_0).append (pureOfInterval s1_02_1)).append
    ((pureOfInterval s1_02_2).append (pureOfInterval s1_02_3))

end Five122
