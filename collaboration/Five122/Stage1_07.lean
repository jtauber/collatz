import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_07_0 : pureInterval (checkStage1Pair invNat bloomL) 789 838 = true := by decide +kernel
private theorem s1_07_1 : pureInterval (checkStage1Pair invNat bloomL) 838 898 = true := by decide +kernel
private theorem s1_07_2 : pureInterval (checkStage1Pair invNat bloomL) 898 921 = true := by decide +kernel
private theorem s1_07_3 : pureInterval (checkStage1Pair invNat bloomL) 921 1014 = true := by decide +kernel

theorem stage1_07 : PureDone (checkStage1Pair invNat bloomL) 789 1014 :=
  ((pureOfInterval s1_07_0).append (pureOfInterval s1_07_1)).append
    ((pureOfInterval s1_07_2).append (pureOfInterval s1_07_3))

end Five122
