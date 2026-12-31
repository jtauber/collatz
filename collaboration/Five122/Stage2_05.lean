import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_05_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 2886 2913 = true := by decide +kernel
private theorem s2_05_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 2913 3028 = true := by decide +kernel
private theorem s2_05_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 3028 3054 = true := by decide +kernel
private theorem s2_05_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 3054 3171 = true := by decide +kernel
private theorem s2_05_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 3171 3196 = true := by decide +kernel
private theorem s2_05_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 3196 3314 = true := by decide +kernel

theorem stage2_05 : PureDone (checkStage2Pair invNat bloomL tableR) 2886 3314 :=
  (((pureOfInterval s2_05_0).append (pureOfInterval s2_05_1)).append (pureOfInterval s2_05_2)).append
    (((pureOfInterval s2_05_3).append (pureOfInterval s2_05_4)).append (pureOfInterval s2_05_5))

end Five122
