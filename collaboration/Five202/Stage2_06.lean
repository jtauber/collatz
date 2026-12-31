import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_06_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 4484 4493 = true := by decide +kernel
private theorem s2_06_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 4493 4503 = true := by decide +kernel
private theorem s2_06_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 4503 4515 = true := by decide +kernel
private theorem s2_06_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 4515 4527 = true := by decide +kernel
private theorem s2_06_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 4527 4543 = true := by decide +kernel
private theorem s2_06_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 4543 4562 = true := by decide +kernel
private theorem s2_06_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 4562 4592 = true := by decide +kernel
private theorem s2_06_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 4592 4707 = true := by decide +kernel
private theorem s2_06_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 4707 4716 = true := by decide +kernel
private theorem s2_06_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 4716 4726 = true := by decide +kernel
private theorem s2_06_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 4726 4738 = true := by decide +kernel
private theorem s2_06_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 4738 4750 = true := by decide +kernel
private theorem s2_06_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 4750 4766 = true := by decide +kernel
private theorem s2_06_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 4766 4785 = true := by decide +kernel
private theorem s2_06_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 4785 4815 = true := by decide +kernel
private theorem s2_06_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 4815 4931 = true := by decide +kernel

theorem stage2_06 : PureDone (checkStage2Pair invNat bloomL tableR) 4484 4931 :=
  ((((((((((((((((pureOfInterval s2_06_0).append (pureOfInterval s2_06_1)).append (pureOfInterval s2_06_2)).append (pureOfInterval s2_06_3)).append (pureOfInterval s2_06_4)).append (pureOfInterval s2_06_5)).append (pureOfInterval s2_06_6)).append (pureOfInterval s2_06_7)).append (pureOfInterval s2_06_8)).append (pureOfInterval s2_06_9)).append (pureOfInterval s2_06_10)).append (pureOfInterval s2_06_11)).append (pureOfInterval s2_06_12)).append (pureOfInterval s2_06_13)).append (pureOfInterval s2_06_14)).append (pureOfInterval s2_06_15))

end Five202
