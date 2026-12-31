import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_09_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 4766 4831 = true := by decide +kernel
private theorem s2_09_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 4831 4930 = true := by decide +kernel
private theorem s2_09_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 4930 5055 = true := by decide +kernel
private theorem s2_09_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 5055 5187 = true := by decide +kernel
private theorem s2_09_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 5187 5225 = true := by decide +kernel
private theorem s2_09_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 5225 5350 = true := by decide +kernel

theorem stage2_09 : PureDone (checkStage2Pair invNat bloomL tableR) 4766 5350 :=
  (((pureOfInterval s2_09_0).append (pureOfInterval s2_09_1)).append (pureOfInterval s2_09_2)).append
    (((pureOfInterval s2_09_3).append (pureOfInterval s2_09_4)).append (pureOfInterval s2_09_5))

end Five122
