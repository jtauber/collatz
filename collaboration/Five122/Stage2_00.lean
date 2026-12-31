import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_00_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 0 1172 = true := by decide +kernel
private theorem s2_00_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 1172 1200 = true := by decide +kernel
private theorem s2_00_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 1200 1301 = true := by decide +kernel
private theorem s2_00_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 1301 1322 = true := by decide +kernel
private theorem s2_00_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 1322 1355 = true := by decide +kernel
private theorem s2_00_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 1355 1450 = true := by decide +kernel

theorem stage2_00 : PureDone (checkStage2Pair invNat bloomL tableR) 0 1450 :=
  (((pureOfInterval s2_00_0).append (pureOfInterval s2_00_1)).append (pureOfInterval s2_00_2)).append
    (((pureOfInterval s2_00_3).append (pureOfInterval s2_00_4)).append (pureOfInterval s2_00_5))

end Five122
