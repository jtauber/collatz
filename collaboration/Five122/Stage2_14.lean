import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_14_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 8977 9242 = true := by decide +kernel
private theorem s2_14_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 9242 9523 = true := by decide +kernel
private theorem s2_14_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 9523 9810 = true := by decide +kernel
private theorem s2_14_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 9810 10106 = true := by decide +kernel
private theorem s2_14_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 10106 10516 = true := by decide +kernel
private theorem s2_14_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 10516 10827 = true := by decide +kernel

theorem stage2_14 : PureDone (checkStage2Pair invNat bloomL tableR) 8977 10827 :=
  (((pureOfInterval s2_14_0).append (pureOfInterval s2_14_1)).append (pureOfInterval s2_14_2)).append
    (((pureOfInterval s2_14_3).append (pureOfInterval s2_14_4)).append (pureOfInterval s2_14_5))

end Five122
