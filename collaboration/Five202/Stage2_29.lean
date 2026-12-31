import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_29_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 23365 23549 = true := by decide +kernel
private theorem s2_29_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 23549 23753 = true := by decide +kernel
private theorem s2_29_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 23753 23797 = true := by decide +kernel
private theorem s2_29_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 23797 23992 = true := by decide +kernel
private theorem s2_29_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 23992 24199 = true := by decide +kernel
private theorem s2_29_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 24199 24243 = true := by decide +kernel
private theorem s2_29_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 24243 24442 = true := by decide +kernel
private theorem s2_29_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 24442 24650 = true := by decide +kernel
private theorem s2_29_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 24650 24707 = true := by decide +kernel
private theorem s2_29_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 24707 24899 = true := by decide +kernel
private theorem s2_29_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 24899 25107 = true := by decide +kernel
private theorem s2_29_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 25107 25320 = true := by decide +kernel
private theorem s2_29_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 25320 25379 = true := by decide +kernel
private theorem s2_29_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 25379 25576 = true := by decide +kernel
private theorem s2_29_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 25576 25786 = true := by decide +kernel
private theorem s2_29_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 25786 26000 = true := by decide +kernel

theorem stage2_29 : PureDone (checkStage2Pair invNat bloomL tableR) 23365 26000 :=
  ((((((((((((((((pureOfInterval s2_29_0).append (pureOfInterval s2_29_1)).append (pureOfInterval s2_29_2)).append (pureOfInterval s2_29_3)).append (pureOfInterval s2_29_4)).append (pureOfInterval s2_29_5)).append (pureOfInterval s2_29_6)).append (pureOfInterval s2_29_7)).append (pureOfInterval s2_29_8)).append (pureOfInterval s2_29_9)).append (pureOfInterval s2_29_10)).append (pureOfInterval s2_29_11)).append (pureOfInterval s2_29_12)).append (pureOfInterval s2_29_13)).append (pureOfInterval s2_29_14)).append (pureOfInterval s2_29_15))

end Five202
