import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_08_0 : pureInterval (checkStage1Pair invNat bloomL) 1014 1033 = true := by decide +kernel
private theorem s1_08_1 : pureInterval (checkStage1Pair invNat bloomL) 1033 1079 = true := by decide +kernel
private theorem s1_08_2 : pureInterval (checkStage1Pair invNat bloomL) 1079 1153 = true := by decide +kernel
private theorem s1_08_3 : pureInterval (checkStage1Pair invNat bloomL) 1153 1190 = true := by decide +kernel

theorem stage1_08 : PureDone (checkStage1Pair invNat bloomL) 1014 1190 :=
  ((pureOfInterval s1_08_0).append (pureOfInterval s1_08_1)).append
    ((pureOfInterval s1_08_2).append (pureOfInterval s1_08_3))

end Five122
