import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s1_10_0 : pureInterval (checkStage1Pair invNat bloomL) 1522 1577 = true := by decide +kernel
private theorem s1_10_1 : pureInterval (checkStage1Pair invNat bloomL) 1577 1675 = true := by decide +kernel
private theorem s1_10_2 : pureInterval (checkStage1Pair invNat bloomL) 1675 1795 = true := by decide +kernel
private theorem s1_10_3 : pureInterval (checkStage1Pair invNat bloomL) 1795 1925 = true := by decide +kernel

theorem stage1_10 : PureDone (checkStage1Pair invNat bloomL) 1522 1925 :=
  ((pureOfInterval s1_10_0).append (pureOfInterval s1_10_1)).append
    ((pureOfInterval s1_10_2).append (pureOfInterval s1_10_3))

end Five122
