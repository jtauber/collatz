import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_01_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 1450 1473 = true := by decide +kernel
private theorem s2_01_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 1473 1520 = true := by decide +kernel
private theorem s2_01_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 1520 1601 = true := by decide +kernel
private theorem s2_01_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 1601 1628 = true := by decide +kernel
private theorem s2_01_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 1628 1733 = true := by decide +kernel
private theorem s2_01_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 1733 1753 = true := by decide +kernel

theorem stage2_01 : PureDone (checkStage2Pair invNat bloomL tableR) 1450 1753 :=
  (((pureOfInterval s2_01_0).append (pureOfInterval s2_01_1)).append (pureOfInterval s2_01_2)).append
    (((pureOfInterval s2_01_3).append (pureOfInterval s2_01_4)).append (pureOfInterval s2_01_5))

end Five122
