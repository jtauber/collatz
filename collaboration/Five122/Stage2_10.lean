import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_10_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 5350 5482 = true := by decide +kernel
private theorem s2_10_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 5482 5551 = true := by decide +kernel
private theorem s2_10_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 5551 5657 = true := by decide +kernel
private theorem s2_10_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 5657 5786 = true := by decide +kernel
private theorem s2_10_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 5786 5920 = true := by decide +kernel
private theorem s2_10_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 5920 6056 = true := by decide +kernel

theorem stage2_10 : PureDone (checkStage2Pair invNat bloomL tableR) 5350 6056 :=
  (((pureOfInterval s2_10_0).append (pureOfInterval s2_10_1)).append (pureOfInterval s2_10_2)).append
    (((pureOfInterval s2_10_3).append (pureOfInterval s2_10_4)).append (pureOfInterval s2_10_5))

end Five122
