import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_11_0 : pureInterval (checkStage1Pair invNat bloomL) 1925 2147 = true := by decide +kernel
private theorem s1_11_1 : pureInterval (checkStage1Pair invNat bloomL) 2147 2300 = true := by decide +kernel
private theorem s1_11_2 : pureInterval (checkStage1Pair invNat bloomL) 2300 2656 = true := by decide +kernel
private theorem s1_11_3 : pureInterval (checkStage1Pair invNat bloomL) 2656 3782 = true := by decide +kernel

theorem stage1_11 : PureDone (checkStage1Pair invNat bloomL) 1925 3782 :=
  ((pureOfInterval s1_11_0).append (pureOfInterval s1_11_1)).append
    ((pureOfInterval s1_11_2).append (pureOfInterval s1_11_3))

end Five122
