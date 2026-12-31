import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_15_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 10827 11259 = true := by decide +kernel
private theorem s2_15_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 11259 11816 = true := by decide +kernel
private theorem s2_15_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 11816 12399 = true := by decide +kernel
private theorem s2_15_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 12399 13250 = true := by decide +kernel
private theorem s2_15_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 13250 14405 = true := by decide +kernel
private theorem s2_15_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 14405 20449 = true := by decide +kernel

theorem stage2_15 : PureDone (checkStage2Pair invNat bloomL tableR) 10827 20449 :=
  (((pureOfInterval s2_15_0).append (pureOfInterval s2_15_1)).append (pureOfInterval s2_15_2)).append
    (((pureOfInterval s2_15_3).append (pureOfInterval s2_15_4)).append (pureOfInterval s2_15_5))

end Five122
