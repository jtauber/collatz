import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_00_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 0 2031 = true := by decide +kernel
private theorem s2_00_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 2031 2040 = true := by decide +kernel
private theorem s2_00_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 2040 2049 = true := by decide +kernel
private theorem s2_00_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 2049 2060 = true := by decide +kernel
private theorem s2_00_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 2060 2073 = true := by decide +kernel
private theorem s2_00_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 2073 2088 = true := by decide +kernel
private theorem s2_00_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 2088 2107 = true := by decide +kernel
private theorem s2_00_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 2107 2135 = true := by decide +kernel
private theorem s2_00_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 2135 2247 = true := by decide +kernel
private theorem s2_00_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 2247 2255 = true := by decide +kernel
private theorem s2_00_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 2255 2264 = true := by decide +kernel
private theorem s2_00_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 2264 2274 = true := by decide +kernel
private theorem s2_00_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 2274 2285 = true := by decide +kernel
private theorem s2_00_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 2285 2298 = true := by decide +kernel
private theorem s2_00_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 2298 2314 = true := by decide +kernel
private theorem s2_00_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 2314 2333 = true := by decide +kernel

theorem stage2_00 : PureDone (checkStage2Pair invNat bloomL tableR) 0 2333 :=
  ((((((((((((((((pureOfInterval s2_00_0).append (pureOfInterval s2_00_1)).append (pureOfInterval s2_00_2)).append (pureOfInterval s2_00_3)).append (pureOfInterval s2_00_4)).append (pureOfInterval s2_00_5)).append (pureOfInterval s2_00_6)).append (pureOfInterval s2_00_7)).append (pureOfInterval s2_00_8)).append (pureOfInterval s2_00_9)).append (pureOfInterval s2_00_10)).append (pureOfInterval s2_00_11)).append (pureOfInterval s2_00_12)).append (pureOfInterval s2_00_13)).append (pureOfInterval s2_00_14)).append (pureOfInterval s2_00_15))

end Five202
