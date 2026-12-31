import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_03_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 2079 2175 = true := by decide +kernel
private theorem s2_03_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 2175 2204 = true := by decide +kernel
private theorem s2_03_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 2204 2311 = true := by decide +kernel
private theorem s2_03_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 2311 2335 = true := by decide +kernel
private theorem s2_03_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 2335 2399 = true := by decide +kernel
private theorem s2_03_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 2399 2470 = true := by decide +kernel

theorem stage2_03 : PureDone (checkStage2Pair invNat bloomL tableR) 2079 2470 :=
  (((pureOfInterval s2_03_0).append (pureOfInterval s2_03_1)).append (pureOfInterval s2_03_2)).append
    (((pureOfInterval s2_03_3).append (pureOfInterval s2_03_4)).append (pureOfInterval s2_03_5))

end Five122
