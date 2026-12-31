import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_31_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 29807 30058 = true := by decide +kernel
private theorem s2_31_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 30058 30477 = true := by decide +kernel
private theorem s2_31_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 30477 30744 = true := by decide +kernel
private theorem s2_31_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 30744 31162 = true := by decide +kernel
private theorem s2_31_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 31162 31600 = true := by decide +kernel
private theorem s2_31_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 31600 32045 = true := by decide +kernel
private theorem s2_31_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 32045 32496 = true := by decide +kernel
private theorem s2_31_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 32496 32956 = true := by decide +kernel
private theorem s2_31_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 32956 33607 = true := by decide +kernel
private theorem s2_31_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 33607 34103 = true := by decide +kernel
private theorem s2_31_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 34103 34948 = true := by decide +kernel
private theorem s2_31_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 34948 35643 = true := by decide +kernel
private theorem s2_31_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 35643 36742 = true := by decide +kernel
private theorem s2_31_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 36742 37888 = true := by decide +kernel
private theorem s2_31_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 37888 39882 = true := by decide +kernel
private theorem s2_31_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 39882 49729 = true := by decide +kernel

theorem stage2_31 : PureDone (checkStage2Pair invNat bloomL tableR) 29807 49729 :=
  ((((((((((((((((pureOfInterval s2_31_0).append (pureOfInterval s2_31_1)).append (pureOfInterval s2_31_2)).append (pureOfInterval s2_31_3)).append (pureOfInterval s2_31_4)).append (pureOfInterval s2_31_5)).append (pureOfInterval s2_31_6)).append (pureOfInterval s2_31_7)).append (pureOfInterval s2_31_8)).append (pureOfInterval s2_31_9)).append (pureOfInterval s2_31_10)).append (pureOfInterval s2_31_11)).append (pureOfInterval s2_31_12)).append (pureOfInterval s2_31_13)).append (pureOfInterval s2_31_14)).append (pureOfInterval s2_31_15))

end Five202
