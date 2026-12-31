import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_04_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 2470 2510 = true := by decide +kernel
private theorem s2_04_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 2510 2608 = true := by decide +kernel
private theorem s2_04_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 2608 2639 = true := by decide +kernel
private theorem s2_04_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 2639 2746 = true := by decide +kernel
private theorem s2_04_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 2746 2775 = true := by decide +kernel
private theorem s2_04_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 2775 2886 = true := by decide +kernel

theorem stage2_04 : PureDone (checkStage2Pair invNat bloomL tableR) 2470 2886 :=
  (((pureOfInterval s2_04_0).append (pureOfInterval s2_04_1)).append (pureOfInterval s2_04_2)).append
    (((pureOfInterval s2_04_3).append (pureOfInterval s2_04_4)).append (pureOfInterval s2_04_5))

end Five122
