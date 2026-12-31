import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_00_0 : pureInterval (checkStage1Pair invNat bloomL) 0 11 = true := by decide +kernel
private theorem s1_00_1 : pureInterval (checkStage1Pair invNat bloomL) 11 21 = true := by decide +kernel
private theorem s1_00_2 : pureInterval (checkStage1Pair invNat bloomL) 21 33 = true := by decide +kernel
private theorem s1_00_3 : pureInterval (checkStage1Pair invNat bloomL) 33 49 = true := by decide +kernel

theorem stage1_00 : PureDone (checkStage1Pair invNat bloomL) 0 49 :=
  ((pureOfInterval s1_00_0).append (pureOfInterval s1_00_1)).append
    ((pureOfInterval s1_00_2).append (pureOfInterval s1_00_3))

end Five122
