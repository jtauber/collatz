import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_06_0 : pureInterval (checkStage1Pair invNat bloomL) 647 666 = true := by decide +kernel
private theorem s1_06_1 : pureInterval (checkStage1Pair invNat bloomL) 666 710 = true := by decide +kernel
private theorem s1_06_2 : pureInterval (checkStage1Pair invNat bloomL) 710 770 = true := by decide +kernel
private theorem s1_06_3 : pureInterval (checkStage1Pair invNat bloomL) 770 789 = true := by decide +kernel

theorem stage1_06 : PureDone (checkStage1Pair invNat bloomL) 647 789 :=
  ((pureOfInterval s1_06_0).append (pureOfInterval s1_06_1)).append
    ((pureOfInterval s1_06_2).append (pureOfInterval s1_06_3))

end Five122
