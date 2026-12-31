import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_05_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 4042 4052 = true := by decide +kernel
private theorem s2_05_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 4052 4062 = true := by decide +kernel
private theorem s2_05_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 4062 4074 = true := by decide +kernel
private theorem s2_05_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 4074 4088 = true := by decide +kernel
private theorem s2_05_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 4088 4104 = true := by decide +kernel
private theorem s2_05_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 4104 4127 = true := by decide +kernel
private theorem s2_05_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 4127 4167 = true := by decide +kernel
private theorem s2_05_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 4167 4263 = true := by decide +kernel
private theorem s2_05_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 4263 4272 = true := by decide +kernel
private theorem s2_05_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 4272 4282 = true := by decide +kernel
private theorem s2_05_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 4282 4293 = true := by decide +kernel
private theorem s2_05_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 4293 4306 = true := by decide +kernel
private theorem s2_05_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 4306 4322 = true := by decide +kernel
private theorem s2_05_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 4322 4343 = true := by decide +kernel
private theorem s2_05_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 4343 4374 = true := by decide +kernel
private theorem s2_05_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 4374 4484 = true := by decide +kernel

theorem stage2_05 : PureDone (checkStage2Pair invNat bloomL tableR) 4042 4484 :=
  ((((((((((((((((pureOfInterval s2_05_0).append (pureOfInterval s2_05_1)).append (pureOfInterval s2_05_2)).append (pureOfInterval s2_05_3)).append (pureOfInterval s2_05_4)).append (pureOfInterval s2_05_5)).append (pureOfInterval s2_05_6)).append (pureOfInterval s2_05_7)).append (pureOfInterval s2_05_8)).append (pureOfInterval s2_05_9)).append (pureOfInterval s2_05_10)).append (pureOfInterval s2_05_11)).append (pureOfInterval s2_05_12)).append (pureOfInterval s2_05_13)).append (pureOfInterval s2_05_14)).append (pureOfInterval s2_05_15))

end Five202
