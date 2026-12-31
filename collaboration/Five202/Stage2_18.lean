import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_18_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 10991 11006 = true := by decide +kernel
private theorem s2_18_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 11006 11025 = true := by decide +kernel
private theorem s2_18_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 11025 11051 = true := by decide +kernel
private theorem s2_18_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 11051 11202 = true := by decide +kernel
private theorem s2_18_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 11202 11214 = true := by decide +kernel
private theorem s2_18_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 11214 11229 = true := by decide +kernel
private theorem s2_18_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 11229 11247 = true := by decide +kernel
private theorem s2_18_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 11247 11273 = true := by decide +kernel
private theorem s2_18_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 11273 11344 = true := by decide +kernel
private theorem s2_18_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 11344 11438 = true := by decide +kernel
private theorem s2_18_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 11438 11452 = true := by decide +kernel
private theorem s2_18_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 11452 11471 = true := by decide +kernel
private theorem s2_18_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 11471 11497 = true := by decide +kernel
private theorem s2_18_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 11497 11650 = true := by decide +kernel
private theorem s2_18_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 11650 11662 = true := by decide +kernel
private theorem s2_18_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 11662 11677 = true := by decide +kernel

theorem stage2_18 : PureDone (checkStage2Pair invNat bloomL tableR) 10991 11677 :=
  ((((((((((((((((pureOfInterval s2_18_0).append (pureOfInterval s2_18_1)).append (pureOfInterval s2_18_2)).append (pureOfInterval s2_18_3)).append (pureOfInterval s2_18_4)).append (pureOfInterval s2_18_5)).append (pureOfInterval s2_18_6)).append (pureOfInterval s2_18_7)).append (pureOfInterval s2_18_8)).append (pureOfInterval s2_18_9)).append (pureOfInterval s2_18_10)).append (pureOfInterval s2_18_11)).append (pureOfInterval s2_18_12)).append (pureOfInterval s2_18_13)).append (pureOfInterval s2_18_14)).append (pureOfInterval s2_18_15))

end Five202
