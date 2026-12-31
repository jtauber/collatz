import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_07_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 3752 3786 = true := by decide +kernel
private theorem s2_07_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 3786 3901 = true := by decide +kernel
private theorem s2_07_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 3901 3941 = true := by decide +kernel
private theorem s2_07_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 3941 4052 = true := by decide +kernel
private theorem s2_07_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 4052 4117 = true := by decide +kernel
private theorem s2_07_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 4117 4205 = true := by decide +kernel

theorem stage2_07 : PureDone (checkStage2Pair invNat bloomL tableR) 3752 4205 :=
  (((pureOfInterval s2_07_0).append (pureOfInterval s2_07_1)).append (pureOfInterval s2_07_2)).append
    (((pureOfInterval s2_07_3).append (pureOfInterval s2_07_4)).append (pureOfInterval s2_07_5))

end Five122
