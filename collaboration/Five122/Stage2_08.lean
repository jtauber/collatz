import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_08_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 4205 4328 = true := by decide +kernel
private theorem s2_08_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 4328 4366 = true := by decide +kernel
private theorem s2_08_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 4366 4483 = true := by decide +kernel
private theorem s2_08_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 4483 4610 = true := by decide +kernel
private theorem s2_08_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 4610 4643 = true := by decide +kernel
private theorem s2_08_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 4643 4766 = true := by decide +kernel

theorem stage2_08 : PureDone (checkStage2Pair invNat bloomL tableR) 4205 4766 :=
  (((pureOfInterval s2_08_0).append (pureOfInterval s2_08_1)).append (pureOfInterval s2_08_2)).append
    (((pureOfInterval s2_08_3).append (pureOfInterval s2_08_4)).append (pureOfInterval s2_08_5))

end Five122
