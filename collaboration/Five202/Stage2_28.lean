import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_28_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 21509 21538 = true := by decide +kernel
private theorem s2_28_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 21538 21734 = true := by decide +kernel
private theorem s2_28_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 21734 21764 = true := by decide +kernel
private theorem s2_28_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 21764 21959 = true := by decide +kernel
private theorem s2_28_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 21959 21991 = true := by decide +kernel
private theorem s2_28_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 21991 22186 = true := by decide +kernel
private theorem s2_28_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 22186 22221 = true := by decide +kernel
private theorem s2_28_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 22221 22414 = true := by decide +kernel
private theorem s2_28_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 22414 22455 = true := by decide +kernel
private theorem s2_28_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 22455 22644 = true := by decide +kernel
private theorem s2_28_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 22644 22703 = true := by decide +kernel
private theorem s2_28_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 22703 22876 = true := by decide +kernel
private theorem s2_28_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 22876 23078 = true := by decide +kernel
private theorem s2_28_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 23078 23114 = true := by decide +kernel
private theorem s2_28_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 23114 23311 = true := by decide +kernel
private theorem s2_28_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 23311 23365 = true := by decide +kernel

theorem stage2_28 : PureDone (checkStage2Pair invNat bloomL tableR) 21509 23365 :=
  ((((((((((((((((pureOfInterval s2_28_0).append (pureOfInterval s2_28_1)).append (pureOfInterval s2_28_2)).append (pureOfInterval s2_28_3)).append (pureOfInterval s2_28_4)).append (pureOfInterval s2_28_5)).append (pureOfInterval s2_28_6)).append (pureOfInterval s2_28_7)).append (pureOfInterval s2_28_8)).append (pureOfInterval s2_28_9)).append (pureOfInterval s2_28_10)).append (pureOfInterval s2_28_11)).append (pureOfInterval s2_28_12)).append (pureOfInterval s2_28_13)).append (pureOfInterval s2_28_14)).append (pureOfInterval s2_28_15))

end Five202
