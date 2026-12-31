import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_13_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 7870 7885 = true := by decide +kernel
private theorem s2_13_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 7885 7904 = true := by decide +kernel
private theorem s2_13_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 7904 7932 = true := by decide +kernel
private theorem s2_13_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 7932 8066 = true := by decide +kernel
private theorem s2_13_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 8066 8077 = true := by decide +kernel
private theorem s2_13_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 8077 8089 = true := by decide +kernel
private theorem s2_13_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 8089 8103 = true := by decide +kernel
private theorem s2_13_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 8103 8120 = true := by decide +kernel
private theorem s2_13_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 8120 8143 = true := by decide +kernel
private theorem s2_13_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 8143 8187 = true := by decide +kernel
private theorem s2_13_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 8187 8297 = true := by decide +kernel
private theorem s2_13_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 8297 8308 = true := by decide +kernel
private theorem s2_13_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 8308 8322 = true := by decide +kernel
private theorem s2_13_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 8322 8338 = true := by decide +kernel
private theorem s2_13_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 8338 8359 = true := by decide +kernel
private theorem s2_13_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 8359 8393 = true := by decide +kernel

theorem stage2_13 : PureDone (checkStage2Pair invNat bloomL tableR) 7870 8393 :=
  ((((((((((((((((pureOfInterval s2_13_0).append (pureOfInterval s2_13_1)).append (pureOfInterval s2_13_2)).append (pureOfInterval s2_13_3)).append (pureOfInterval s2_13_4)).append (pureOfInterval s2_13_5)).append (pureOfInterval s2_13_6)).append (pureOfInterval s2_13_7)).append (pureOfInterval s2_13_8)).append (pureOfInterval s2_13_9)).append (pureOfInterval s2_13_10)).append (pureOfInterval s2_13_11)).append (pureOfInterval s2_13_12)).append (pureOfInterval s2_13_13)).append (pureOfInterval s2_13_14)).append (pureOfInterval s2_13_15))

end Five202
