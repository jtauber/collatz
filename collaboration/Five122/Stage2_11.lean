import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_11_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 6056 6195 = true := by decide +kernel
private theorem s2_11_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 6195 6251 = true := by decide +kernel
private theorem s2_11_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 6251 6381 = true := by decide +kernel
private theorem s2_11_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 6381 6518 = true := by decide +kernel
private theorem s2_11_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 6518 6658 = true := by decide +kernel
private theorem s2_11_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 6658 6800 = true := by decide +kernel

theorem stage2_11 : PureDone (checkStage2Pair invNat bloomL tableR) 6056 6800 :=
  (((pureOfInterval s2_11_0).append (pureOfInterval s2_11_1)).append (pureOfInterval s2_11_2)).append
    (((pureOfInterval s2_11_3).append (pureOfInterval s2_11_4)).append (pureOfInterval s2_11_5))

end Five122
