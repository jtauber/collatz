import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_21_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 13244 13266 = true := by decide +kernel
private theorem s2_21_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 13266 13302 = true := by decide +kernel
private theorem s2_21_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 13302 13448 = true := by decide +kernel
private theorem s2_21_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 13448 13464 = true := by decide +kernel
private theorem s2_21_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 13464 13484 = true := by decide +kernel
private theorem s2_21_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 13484 13515 = true := by decide +kernel
private theorem s2_21_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 13515 13670 = true := by decide +kernel
private theorem s2_21_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 13670 13685 = true := by decide +kernel
private theorem s2_21_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 13685 13704 = true := by decide +kernel
private theorem s2_21_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 13704 13733 = true := by decide +kernel
private theorem s2_21_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 13733 13892 = true := by decide +kernel
private theorem s2_21_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 13892 13907 = true := by decide +kernel
private theorem s2_21_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 13907 13926 = true := by decide +kernel
private theorem s2_21_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 13926 13954 = true := by decide +kernel
private theorem s2_21_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 13954 14115 = true := by decide +kernel
private theorem s2_21_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 14115 14130 = true := by decide +kernel

theorem stage2_21 : PureDone (checkStage2Pair invNat bloomL tableR) 13244 14130 :=
  ((((((((((((((((pureOfInterval s2_21_0).append (pureOfInterval s2_21_1)).append (pureOfInterval s2_21_2)).append (pureOfInterval s2_21_3)).append (pureOfInterval s2_21_4)).append (pureOfInterval s2_21_5)).append (pureOfInterval s2_21_6)).append (pureOfInterval s2_21_7)).append (pureOfInterval s2_21_8)).append (pureOfInterval s2_21_9)).append (pureOfInterval s2_21_10)).append (pureOfInterval s2_21_11)).append (pureOfInterval s2_21_12)).append (pureOfInterval s2_21_13)).append (pureOfInterval s2_21_14)).append (pureOfInterval s2_21_15))

end Five202
