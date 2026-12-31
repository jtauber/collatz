import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_24_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 16009 16144 = true := by decide +kernel
private theorem s2_24_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 16144 16166 = true := by decide +kernel
private theorem s2_24_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 16166 16203 = true := by decide +kernel
private theorem s2_24_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 16203 16362 = true := by decide +kernel
private theorem s2_24_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 16362 16382 = true := by decide +kernel
private theorem s2_24_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 16382 16413 = true := by decide +kernel
private theorem s2_24_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 16413 16582 = true := by decide +kernel
private theorem s2_24_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 16582 16601 = true := by decide +kernel
private theorem s2_24_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 16601 16628 = true := by decide +kernel
private theorem s2_24_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 16628 16802 = true := by decide +kernel
private theorem s2_24_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 16802 16820 = true := by decide +kernel
private theorem s2_24_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 16820 16846 = true := by decide +kernel
private theorem s2_24_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 16846 16905 = true := by decide +kernel
private theorem s2_24_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 16905 17042 = true := by decide +kernel
private theorem s2_24_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 17042 17066 = true := by decide +kernel
private theorem s2_24_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 17066 17116 = true := by decide +kernel

theorem stage2_24 : PureDone (checkStage2Pair invNat bloomL tableR) 16009 17116 :=
  ((((((((((((((((pureOfInterval s2_24_0).append (pureOfInterval s2_24_1)).append (pureOfInterval s2_24_2)).append (pureOfInterval s2_24_3)).append (pureOfInterval s2_24_4)).append (pureOfInterval s2_24_5)).append (pureOfInterval s2_24_6)).append (pureOfInterval s2_24_7)).append (pureOfInterval s2_24_8)).append (pureOfInterval s2_24_9)).append (pureOfInterval s2_24_10)).append (pureOfInterval s2_24_11)).append (pureOfInterval s2_24_12)).append (pureOfInterval s2_24_13)).append (pureOfInterval s2_24_14)).append (pureOfInterval s2_24_15))

end Five202
