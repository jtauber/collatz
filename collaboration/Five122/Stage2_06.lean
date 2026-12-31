import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_06_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 3314 3340 = true := by decide +kernel
private theorem s2_06_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 3340 3459 = true := by decide +kernel
private theorem s2_06_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 3459 3487 = true := by decide +kernel
private theorem s2_06_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 3487 3605 = true := by decide +kernel
private theorem s2_06_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 3605 3635 = true := by decide +kernel
private theorem s2_06_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 3635 3752 = true := by decide +kernel

theorem stage2_06 : PureDone (checkStage2Pair invNat bloomL tableR) 3314 3752 :=
  (((pureOfInterval s2_06_0).append (pureOfInterval s2_06_1)).append (pureOfInterval s2_06_2)).append
    (((pureOfInterval s2_06_3).append (pureOfInterval s2_06_4)).append (pureOfInterval s2_06_5))

end Five122
