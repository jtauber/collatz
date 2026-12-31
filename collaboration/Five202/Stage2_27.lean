import Five202.Data

namespace Five202
set_option Elab.async false
set_option maxRecDepth 120000
set_option maxHeartbeats 0

private theorem s2_27_0 : pureInterval (checkStage2Pair invNat bloomL tableR) 19765 19947 = true := by decide +kernel
private theorem s2_27_1 : pureInterval (checkStage2Pair invNat bloomL tableR) 19947 19974 = true := by decide +kernel
private theorem s2_27_2 : pureInterval (checkStage2Pair invNat bloomL tableR) 19974 20164 = true := by decide +kernel
private theorem s2_27_3 : pureInterval (checkStage2Pair invNat bloomL tableR) 20164 20188 = true := by decide +kernel
private theorem s2_27_4 : pureInterval (checkStage2Pair invNat bloomL tableR) 20188 20239 = true := by decide +kernel
private theorem s2_27_5 : pureInterval (checkStage2Pair invNat bloomL tableR) 20239 20405 = true := by decide +kernel
private theorem s2_27_6 : pureInterval (checkStage2Pair invNat bloomL tableR) 20405 20443 = true := by decide +kernel
private theorem s2_27_7 : pureInterval (checkStage2Pair invNat bloomL tableR) 20443 20623 = true := by decide +kernel
private theorem s2_27_8 : pureInterval (checkStage2Pair invNat bloomL tableR) 20623 20656 = true := by decide +kernel
private theorem s2_27_9 : pureInterval (checkStage2Pair invNat bloomL tableR) 20656 20843 = true := by decide +kernel
private theorem s2_27_10 : pureInterval (checkStage2Pair invNat bloomL tableR) 20843 20874 = true := by decide +kernel
private theorem s2_27_11 : pureInterval (checkStage2Pair invNat bloomL tableR) 20874 21064 = true := by decide +kernel
private theorem s2_27_12 : pureInterval (checkStage2Pair invNat bloomL tableR) 21064 21093 = true := by decide +kernel
private theorem s2_27_13 : pureInterval (checkStage2Pair invNat bloomL tableR) 21093 21286 = true := by decide +kernel
private theorem s2_27_14 : pureInterval (checkStage2Pair invNat bloomL tableR) 21286 21315 = true := by decide +kernel
private theorem s2_27_15 : pureInterval (checkStage2Pair invNat bloomL tableR) 21315 21509 = true := by decide +kernel

theorem stage2_27 : PureDone (checkStage2Pair invNat bloomL tableR) 19765 21509 :=
  ((((((((((((((((pureOfInterval s2_27_0).append (pureOfInterval s2_27_1)).append (pureOfInterval s2_27_2)).append (pureOfInterval s2_27_3)).append (pureOfInterval s2_27_4)).append (pureOfInterval s2_27_5)).append (pureOfInterval s2_27_6)).append (pureOfInterval s2_27_7)).append (pureOfInterval s2_27_8)).append (pureOfInterval s2_27_9)).append (pureOfInterval s2_27_10)).append (pureOfInterval s2_27_11)).append (pureOfInterval s2_27_12)).append (pureOfInterval s2_27_13)).append (pureOfInterval s2_27_14)).append (pureOfInterval s2_27_15))

end Five202
