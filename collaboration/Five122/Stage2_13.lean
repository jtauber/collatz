import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_13_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 7789 7946 = true := by decide +kernel
private theorem s2_13_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 7946 8117 = true := by decide +kernel
private theorem s2_13_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 8117 8364 = true := by decide +kernel
private theorem s2_13_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 8364 8530 = true := by decide +kernel
private theorem s2_13_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 8530 8795 = true := by decide +kernel
private theorem s2_13_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 8795 8977 = true := by decide +kernel

theorem stage2_13 : PureDone (checkStage2Pair invNat bloomL tableR) 7789 8977 :=
  (((pureOfInterval s2_13_0).append (pureOfInterval s2_13_1)).append (pureOfInterval s2_13_2)).append
    (((pureOfInterval s2_13_3).append (pureOfInterval s2_13_4)).append (pureOfInterval s2_13_5))

end Five122
