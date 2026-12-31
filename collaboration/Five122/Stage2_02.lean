import Five122.Data

namespace Five122
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_02_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 1753 1790 = true := by decide +kernel
private theorem s2_02_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 1790 1885 = true := by decide +kernel
private theorem s2_02_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 1885 1911 = true := by decide +kernel
private theorem s2_02_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 1911 2019 = true := by decide +kernel
private theorem s2_02_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 2019 2041 = true := by decide +kernel
private theorem s2_02_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 2041 2079 = true := by decide +kernel

theorem stage2_02 : PureDone (checkStage2Pair invNat bloomL tableR) 1753 2079 :=
  (((pureOfInterval s2_02_0).append (pureOfInterval s2_02_1)).append (pureOfInterval s2_02_2)).append
    (((pureOfInterval s2_02_3).append (pureOfInterval s2_02_4)).append (pureOfInterval s2_02_5))

end Five122
