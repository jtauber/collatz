import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_05_0 : pureInterval (checkStage1Pair invNat bloomL) 516 531 = true := by decide +kernel
private theorem s1_05_1 : pureInterval (checkStage1Pair invNat bloomL) 531 553 = true := by decide +kernel
private theorem s1_05_2 : pureInterval (checkStage1Pair invNat bloomL) 553 635 = true := by decide +kernel
private theorem s1_05_3 : pureInterval (checkStage1Pair invNat bloomL) 635 647 = true := by decide +kernel

theorem stage1_05 : PureDone (checkStage1Pair invNat bloomL) 516 647 :=
  ((pureOfInterval s1_05_0).append (pureOfInterval s1_05_1)).append
    ((pureOfInterval s1_05_2).append (pureOfInterval s1_05_3))

end Five122
