import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_12_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 6800 6945 = true := by decide +kernel
private theorem s2_12_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 6945 7093 = true := by decide +kernel
private theorem s2_12_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 7093 7244 = true := by decide +kernel
private theorem s2_12_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 7244 7407 = true := by decide +kernel
private theorem s2_12_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 7407 7638 = true := by decide +kernel
private theorem s2_12_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 7638 7789 = true := by decide +kernel

theorem stage2_12 : PureDone (checkStage2Pair invNat bloomL tableR) 6800 7789 :=
  (((pureOfInterval s2_12_0).append (pureOfInterval s2_12_1)).append (pureOfInterval s2_12_2)).append
    (((pureOfInterval s2_12_3).append (pureOfInterval s2_12_4)).append (pureOfInterval s2_12_5))

end Five122
